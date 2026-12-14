import csv
import datetime
import io
import re
from contextlib import ExitStack
from unittest import skipUnless
from unittest.mock import patch

from kombu.exceptions import OperationalError

from django.apps import apps
from django.contrib.auth.models import Group
from django.test import RequestFactory
from django.urls import reverse
from django.utils.html import escape

from allianceauth.authentication.models import State

import eos_auth_monitor
from eos_auth_monitor import progress
from eos_auth_monitor.auth_hooks import AuthMonitorMenuItem
from eos_auth_monitor.checks import is_app_installed
from eos_auth_monitor.forms import MonitorConfigurationForm
from eos_auth_monitor.models import HelpMode, MonitorConfiguration, Snapshot
from eos_auth_monitor.permissions import APP_PERMISSIONS, BASIC_ACCESS, MANAGE_SETTINGS, VIEW_ALL, VIEW_OWN
from eos_auth_monitor.sources import gm_transactions, spy_network
from eos_auth_monitor.templatetags.eos_auth_monitor import abbreviate

from .base import (
    ALLIANCE_ID,
    MonitorTestCase,
    account_row,
    character_row,
    configure,
    corporation_row,
    make_alliance,
    make_user,
    snapshot_data,
    store_snapshot,
)

AUDIT_MISSING = {"check": "char_audit_missing", "detail": []}


class TestMenu(MonitorTestCase):
    def render(self, user):
        request = RequestFactory().get("/")
        request.user = user
        return AuthMonitorMenuItem().render(request)

    def test_should_hide_the_menu_entry_without_a_permission(self):
        self.assertEqual(self.render(make_user("nobody")), "")

    def test_should_show_the_menu_entry_with_any_one_permission(self):
        for perm in APP_PERMISSIONS:
            with self.subTest(perm):
                user = make_user(perm.split(".")[1], perm)

                self.assertIn(f'href="{reverse("eos_auth_monitor:index")}"', self.render(user))


class ViewTestCase(MonitorTestCase):
    """Two Corporations of the Alliance, one account each; 2002's has a problem."""

    def setUp(self):
        super().setUp()
        configure()
        self.ceo = make_user("ceo", BASIC_ACCESS, corporation_id=2001)
        self.leader = make_user("leader", VIEW_ALL, corporation_id=2001)
        self.admin = make_user("admin", MANAGE_SETTINGS, corporation_id=2001)
        store_snapshot(
            snapshot_data(
                [
                    corporation_row(2001, [account_row(11, 1101, services={"discord": True})]),
                    corporation_row(
                        2002,
                        [account_row(22, 2201, [character_row(2201, [AUDIT_MISSING], corporation_id=2002)], {})],
                    ),
                ],
                checks=["char_audit_missing"],
                services=["discord"],
            )
        )

    def get(self, user, name, *args):
        self.client.force_login(user)
        return self.client.get(reverse(f"eos_auth_monitor:{name}", args=args))


class TestAccess(ViewTestCase):
    def test_should_send_anonymous_users_to_the_login(self):
        response = self.client.get(reverse("eos_auth_monitor:index"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    def test_should_keep_users_without_permission_out(self):
        nobody = make_user("nobody")
        pages = [
            ("index",),
            ("corporation", 2001),
            ("account", 11),
            ("corporation_service", 2001, "discord"),
            ("service", "discord"),
            ("settings",),
        ]
        for name, *args in pages:
            with self.subTest(name):
                self.assertEqual(self.get(nobody, name, *args).status_code, 403)

    def test_should_send_a_ceo_to_the_own_corporation(self):
        response = self.get(self.ceo, "index")

        self.assertRedirects(response, reverse("eos_auth_monitor:corporation", args=[2001]))

    def test_should_send_an_admin_to_the_settings(self):
        self.assertRedirects(self.get(self.admin, "index"), reverse("eos_auth_monitor:settings"))

    def test_should_show_a_ceo_only_the_own_corporation(self):
        self.assertEqual(self.get(self.ceo, "corporation", 2001).status_code, 200)
        self.assertEqual(self.get(self.ceo, "account", 11).status_code, 200)
        self.assertEqual(self.get(self.ceo, "corporation_service", 2001, "discord").status_code, 200)

        self.assertEqual(self.get(self.ceo, "corporation", 2002).status_code, 403)
        self.assertEqual(self.get(self.ceo, "account", 22).status_code, 403)
        self.assertEqual(self.get(self.ceo, "corporation_service", 2002, "discord").status_code, 403)

    def test_should_keep_a_ceo_out_of_the_alliance_wide_pages(self):
        self.assertEqual(self.get(self.ceo, "service", "discord").status_code, 403)
        self.assertEqual(self.get(self.ceo, "settings").status_code, 403)

    def test_should_show_leadership_every_corporation(self):
        for name, *args in [("index",), ("corporation", 2002), ("account", 22), ("service", "discord")]:
            with self.subTest(name):
                self.assertEqual(self.get(self.leader, name, *args).status_code, 200)

    def test_should_keep_leadership_out_of_the_settings(self):
        self.assertEqual(self.get(self.leader, "settings").status_code, 403)

    def test_should_not_find_what_the_snapshot_does_not_have(self):
        self.assertEqual(self.get(self.leader, "account", 99).status_code, 404)
        self.assertEqual(self.get(self.leader, "service", "mumble").status_code, 404)
        self.assertEqual(self.get(self.leader, "corporation_service", 2001, "mumble").status_code, 404)


class TestPages(ViewTestCase):
    def test_should_use_alliance_auths_page_header(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, 'class="aa-page-header')
        self.assertContains(response, eos_auth_monitor.__version__)

    def test_should_put_the_version_beside_the_name(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, f"Auth Monitor ({eos_auth_monitor.__version__})")

    def test_should_say_which_page_this_is_under_the_name(self):
        pages = [
            ("Corporation overview", "index"),
            ("Corporation details", "corporation", 2001),
            ("Main details", "account", 22),
            ("Discord", "corporation_service", 2002, "discord"),
            ("Discord", "service", "discord"),
        ]
        for location, name, *args in pages:
            with self.subTest(name):
                self.assertContains(
                    self.get(self.leader, name, *args), f'<small class="text-muted">{location}</small>', html=False
                )
        self.assertContains(self.get(self.admin, "settings"), '<small class="text-muted">Settings</small>')

    def test_should_show_the_cockpit_and_one_tile_per_corporation(self):
        response = self.get(self.leader, "index")

        url = reverse("eos_auth_monitor:service", args=["discord"])
        self.assertContains(response, f'href="{url}" class="stretched-link" aria-label="Discord"')
        self.assertContains(response, "50&nbsp;%")
        for corporation_id in (2001, 2002):
            self.assertContains(response, reverse("eos_auth_monitor:corporation", args=[corporation_id]))

    def test_should_link_the_audit_gauges_to_their_lists(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"] = ["char_audit_missing", "corp_token_missing", "structures_no_owner"]
        snapshot.save()

        response = self.get(self.leader, "index")

        targets = {
            "Character Audit complete": reverse("eos_auth_monitor:character_audit"),
            "Corporation Audit working": reverse("eos_auth_monitor:directors", args=["corptools_corporations"]),
            "Structures working": reverse("eos_auth_monitor:directors", args=["structures"]),
        }
        for label, url in targets.items():
            with self.subTest(label):
                self.assertContains(response, f'href="{url}" class="stretched-link" aria-label="{label}"')
        self.assertNotContains(response, reverse("services:services"))

    def test_should_link_the_members_registered_gauge_to_the_unknown_characters(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0].update(member_count=1, unregistered=[])
        snapshot.save()

        response = self.get(self.leader, "index")

        url = reverse("eos_auth_monitor:unknown_characters")
        self.assertContains(response, f'href="{url}" class="stretched-link" aria-label="Members registered"')

    def test_should_mark_a_corporation_without_a_director_token(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["no_director_token"] = True
        snapshot.save()

        overview = self.get(self.leader, "index")
        page = self.get(self.leader, "corporation", 2001)
        other = self.get(self.leader, "corporation", 2002)

        # a quiet mark with the explanation as tooltip: on the tile and in the table line
        self.assertContains(overview, "eos-auth-monitor-no-director", count=2)
        self.assertContains(page, "eos-auth-monitor-no-director", count=1)
        self.assertContains(page, 'title="No Director token: No Director of this Corporation')
        self.assertNotContains(overview, 'badge text-bg-info text-wrap">No Director token')
        self.assertNotContains(other, "No Director token")

    def test_should_not_mark_a_corporation_by_default(self):
        self.assertNotContains(self.get(self.leader, "index"), "No Director token")

    def test_should_tag_a_main_whose_director_has_no_corporation_token(self):
        snapshot = Snapshot.objects.get()
        problem = {"check": "char_director_token_missing", "detail": ["esi-wallet.read_corporation_wallets.v1"]}
        snapshot.data["corporations"][0]["accounts"][0]["characters"][0]["problems"] = [problem]
        snapshot.data["checks"] = ["char_director_token_missing"]
        snapshot.save()

        response = self.get(self.leader, "corporation", 2001)

        self.assertContains(response, "Director token missing")
        self.assertRegex(response.content.decode(), r'badge text-bg-danger text-wrap" title="[^"]+">Director token missing')

    def test_should_show_a_tile_per_service_on_the_corporation_page(self):
        response = self.get(self.leader, "corporation", 2001)

        url = reverse("eos_auth_monitor:corporation_service", args=[2001, "discord"])
        self.assertContains(response, f'href="{url}" class="stretched-link" aria-label="Discord"')
        self.assertContains(response, "1 of 1")

    def test_should_show_each_service_once_on_the_corporation_page(self):
        response = self.get(self.leader, "corporation", 2001)

        # the header's buttons would be a second link to the same list
        url = reverse("eos_auth_monitor:corporation_service", args=[2001, "discord"])
        self.assertContains(response, f'href="{url}"', count=1)

    def test_should_keep_the_service_buttons_on_the_other_pages_of_a_corporation(self):
        response = self.get(self.leader, "corporation_service", 2001, "discord")

        url = reverse("eos_auth_monitor:corporation_service", args=[2001, "discord"])
        self.assertContains(response, f'href="{url}" class="btn btn-sm btn-outline-secondary')

    def test_should_count_only_the_mains_of_the_corporation_in_its_tile(self):
        response = self.get(self.leader, "corporation", 2002)

        self.assertContains(response, "0 of 1")

    def test_should_show_no_service_tiles_when_no_service_is_in_use(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["services"] = []
        snapshot.save()

        response = self.get(self.leader, "corporation", 2001)

        self.assertNotContains(response, reverse("eos_auth_monitor:corporation_service", args=[2001, "discord"]))

    def test_should_name_the_problems_of_a_main(self):
        response = self.get(self.leader, "corporation", 2002)

        self.assertContains(response, reverse("eos_auth_monitor:account", args=[22]))
        self.assertContains(response, "Audit missing")

    def test_should_show_every_character_of_an_account(self):
        response = self.get(self.leader, "account", 22)

        self.assertContains(response, "Char 2201")
        self.assertContains(response, "The character has no corptools Character Audit.")

    def test_should_show_a_green_tile_for_a_linked_service_on_the_account_page(self):
        response = self.get(self.leader, "account", 11)

        self.assertContains(response, 'card h-100 text-center border-success')
        self.assertNotContains(response, 'card h-100 text-center border-danger')

    def test_should_show_a_red_tile_for_a_service_that_is_not_linked(self):
        response = self.get(self.leader, "account", 22)

        self.assertContains(response, 'card h-100 text-center border-danger')
        self.assertNotContains(response, 'card h-100 text-center border-success')
        self.assertContains(response, "not linked")

    def test_should_link_the_account_tile_to_the_corporations_list_not_the_alliance_wide_one(self):
        response = self.get(self.leader, "account", 22)

        url = reverse("eos_auth_monitor:corporation_service", args=[2002, "discord"])
        self.assertContains(response, f'href="{url}" class="stretched-link" aria-label="Discord"')
        # once: the header's own button to the same list would be a duplicate
        self.assertContains(response, f'href="{url}"', count=1)
        self.assertNotContains(response, reverse("eos_auth_monitor:service", args=["discord"]))

    def test_should_show_how_many_characters_each_corporation_has(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["member_total"] = 290
        snapshot.save()

        response = self.get(self.leader, "index")

        self.assertContains(response, "Characters")
        self.assertContains(response, "<span>290</span>", html=True)

    def test_should_show_when_the_corporation_joined_the_alliance(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["alliance_joined"] = "2025-03-14T11:00:00+00:00"
        snapshot.save()

        response = self.get(self.leader, "corporation", 2001)

        self.assertContains(response, "In the Alliance since: 2025-03-14 (")

    def test_should_not_show_the_alliance_join_where_it_is_not_known(self):
        self.assertNotContains(self.get(self.leader, "corporation", 2001), "In the Alliance since")

    def test_should_not_show_a_character_count_where_it_is_not_known(self):
        # the tile's row; the table has the column in any case, with "-" where the count is missing
        tile_row = '<span><i class="fas fa-users fa-fw"></i> Characters</span>'
        self.assertNotContains(self.get(self.leader, "index"), tile_row)

    def test_should_offer_a_filter_for_the_corporation_tiles(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, 'data-eos-auth-monitor-filter=".eos-auth-monitor-corporation"')
        self.assertRegex(response.content.decode(), r"eos_auth_monitor/js/filter[^\"]*\.js")
        # name and ticker are what the filter searches
        self.assertContains(response, 'data-eos-auth-monitor-filter-text="Corp 2002 C2002"')
        self.assertContains(response, 'data-eos-auth-monitor-filter-text="Corp 2001 C2001"')

    def test_should_have_no_filter_without_corporations(self):
        store_snapshot(snapshot_data([]))

        response = self.get(self.leader, "index")

        self.assertNotContains(response, "data-eos-auth-monitor-filter=")

    def test_should_put_the_corporation_with_the_most_problems_first_on_the_overview(self):
        response = self.get(self.leader, "index")
        content = response.content.decode()

        # 2002 has the account with a problem, 2001 none
        first = reverse("eos_auth_monitor:corporation", args=[2002])
        second = reverse("eos_auth_monitor:corporation", args=[2001])
        self.assertLess(content.index(f'href="{first}" class="stretched-link'), content.index(f'href="{second}" class="stretched-link'))

    def test_should_put_the_mains_with_the_most_problems_first_on_the_alliance_wide_service_list(self):
        response = self.get(self.leader, "service", "discord")

        # Char 2201 (Corp 2002) has a problem, Char 1101 (Corp 2001) none
        content = response.content.decode()
        self.assertLess(content.index("Char 2201"), content.index("Char 1101"))

    def test_should_list_only_the_mains_in_the_service_list_of_a_corporation(self):
        snapshot = Snapshot.objects.get()
        alt = character_row(2202, [AUDIT_MISSING], corporation_id=2002)
        snapshot.data["corporations"][1]["accounts"][0]["characters"].append(alt)
        snapshot.save()

        response = self.get(self.leader, "corporation_service", 2002, "discord")

        self.assertContains(response, reverse("eos_auth_monitor:account", args=[22]), count=1)
        self.assertContains(response, "Char 2201")
        self.assertNotContains(response, "Char 2202")
        self.assertContains(response, "not linked")

    def test_should_show_no_problems_in_the_service_list_of_a_corporation(self):
        response = self.get(self.leader, "corporation_service", 2002, "discord")

        self.assertNotContains(response, "eos-auth-monitor-problem")
        self.assertNotContains(response, "text-bg-danger")
        self.assertNotContains(response, "<th>Problems</th>")

    def test_should_count_connections_across_the_alliance(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, "Connections")
        # one of the two accounts linked Discord
        self.assertContains(response, '<span class="fw-bold">1</span>', count=1, html=True)

    def test_should_make_the_tables_sortable(self):
        pages = [("account", 22), ("corporation_service", 2002, "discord"), ("service", "discord"), ("index",)]
        for name, *args in pages:
            with self.subTest(name):
                self.assertContains(self.get(self.leader, name, *args), "eos-auth-monitor-sortable")

    def test_should_list_every_member_of_a_corporation(self):
        from eos_auth_monitor.models import Snapshot

        snapshot = Snapshot.objects.get(pk=1)
        row = snapshot.data["corporations"][0]
        row["member_count"] = 3
        row["unregistered"] = [{"id": 7777, "name": "Stranger"}]
        row["other_mains"] = [
            {
                "user_id": 99,
                "main_id": 9900,
                "main_name": "Visitor main",
                "main_corporation_name": "Corp 5005",
                "characters": [{"id": 9002, "name": "Visitor alt"}],
            }
        ]
        snapshot.save()

        response = self.get(self.leader, "corporation", 2001)

        # a character Auth does not know gets a line of the compact list, not a card
        self.assertContains(response, '<span class="text-truncate">Stranger</span>', html=False)
        self.assertNotContains(response, '<h6 class="mb-1 text-truncate">Stranger</h6>')
        self.assertContains(response, 'class="badge text-bg-danger text-wrap">Not registered in Auth</span>')
        self.assertNotContains(response, "eos-auth-monitor-sortable")
        self.assertContains(response, "Visitor main")
        self.assertContains(response, "Visitor alt")
        self.assertContains(response, "Registered in Auth")

    def test_should_say_which_corporation_has_how_many_problem_accounts(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, 'class="fs-4 fw-bold lh-1 text-danger">1</span>')
        self.assertContains(response, '<span class="small">account with problems</span>')
        self.assertContains(response, '<i class="fas fa-circle-check"></i> No problems', count=1)

    def test_should_count_the_problems_of_the_corporation_itself(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"].append("corp_token_missing")
        snapshot.data["corporations"][0]["problems"] = [{"check": "corp_token_missing", "detail": []}]
        snapshot.save()

        response = self.get(self.leader, "index")

        self.assertContains(response, "+ 1 Corporation problem")

    def test_should_show_the_overview_as_a_table_too(self):
        response = self.get(self.leader, "index")
        content = response.content.decode()

        self.assertContains(response, 'data-eos-auth-monitor-view-pane="table"')
        self.assertContains(response, "eos-auth-monitor-overview-table")
        # a line per Corporation, most problems first, marked for the filter like the tiles
        self.assertContains(response, '<tr class="eos-auth-monitor-corporation"', count=2)
        table = content[content.index("eos-auth-monitor-overview-table"):]
        self.assertLess(table.index("Corp 2002"), table.index("Corp 2001"))
        self.assertRegex(content, r"eos_auth_monitor/js/view[^\"]*\.js")

    def test_should_show_the_table_first(self):
        content = self.get(self.leader, "index").content.decode()

        # the table pane visible, the tiles hidden, the table button pressed
        self.assertIn('<div class="card" data-eos-auth-monitor-view-pane="table">', content)
        self.assertRegex(content, r'class="[^"]*\bd-none" data-eos-auth-monitor-view-pane="tiles"')
        self.assertRegex(content, r'active" aria-pressed="true"\s+data-eos-auth-monitor-view="table"')

    def test_should_keep_the_tiles_where_there_is_no_corporation(self):
        store_snapshot(snapshot_data([]))

        content = self.get(self.leader, "index").content.decode()

        self.assertNotIn('data-eos-auth-monitor-view-pane="table"', content)
        self.assertRegex(content, r'g-3" data-eos-auth-monitor-view-pane="tiles"')
        self.assertIn("No Corporation of the Alliance is known to Auth.", content)

    def test_should_offer_to_show_only_corporations_with_problems(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, 'data-eos-auth-monitor-filter-problems="#eos-auth-monitor-problems-only"')
        self.assertContains(response, 'id="eos-auth-monitor-problems-only"')
        # tile and table line of each Corporation
        self.assertContains(response, 'data-eos-auth-monitor-problems="1"', count=2)
        self.assertContains(response, 'data-eos-auth-monitor-problems="0"', count=2)

    def test_should_list_what_to_do_on_the_corporation_page(self):
        snapshot = Snapshot.objects.get()
        row = snapshot.data["corporations"][1]
        row["accounts"].append(account_row(33, 3301, [character_row(3301, [AUDIT_MISSING], corporation_id=2002)], {}))
        row["accounts"].append(account_row(44, 4401, corporation_id=2002))
        row["member_count"] = 5
        row["unregistered"] = [{"id": 7001, "name": "Stranger A"}, {"id": 7002, "name": "Stranger B"}]
        snapshot.save()

        # without aa-charlink, whether or not this instance has it
        with patch("eos_auth_monitor.views._charlink_url", return_value=None):
            response = self.get(self.leader, "corporation", 2002)
        content = response.content.decode()

        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]
        # one group per failed check, with the mains concerned and their names ready to copy
        self.assertIn("Audit missing", todos)
        self.assertIn('data-eos-auth-monitor-copy="Char 2201, Char 3301"', todos)
        self.assertIn(reverse("eos_auth_monitor:account", args=[33]), todos)
        self.assertNotIn("Char 4401", todos)
        self.assertIn("The player adds this character in the corptools Character Audit.", todos)
        # and the members Auth does not know
        self.assertIn('data-eos-auth-monitor-copy="Stranger A, Stranger B"', todos)
        self.assertRegex(content, r"eos_auth_monitor/js/copy[^\"]*\.js")

    def test_should_name_charlink_in_the_to_do_list_where_it_is_installed(self):
        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            response = self.get(self.leader, "corporation", 2002)
        content = response.content.decode()

        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]
        self.assertIn("The player ticks Character Audit in CharLink and logs in with this character.", todos)
        self.assertNotIn("The player adds this character in the corptools Character Audit.", todos)

    def test_should_have_nothing_to_do_where_nothing_is_wrong(self):
        self.assertNotContains(self.get(self.leader, "corporation", 2001), "eos-auth-monitor-todos")

    def test_should_give_only_the_mains_with_problems_a_card(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["accounts"].append(account_row(44, 4401, corporation_id=2002))
        snapshot.save()

        response = self.get(self.leader, "corporation", 2002)
        content = response.content.decode()

        fine = content[content.index("eos-auth-monitor-problem-free"):]
        self.assertIn("Char 4401", fine)
        self.assertNotIn("Char 2201", fine)
        self.assertContains(response, 'class="card h-100 border-danger"', count=1)

    def test_should_put_a_hint_and_the_app_to_each_problem_of_an_account(self):
        # without aa-charlink, whether or not this instance has it
        with patch("eos_auth_monitor.views._charlink_url", return_value=None):
            response = self.get(self.leader, "account", 22)

        self.assertContains(response, "The player adds this character in the corptools Character Audit.")
        url = reverse("corptools:react")
        self.assertContains(response, f'<a href="{url}" class="text-nowrap eos-auth-monitor-fix">')

    def test_should_put_a_hint_to_each_problem_of_the_corporation(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"].append("corp_token_missing")
        snapshot.data["corporations"][1]["problems"] = [{"check": "corp_token_missing", "detail": []}]
        snapshot.save()

        # without aa-charlink, whether or not this instance has it
        with patch("eos_auth_monitor.views._charlink_url", return_value=None):
            response = self.get(self.leader, "corporation", 2002)

        self.assertContains(response, "A Director adds a Corporation token in the corptools Corporation Audit.")
        url = reverse("corptools:corp_react")
        self.assertContains(response, f'<a href="{url}" class="text-nowrap eos-auth-monitor-fix">')

    CORPORATION_PROBLEMS = ["corp_token_missing", "structures_no_owner", "structures_owner_inactive"]

    def header(self, name, *args, charlink):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"] += self.CORPORATION_PROBLEMS
        snapshot.data["corporations"][1]["problems"] = [{"check": key, "detail": []} for key in self.CORPORATION_PROBLEMS]
        snapshot.save()
        with patch("eos_auth_monitor.views._charlink_url", return_value=charlink):
            content = self.get(self.leader, name, *args).content.decode()
        header = content[content.index('<div class="card mb-3">'):content.index("row row-cols-1 row-cols-sm-2")]
        links = re.findall(r'<a href="([^"]*)" class="text-nowrap eos-auth-monitor-fix">\s*([^<]*?)\s*<', header)
        return header, links

    def test_should_link_the_corporations_problems_to_charlink(self):
        for name, *args in [("corporation", 2002), ("corporation_service", 2002, "discord"), ("account", 22)]:
            with self.subTest(name):
                header, links = self.header(name, *args, charlink="/charlink/")

                # the owner an admin switched off is nothing CharLink can do: its hint stays, without a link
                self.assertEqual(links, [("/charlink/", "CharLink"), ("/charlink/", "CharLink")])
                # Corporation problems count as problems: red like the character problems
                self.assertEqual(re.findall(r'<span class="badge (text-bg-\w+) text-wrap">', header), ["text-bg-danger"] * 3)
                self.assertIn(
                    "A Director ticks Corporation Audit in CharLink and logs in with the Director character.", header
                )
                self.assertIn(
                    "A character with the Station Manager role ticks Structures in CharLink and logs in.", header
                )
                self.assertIn("An admin switches the owner on again in the aa-structures admin.", header)
                self.assertNotIn("in the corptools Corporation Audit.", header)
                self.assertNotIn("adds the Corporation as an owner in aa-structures.", header)

    def test_should_link_the_corporations_problems_to_their_apps_without_charlink(self):
        # whether or not this instance has aa-charlink
        header, links = self.header("corporation", 2002, charlink=None)

        self.assertEqual(
            links,
            [
                (reverse("corptools:corp_react"), "corptools - Corporation Audit"),
                (reverse("structures:index"), "aa-structures"),
            ],
        )
        self.assertNotIn("CharLink", header)

    def gauge(self, content, icon, label):
        """Percentage and the line below it of the statistic tile with `icon` and `label`."""
        match = re.search(
            rf'<i class="{icon} fa-lg mb-2"></i>\s*<div class="fs-3 fw-bold [^"]+">\s*(\S+)&nbsp;%\s*</div>\s*'
            rf'<div class="small">{label}</div>\s*<div class="small text-body-secondary">\s*(.*?)\s*</div>',
            content,
            re.DOTALL,
        )
        return match.groups() if match else None

    def test_should_show_the_checks_apps_as_tiles_on_the_corporation_page(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"] += ["corp_token_missing", "structures_no_owner"]
        snapshot.data["corporations"][1]["problems"] = [{"check": "corp_token_missing", "detail": []}]
        snapshot.save()

        content = self.get(self.leader, "corporation", 2002).content.decode()

        self.assertEqual(self.gauge(content, "fas fa-user-check", "Character Audit"), ("0", "0 of 1"))
        self.assertEqual(
            self.gauge(content, "fas fa-building-circle-check", "Corporation Audit"), ("0", "Corporation token missing")
        )
        self.assertEqual(self.gauge(content, "fas fa-tower-broadcast", "Structures"), ("100", "No problems"))
        # the apps come before the services, and no longer as lines in the header
        self.assertLess(content.index('<div class="small">Structures</div>'), content.index('<div class="small">Discord</div>'))
        header = content[content.index('<div class="card mb-3">'):content.index("row row-cols-2 row-cols-md-4")]
        self.assertNotIn("fas fa-user-check", header)

    def test_should_keep_the_checks_apps_as_lines_on_the_account_page(self):
        content = self.get(self.leader, "account", 22).content.decode()

        self.assertIsNone(self.gauge(content, "fas fa-user-check", "Character Audit"))
        self.assertIn('<span class="text-truncate"><i class="fas fa-user-check fa-fw"></i> Character Audit</span>', content)

    def test_should_fold_away_the_characters_without_problems(self):
        snapshot = Snapshot.objects.get()
        account = snapshot.data["corporations"][1]["accounts"][0]
        account["characters"].append(character_row(2202, corporation_id=2002))
        snapshot.save()

        response = self.get(self.leader, "account", 22)
        content = response.content.decode()

        table = content[content.index("eos-auth-monitor-sortable"):content.index("</table>")]
        folded = content[content.index("eos-auth-monitor-problem-free"):content.index("</details>")]
        self.assertIn("Char 2201", table)
        self.assertNotIn("Char 2202", table)
        self.assertIn("Char 2202", folded)
        self.assertIn("1 character without problems", folded)

    def test_should_number_the_characters_on_from_the_table_into_the_folded_list(self):
        snapshot = Snapshot.objects.get()
        account = snapshot.data["corporations"][1]["accounts"][0]
        account["characters"] += [character_row(2202, corporation_id=2002), character_row(2203, corporation_id=2002)]
        snapshot.save()

        content = self.get(self.leader, "account", 22).content.decode()

        table = content[content.index("eos-auth-monitor-sortable"):content.index("</table>")]
        folded = content[content.index("eos-auth-monitor-problem-free"):content.index("</details>")]
        self.assertEqual(re.findall(r'eos-auth-monitor-number">(\d+)<', table), ["1"])
        self.assertEqual(re.findall(r'eos-auth-monitor-number">(\d+)<', folded), ["2", "3"])

    def test_should_link_each_character_to_its_character_audit(self):
        snapshot = Snapshot.objects.get()
        account = snapshot.data["corporations"][1]["accounts"][0]
        account["characters"].append(character_row(2202, corporation_id=2002))
        snapshot.save()

        response = self.get(self.leader, "account", 22)
        content = response.content.decode()

        table = content[content.index("eos-auth-monitor-sortable"):content.index("</table>")]
        folded = content[content.index("eos-auth-monitor-problem-free"):content.index("</details>")]
        problem_url = reverse("corptools:reactmain", args=[2201])
        fine_url = reverse("corptools:reactmain", args=[2202])
        self.assertIn(f'<a href="{problem_url}" class="text-break">Char 2201</a>', table)
        self.assertIn(f'<a href="{fine_url}" class="text-break">Char 2202</a>', folded)

    def test_should_say_when_no_character_of_an_account_has_a_problem(self):
        response = self.get(self.leader, "account", 11)

        self.assertContains(response, "No character of this account has a problem.")
        self.assertNotContains(response, "eos-auth-monitor-sortable")
        self.assertContains(response, "1 character without problems")

    def test_should_say_how_many_characters_were_left_out(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["left_out"] = 2
        snapshot.save()

        response = self.get(self.leader, "account", 11)

        self.assertContains(response, "2 characters outside the Alliance are neither shown nor checked here.")

    def test_should_not_mention_left_out_characters_when_there_are_none(self):
        # also a snapshot from before the count existed
        response = self.get(self.leader, "account", 11)

        self.assertNotContains(response, "eos-auth-monitor-left-out")

    def test_should_say_when_a_corporation_is_not_in_the_overview(self):
        outsider = make_user("outsider", BASIC_ACCESS, corporation_id=2999)

        response = self.get(outsider, "corporation", 2999)

        self.assertContains(response, "This Corporation is not part of the overview.")

    def test_should_say_when_there_is_no_snapshot_yet(self):
        from eos_auth_monitor.models import Snapshot

        Snapshot.objects.all().delete()

        self.assertContains(self.get(self.leader, "index"), "The overview has not been built yet.")

    def test_should_say_when_the_snapshot_is_of_another_alliance(self):
        configure(alliance_id=ALLIANCE_ID + 1)

        self.assertContains(self.get(self.leader, "index"), "The Alliance was changed.")


class TestMetricsFooter(ViewTestCase):
    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        snapshot.data["metrics"] = {
            "seconds": 3.5,
            "phases": {"accounts": 0.5},
            "queries": 40,
            "query_seconds": 1.25,
            "corporations": 2,
            "accounts": 5,
            "characters": 9,
            "member_lists": 1,
            "payload_bytes": 20480,
        }
        snapshot.save()

    def test_should_show_the_cost_of_the_last_rebuild_to_leadership(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, "Last rebuild 3.5 s, 40 queries (1.25 s)")
        self.assertContains(response, "2 Corporations, 5 accounts, 9 characters")
        self.assertContains(response, "20 KB stored")
        self.assertContains(response, "Reading accounts: 0.5 s")

    def test_should_show_the_member_lists_only_when_they_are_fetched(self):
        self.assertNotContains(self.get(self.leader, "index"), "member lists 1/2")

        data = Snapshot.objects.get()
        data.data["members_fetched"] = True
        data.save()

        self.assertContains(self.get(self.leader, "index"), "member lists 1/2")

    def test_should_keep_it_from_a_ceo(self):
        self.assertNotContains(self.get(self.ceo, "corporation", 2001), "Last rebuild")

    def test_should_show_nothing_for_a_snapshot_without_figures(self):
        snapshot = Snapshot.objects.get()
        del snapshot.data["metrics"]
        snapshot.save()

        self.assertNotContains(self.get(self.leader, "index"), "Last rebuild")


class TestSettings(ViewTestCase):
    def post(self, data):
        self.client.force_login(self.admin)
        with patch("eos_auth_monitor.views.update_snapshot") as task:
            response = self.client.post(reverse("eos_auth_monitor:settings"), data)
        return response, task

    def test_should_offer_the_alliance_as_a_searchable_dropdown(self):
        response = self.get(self.admin, "settings")

        self.assertContains(response, "data-eos-auth-monitor-search")
        self.assertContains(response, "tom-select")

    def test_should_group_the_checks_by_app(self):
        response = self.get(self.admin, "settings")

        self.assertContains(response, "corptools - Character Audit")
        self.assertContains(response, "corptools - Corporation Audit")
        # a group is offered only when the app it reads from is installed
        if is_app_installed("structures"):
            self.assertContains(response, "aa-structures")
        else:
            self.assertNotContains(response, "aa-structures")

    def test_should_store_the_switched_off_checks_and_rebuild(self):
        alliance = make_alliance(ALLIANCE_ID + 5)
        data = {
            "alliance": alliance.pk,
            "stale_after_days": "7",
            "critical_scope_count": "5", "activity_days": "30",
            "check_char_audit_missing": "on",
        }

        response, task = self.post(data)

        self.assertRedirects(response, reverse("eos_auth_monitor:settings"))
        config = MonitorConfiguration.get_solo()
        self.assertEqual(config.alliance, alliance)
        self.assertEqual(config.stale_after_days, 7)
        self.assertNotIn("char_audit_missing", config.disabled_checks)
        self.assertIn("char_scopes_missing", config.disabled_checks)
        task.delay.assert_called_once_with()

    def test_should_offer_and_store_the_limit_to_the_alliance_characters(self):
        response = self.get(self.admin, "settings")
        self.assertContains(response, 'name="alliance_characters_only"')
        self.assertFalse(MonitorConfiguration.get_solo().alliance_characters_only)

        self.post(
            {
                "alliance": make_alliance().pk,
                "critical_scope_count": "5",
                "activity_days": "30",
                "alliance_characters_only": "on",
            }
        )

        self.assertTrue(MonitorConfiguration.get_solo().alliance_characters_only)

    def test_should_offer_the_corptools_sections_and_scopes(self):
        response = self.get(self.admin, "settings")

        self.assertContains(response, "Corporation Audit: sections that count")
        self.assertContains(response, 'value="observers"')
        self.assertContains(response, "esi-industry.read_corporation_mining.v1")

    def test_should_store_what_is_left_out_of_the_corptools_checks(self):
        from eos_auth_monitor.sources import corptools

        sections = [key for key, _label in corptools.corporation_sections() if key != "observers"]
        scopes = [scope for scope in corptools.corporation_scopes() if scope != "esi-industry.read_corporation_mining.v1"]

        self.post(
            {
                "alliance": make_alliance().pk,
                "critical_scope_count": "5",
                "activity_days": "30",
                "corporation_sections": sections,
                "corporation_scopes": scopes,
                "character_sections": [key for key in corptools.character_sections()],
                "character_scopes": corptools.character_scopes(),
            }
        )

        config = MonitorConfiguration.get_solo()
        self.assertEqual(config.excluded_corporation_sections, ["observers"])
        self.assertEqual(config.excluded_corporation_scopes, ["esi-industry.read_corporation_mining.v1"])
        self.assertEqual(config.excluded_character_sections, [])
        self.assertEqual(config.excluded_character_scopes, [])

    def test_should_keep_the_state_of_checks_whose_app_is_missing(self):
        configure(disabled_checks=["structures_no_owner"])

        # a valid form, or nothing is stored and the state stays whatever the code does
        response, _task = self.post(
            {"alliance": make_alliance().pk, "critical_scope_count": "5", "activity_days": "30"}
        )

        self.assertEqual(response.status_code, 302)

        self.assertIn("structures_no_owner", MonitorConfiguration.get_solo().disabled_checks)

    def unchanged(self, **changes):
        """The settings form as the page posts it untouched, with `changes` on top."""
        form = MonitorConfigurationForm(instance=MonitorConfiguration.get_solo())
        data = {name: form[name].value() for name in form.fields}
        data.update(changes)
        # the test client cannot send None; an empty field is left out by the browser too
        return {name: value for name, value in data.items() if value is not None}

    def test_should_store_the_notice_without_a_rebuild(self):
        response, task = self.post(self.unchanged(member_notice="  Read the wiki.  "))

        self.assertRedirects(response, reverse("eos_auth_monitor:settings"))
        self.assertEqual(MonitorConfiguration.get_solo().member_notice, "Read the wiki.")
        task.delay.assert_not_called()

    def test_should_rebuild_when_more_than_the_notice_changed(self):
        _response, task = self.post(self.unchanged(member_notice="Read the wiki.", alliance_characters_only=True))

        task.delay.assert_called_once_with()

    def test_should_store_the_mumble_start_date_without_a_rebuild(self):
        response, task = self.post(self.unchanged(activity_start="2026-11-01"))

        self.assertRedirects(response, reverse("eos_auth_monitor:settings"))
        self.assertEqual(MonitorConfiguration.get_solo().activity_start, datetime.date(2026, 11, 1))
        task.delay.assert_not_called()
        self.assertContains(self.get(self.admin, "settings"), 'name="activity_start" value="2026-11-01"')

    def test_should_offer_and_store_the_scope_threshold(self):
        self.assertContains(self.get(self.admin, "settings"), 'name="critical_scope_count" value="5"')

        _response, task = self.post(self.unchanged(critical_scope_count=3))

        self.assertEqual(MonitorConfiguration.get_solo().critical_scope_count, 3)
        task.delay.assert_called_once_with()

    def test_should_refuse_a_scope_threshold_below_one(self):
        response, _task = self.post(self.unchanged(critical_scope_count=0))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(MonitorConfiguration.get_solo().critical_scope_count, 5)

    def test_should_store_a_notice_of_blanks_empty(self):
        configure(member_notice="Old")

        self.post(self.unchanged(member_notice="  \n "))

        self.assertEqual(MonitorConfiguration.get_solo().member_notice, "")


class TestMemberNotice(ViewTestCase):
    """The notice from the settings on My account and My Corporation, and nowhere else."""

    NOTICE = "Read the wiki.\n<b>Now</b>"
    BOX = "eos-auth-monitor-notice"

    def setUp(self):
        super().setUp()
        self.member = make_user("member", VIEW_OWN, corporation_id=2002)
        configure(member_notice=self.NOTICE)

    def test_should_show_the_notice_on_my_account(self):
        response = self.get(self.member, "own_account")

        self.assertContains(response, self.BOX)
        # line breaks kept, markup escaped
        self.assertContains(response, "Read the wiki.<br>&lt;b&gt;Now&lt;/b&gt;")

    def test_should_show_the_notice_on_my_corporation(self):
        for user in (self.ceo, self.leader):
            with self.subTest(user.username):
                self.assertContains(self.get(user, "corporation", 2001), self.BOX)

    def test_should_not_show_the_notice_elsewhere(self):
        pages = [
            (self.leader, "corporation", 2002),
            (self.leader, "index"),
            (self.ceo, "account", 11),
            (self.ceo, "corporation_service", 2001, "discord"),
            (self.admin, "settings"),
        ]
        for user, name, *args in pages:
            with self.subTest(name):
                self.assertNotContains(self.get(user, name, *args), self.BOX)

    def test_should_show_no_box_while_the_notice_is_empty(self):
        configure(member_notice="")

        self.assertNotContains(self.get(self.member, "own_account"), self.BOX)
        self.assertNotContains(self.get(self.ceo, "corporation", 2001), self.BOX)


class TestScopeDetail(ViewTestCase):
    def test_should_name_two_scopes_and_keep_the_list_as_tooltip(self):
        scopes = ["esi-a.v1", "esi-b.v1", "esi-c.v1", "esi-d.v1"]
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["characters"] = [
            character_row(1101, [{"check": "char_scopes_missing", "detail": scopes}])
        ]
        snapshot.save()

        response = self.get(self.leader, "account", 11)

        self.assertContains(
            response, 'title="esi-a.v1, esi-b.v1, esi-c.v1, esi-d.v1">esi-a.v1, esi-b.v1 and 2 more</div>'
        )


class TestScopeWarnings(ViewTestCase):
    """Account 11 of 2001 lacks two scopes, below the threshold of 3: a warning, not a problem."""

    WARNING_CARD = "border-warning eos-auth-monitor-warning-card"
    TODO_CARD = 'class="card border-{} mb-4 eos-auth-monitor-todos"'

    def setUp(self):
        super().setUp()
        self.snapshot = Snapshot.objects.get()
        self.snapshot.data["critical_scope_count"] = 3
        self.snapshot.data["checks"] = ["char_audit_missing", "char_scopes_missing"]
        self.snapshot.data["corporations"][0]["accounts"][0]["characters"] = [
            character_row(1101, [{"check": "char_scopes_missing", "detail": ["esi-a.v1", "esi-b.v1"]}])
        ]
        self.snapshot.save()

    def test_should_show_the_warned_main_as_a_warning_card_and_to_do(self):
        response = self.get(self.leader, "corporation", 2001)
        html = response.content.decode()

        self.assertRegex(html, re.compile(self.WARNING_CARD + r'">(?:(?!class="col").)*Char 1101', re.DOTALL))
        self.assertRegex(html, r'eos-auth-monitor-warning-todo">\s*<div[^>]*>\s*<span class="badge text-bg-warning')
        self.assertContains(response, "Scopes missing (warning)")
        self.assertContains(response, "group=char_scopes_missing_warning")
        # its only main is warned: no *Without problems* list
        self.assertNotIn("eos-auth-monitor-problem-free", html)

    def test_should_keep_the_card_red_with_another_problem(self):
        characters = self.snapshot.data["corporations"][0]["accounts"][0]["characters"]
        characters.append(character_row(1102, [AUDIT_MISSING]))
        self.snapshot.save()

        response = self.get(self.leader, "corporation", 2001)

        self.assertNotContains(response, self.WARNING_CARD)
        self.assertRegex(
            response.content.decode(), re.compile(r'border-danger">(?:(?!class="col").)*Char 1101', re.DOTALL)
        )

    def test_should_colour_the_todo_card_yellow_with_warnings_only(self):
        self.assertContains(self.get(self.leader, "corporation", 2001), self.TODO_CARD.format("warning"))

    def test_should_keep_the_todo_card_red_beside_the_warning(self):
        corporation = self.snapshot.data["corporations"][0]
        characters = [*corporation["accounts"][0]["characters"], character_row(1102, [AUDIT_MISSING])]
        marker = spy_network.SpyMarker("wallet", "ISK with hostiles", "Wallet entries with hostiles.")
        # the warned main 1101 plus one other kind of entry; the snapshot is saved per case
        others = {
            "problem": [patch.dict(corporation["accounts"][0], characters=characters)],
            "unregistered": [patch.dict(corporation, unregistered=[{"id": 7777, "name": "Stranger"}])],
            "spy": [
                patch.object(spy_network, "can_view", return_value=True),
                patch.object(spy_network, "character_markers", return_value={1101: [marker]}),
                patch.object(spy_network, "kinds", return_value=("wallet",)),
            ],
            "gm": [
                patch.object(gm_transactions, "can_view", return_value=True),
                patch.object(gm_transactions, "character_ids", return_value={1101}),
            ],
        }
        for other, patches in others.items():
            with self.subTest(other), ExitStack() as stack:
                for each in patches:
                    stack.enter_context(each)
                self.snapshot.save()

                response = self.get(self.leader, "corporation", 2001)

                self.assertContains(response, self.TODO_CARD.format("danger"))
                self.assertNotContains(response, self.TODO_CARD.format("warning"))

    def test_should_not_count_the_warning_on_the_overview(self):
        response = self.get(self.leader, "index")

        # 2002's tile and table line have a problem; 2001's warning makes neither
        self.assertContains(response, 'data-eos-auth-monitor-problems="1"', count=2)
        self.assertContains(response, 'data-eos-auth-monitor-problems="0"', count=2)

    def test_should_show_the_warning_on_the_account_page(self):
        response = self.get(self.leader, "account", 11)

        self.assertContains(response, '<span class="badge text-bg-warning text-wrap">Scopes missing</span>')
        self.assertContains(response, "eos-auth-monitor-warning-marker")
        self.assertNotContains(response, '<span class="badge text-bg-danger text-wrap">Scopes missing</span>')

    def test_should_export_the_warnings_as_a_group(self):
        self.client.force_login(self.leader)
        url = reverse("eos_auth_monitor:corporation_export", args=[2001])

        response = self.client.get(url, {"group": "char_scopes_missing_warning"})

        self.assertEqual(list(csv.reader(io.StringIO(response.content.decode("utf-8-sig")))), [["Name"], ["Char 1101"]])


class TestOwnAccount(ViewTestCase):
    """A member with view_own: their own account and nothing else."""

    def setUp(self):
        super().setUp()
        self.member = make_user("member", VIEW_OWN, corporation_id=2002)
        snapshot = Snapshot.objects.get()
        main_id = self.member.profile.main_character.character_id
        problem = character_row(main_id, [AUDIT_MISSING], corporation_id=2002)
        snapshot.data["corporations"][1]["accounts"].append(
            account_row(self.member.pk, main_id, [problem, character_row(9901, corporation_id=2002)], {})
        )
        snapshot.save()

    def test_should_send_a_member_to_their_own_account(self):
        response = self.get(self.member, "index")

        self.assertRedirects(response, reverse("eos_auth_monitor:own_account"))

    def test_should_show_the_own_problems_and_what_to_do(self):
        response = self.get(self.member, "own_account")

        self.assertContains(response, f"Char {self.member.profile.main_character.character_id}")
        self.assertContains(response, "eos-auth-monitor-fix")
        self.assertContains(response, '<small class="text-muted">My account</small>')
        self.assertContains(response, "1 character without problems")

    def test_should_tell_a_member_about_their_characters_left_out(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["accounts"][-1]["left_out"] = 1
        snapshot.save()

        response = self.get(self.member, "own_account")

        self.assertContains(
            response, "1 of your characters is outside the Alliance and neither shown nor checked here."
        )

    def test_should_ask_a_member_whether_a_character_is_missing(self):
        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            with_charlink = self.get(self.member, "own_account")
        with patch("eos_auth_monitor.views._charlink_url", return_value=None):
            without = self.get(self.member, "own_account")

        question = "Is one of your characters missing here?"
        self.assertContains(with_charlink, question)
        self.assertContains(with_charlink, '<a href="/charlink/" class="btn btn-sm btn-primary text-nowrap">CharLink')
        # without aa-charlink, Alliance Auth's own page adds the character
        self.assertContains(without, question)
        self.assertContains(without, f'<a href="{reverse("authentication:add_character")}"')

    def test_should_ask_about_missing_characters_also_without_an_account_in_the_overview(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["accounts"].pop()
        snapshot.save()

        response = self.get(self.member, "own_account")

        self.assertContains(response, "Your account is not part of the overview")
        self.assertContains(response, "Is one of your characters missing here?")

    def test_should_not_ask_leadership_about_someone_elses_characters(self):
        response = self.get(self.leader, "account", self.member.pk)

        self.assertNotContains(response, "Is one of your characters missing here?")
        self.assertNotContains(response, "of your characters")

    def test_should_speak_to_the_member_when_nothing_is_wrong(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["accounts"][-1]["characters"][0]["problems"] = []
        snapshot.save()

        own = self.get(self.member, "own_account")
        other = self.get(self.leader, "account", self.member.pk)

        self.assertContains(own, "None of your characters has a problem.")
        self.assertContains(other, "No character of this account has a problem.")

    def fix_links(self, response):
        return re.findall(r'<a href="([^"]*)" class="text-nowrap eos-auth-monitor-fix">\s*([^<]*?)\s*<', response.content.decode())

    def test_should_link_the_own_problems_to_charlink(self):
        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            response = self.get(self.member, "own_account")

        self.assertEqual(self.fix_links(response), [("/charlink/", "CharLink")])

    CHARLINK_HINT = "Tick Character Audit in CharLink and log in with this character."
    CHARLINK_HINT_ABOUT = "The player ticks Character Audit in CharLink and logs in with this character."
    CORPTOOLS_HINT = "The player adds this character in the corptools Character Audit."

    def test_should_tell_a_member_what_to_do_in_charlink(self):
        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            response = self.get(self.member, "own_account")

        self.assertContains(response, self.CHARLINK_HINT)
        self.assertNotContains(response, self.CHARLINK_HINT_ABOUT)
        self.assertNotContains(response, self.CORPTOOLS_HINT)

    @skipUnless(apps.is_installed("charlink"), "aa-charlink is not installed")
    def test_should_find_the_page_of_the_installed_charlink(self):
        response = self.get(self.member, "own_account")

        self.assertEqual(self.fix_links(response), [(reverse("charlink:index"), "CharLink")])

    def test_should_link_the_own_problems_to_the_checks_app_without_charlink(self):
        # whether or not this instance has aa-charlink
        with patch("eos_auth_monitor.views._charlink_url", return_value=None):
            response = self.get(self.member, "own_account")

        self.assertEqual(self.fix_links(response), [(reverse("corptools:react"), "corptools - Character Audit")])
        # still to the member, not about them
        self.assertContains(response, "Add this character in the corptools Character Audit.")
        self.assertNotContains(response, self.CORPTOOLS_HINT)
        self.assertNotContains(response, self.CHARLINK_HINT)

    def test_should_link_someone_elses_problems_to_charlink(self):
        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            response = self.get(self.leader, "account", self.member.pk)

        self.assertEqual(self.fix_links(response), [("/charlink/", "CharLink")])
        # about the player, not to them
        self.assertContains(response, self.CHARLINK_HINT_ABOUT)
        self.assertNotContains(response, self.CHARLINK_HINT)
        self.assertNotContains(response, self.CORPTOOLS_HINT)

    def test_should_link_the_corporations_problems_to_charlink_on_an_account(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"].append("corp_token_missing")
        snapshot.data["corporations"][1]["problems"] = [{"check": "corp_token_missing", "detail": []}]
        snapshot.save()

        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            response = self.get(self.leader, "account", self.member.pk)

        self.assertEqual(self.fix_links(response), [("/charlink/", "CharLink"), ("/charlink/", "CharLink")])

    def test_should_show_nothing_of_the_other_accounts(self):
        response = self.get(self.member, "own_account")

        # no header with the Corporation's figures, no link to its lists
        self.assertNotContains(response, "Accounts with problems")
        self.assertNotContains(response, "Char 2201")
        self.assertNotContains(response, reverse("eos_auth_monitor:corporation", args=[2002]))
        self.assertNotContains(response, reverse("eos_auth_monitor:corporation_service", args=[2002, "discord"]))

    def test_should_keep_a_member_out_of_the_other_pages(self):
        pages = [
            ("account", 22),
            ("corporation", 2002),
            ("corporation_service", 2002, "discord"),
            ("service", "discord"),
            ("settings",),
        ]
        for name, *args in pages:
            with self.subTest(name):
                response = self.get(self.member, name, *args)
                self.assertEqual(response.status_code, 403)

    def test_should_say_when_the_own_account_is_not_in_the_overview(self):
        outsider = make_user("outsider", VIEW_OWN, corporation_id=2999)

        response = self.get(outsider, "own_account")

        self.assertContains(response, "Your account is not part of the overview")

    def test_should_offer_the_own_account_in_the_navigation(self):
        response = self.get(self.member, "own_account")

        self.assertContains(response, f'href="{reverse("eos_auth_monitor:own_account")}"')
        self.assertNotContains(response, f'href="{reverse("eos_auth_monitor:index")}" class="nav-link')

    def test_should_let_a_member_follow_the_progress_bar(self):
        # every page polls it while a rebuild runs
        self.assertEqual(self.get(self.member, "rebuild_progress").status_code, 200)

    def test_should_keep_the_own_account_to_holders_of_view_own(self):
        response = self.get(self.ceo, "own_account")

        self.assertEqual(response.status_code, 403)


class TestDirectorCharlink(ViewTestCase):
    """A Director token without the sovereignty scope goes to the CharLink box charlink_hook.py adds."""

    SOVEREIGNTY = "esi-structures.read_corporation.v1"
    WALLETS = "esi-wallet.read_corporation_wallets.v1"
    ABOUT = "The Director clicks Add Token in the corptools Corporation Audit, ticks every box and logs in with this character."
    TO_MEMBER = "Click Add Token in the corptools Corporation Audit, tick every box and log in with this character."
    CHARLINK_ABOUT = "The Director ticks Corporation Audit (Full) in CharLink and logs in with this character."
    CHARLINK_TO_MEMBER = "Tick Corporation Audit (Full) in CharLink and log in with this character."

    def setUp(self):
        super().setUp()
        self.member = make_user("member", VIEW_OWN, corporation_id=2002)

    def director(self, *scopes):
        snapshot = Snapshot.objects.get()
        main_id = self.member.profile.main_character.character_id
        problem = {"check": "char_director_token_missing", "detail": list(scopes)}
        snapshot.data["corporations"][1]["accounts"].append(
            account_row(self.member.pk, main_id, [character_row(main_id, [problem], corporation_id=2002)], {})
        )
        snapshot.data["checks"].append("char_director_token_missing")
        snapshot.save()

    def get_with_charlink(self, user, name, *args):
        with patch("eos_auth_monitor.views._charlink_url", return_value="/charlink/"):
            return self.get(user, name, *args)

    def fix_links(self, response):
        return re.findall(r'<a href="([^"]*)" class="text-nowrap eos-auth-monitor-fix">\s*([^<]*?)\s*<', response.content.decode())

    def todos(self, response):
        content = response.content.decode()
        return content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]

    def test_should_send_the_director_to_charlink_for_the_sovereignty_scope(self):
        self.director(self.SOVEREIGNTY, self.WALLETS)

        response = self.get_with_charlink(self.leader, "account", self.member.pk)

        self.assertEqual(self.fix_links(response), [("/charlink/", "CharLink")])
        self.assertContains(response, self.CHARLINK_ABOUT)
        self.assertNotContains(response, self.ABOUT)

    def test_should_tell_the_member_to_tick_the_sovereignty_box(self):
        self.director(self.SOVEREIGNTY)

        response = self.get_with_charlink(self.member, "own_account")

        self.assertEqual(self.fix_links(response), [("/charlink/", "CharLink")])
        self.assertContains(response, self.CHARLINK_TO_MEMBER)
        self.assertNotContains(response, self.TO_MEMBER)

    def test_should_name_the_corporation_audit_without_charlink(self):
        # the check belongs to the Character Audit group, its token to the Corporation Audit
        self.director(self.SOVEREIGNTY)

        with patch("eos_auth_monitor.views._charlink_url", return_value=None):
            response = self.get(self.leader, "account", self.member.pk)

        self.assertEqual(self.fix_links(response), [(reverse("corptools:corp_react"), "corptools - Corporation Audit")])
        self.assertContains(response, self.ABOUT)

    def test_should_name_charlink_in_the_to_do_list_for_the_sovereignty_scope(self):
        self.director(self.SOVEREIGNTY)

        todos = self.todos(self.get_with_charlink(self.leader, "corporation", 2002))

        self.assertIn(self.CHARLINK_ABOUT, todos)
        self.assertNotIn(self.ABOUT, todos)


@skipUnless(
    apps.is_installed("charlink") and apps.is_installed("corptools"), "aa-charlink or corptools is not installed"
)
class TestCharlinkBox(MonitorTestCase):
    """The CharLink box the Director check sends a Director to."""

    def test_should_be_loaded_by_charlink(self):
        from charlink.app_imports import import_apps

        self.assertIn("eos_auth_monitor", import_apps())

    def test_should_ask_for_every_scope_the_director_check_demands(self):
        from eos_auth_monitor.charlink_hook import app_import
        from eos_auth_monitor.sources.corptools import corporation_scopes

        (box,) = app_import.imports

        self.assertEqual(set(corporation_scopes()) - set(box.scopes), set())
        self.assertEqual(box.field_label, "Corporation Audit (Full)")


class TestBrokerDown(ViewTestCase):
    def post(self, user, name, data):
        self.client.force_login(user)
        with patch("eos_auth_monitor.views.update_snapshot") as task:
            task.delay.side_effect = OperationalError("broker down")
            return self.client.post(reverse(f"eos_auth_monitor:{name}"), data, follow=True)

    def test_should_save_the_settings_and_say_the_rebuild_waits(self):
        alliance = make_alliance(ALLIANCE_ID + 7)

        data = {"alliance": alliance.pk, "critical_scope_count": "5", "activity_days": "30"}
        response = self.post(self.admin, "settings", data)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(MonitorConfiguration.get_solo().alliance, alliance)
        self.assertContains(response, "the task queue is not reachable")
        self.assertIsNone(progress.get()["state"])

    def test_should_say_the_rebuild_could_not_start(self):
        response = self.post(self.leader, "rebuild", {})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The rebuild could not be started")
        self.assertIsNone(progress.get()["state"])

    def test_should_keep_a_running_bar_when_a_second_start_fails(self):
        progress.step("members", 1, 2)

        self.post(self.leader, "rebuild", {})

        self.assertEqual(progress.get()["state"], progress.RUNNING)


class TestRebuild(ViewTestCase):
    def post(self, user, data=None):
        self.client.force_login(user)
        with patch("eos_auth_monitor.views.update_snapshot") as task:
            response = self.client.post(reverse("eos_auth_monitor:rebuild"), data or {})
        return response, task

    def test_should_go_back_to_the_page_it_came_from(self):
        page = reverse("eos_auth_monitor:corporation", args=[2002])

        response, _ = self.post(self.leader, {"next": page})

        self.assertRedirects(response, page)

    def test_should_never_send_anyone_elsewhere(self):
        response, _ = self.post(self.leader, {"next": "https://evil.example/"})

        self.assertRedirects(response, reverse("eos_auth_monitor:index"))

    def test_should_show_the_run_as_queued_at_once(self):
        self.post(self.leader)

        response = self.get(self.leader, "rebuild_progress")

        self.assertEqual(response.json()["state"], progress.QUEUED)

    def test_should_offer_the_button_and_the_progress_bar(self):
        response = self.get(self.leader, "index")

        self.assertContains(response, "eos-auth-monitor-rebuild")
        self.assertContains(response, reverse("eos_auth_monitor:rebuild_progress"))

    def test_should_report_the_phase_of_a_running_task(self):
        progress.step("members", 1, 2)

        data = self.get(self.ceo, "rebuild_progress").json()

        self.assertEqual(data, {"state": progress.RUNNING, "percent": 75, "phase": "Reading member lists"})

    def test_should_keep_users_without_permission_away_from_the_progress(self):
        self.assertEqual(self.get(make_user("nobody"), "rebuild_progress").status_code, 403)

    def test_should_start_the_task(self):
        response, task = self.post(self.leader)

        self.assertRedirects(response, reverse("eos_auth_monitor:index"))
        task.delay.assert_called_once_with()

    def test_should_not_let_a_ceo_start_it(self):
        response, task = self.post(self.ceo)

        self.assertEqual(response.status_code, 403)
        task.delay.assert_not_called()

    def test_should_only_start_it_on_post(self):
        self.client.force_login(self.leader)

        self.assertEqual(self.client.get(reverse("eos_auth_monitor:rebuild")).status_code, 405)


NAV_LINK = re.compile(r'<a class="nav-link ?(active)?" href="([^"]+)"')


class TestNavigation(ViewTestCase):
    def tabs(self, response):
        """(href, active) of each tab of the app navbar, in order."""
        return [
            (href, bool(active))
            for active, href in NAV_LINK.findall(response.content.decode())
            if href.startswith("/eos_auth_monitor/")
        ]

    def test_should_order_the_tabs_from_the_own_main_to_the_alliance(self):
        everyone = make_user("everyone", VIEW_OWN, BASIC_ACCESS, VIEW_ALL, MANAGE_SETTINGS, corporation_id=2001)

        hrefs = [href for href, _ in self.tabs(self.get(everyone, "settings"))]

        self.assertEqual(
            hrefs,
            [
                reverse("eos_auth_monitor:own_account"),
                reverse("eos_auth_monitor:corporation", args=[2001]),
                reverse("eos_auth_monitor:index"),
                reverse("eos_auth_monitor:settings"),
            ],
        )

    def test_should_give_each_permission_its_tab(self):
        member = make_user("member", VIEW_OWN, corporation_id=2002)
        cases = [
            (member, "own_account", [reverse("eos_auth_monitor:own_account")]),
            (self.ceo, "corporation", [reverse("eos_auth_monitor:corporation", args=[2001])]),
            (self.admin, "settings", [reverse("eos_auth_monitor:settings")]),
        ]
        for user, page, expected in cases:
            with self.subTest(user.username):
                args = [2001] if page == "corporation" else []
                self.assertEqual([href for href, _ in self.tabs(self.get(user, page, *args))], expected)

    def test_should_offer_leadership_the_own_corporation_as_well(self):
        hrefs = [href for href, _ in self.tabs(self.get(self.leader, "index"))]

        self.assertEqual(
            hrefs, [reverse("eos_auth_monitor:corporation", args=[2001]), reverse("eos_auth_monitor:index")]
        )

    def test_should_mark_the_tab_of_the_page(self):
        own_corporation = reverse("eos_auth_monitor:corporation", args=[2001])
        overview = reverse("eos_auth_monitor:index")
        cases = [
            (("index",), overview),
            (("service", "discord"), overview),
            (("corporation", 2001), own_corporation),
            (("account", 11), own_corporation),
            (("corporation_service", 2001, "discord"), own_corporation),
            # another Corporation is reached from the Alliance overview
            (("corporation", 2002), overview),
            (("account", 22), overview),
        ]
        for (name, *args), expected in cases:
            with self.subTest(name=name, args=args):
                active = [href for href, is_active in self.tabs(self.get(self.leader, name, *args)) if is_active]
                self.assertEqual(active, [expected])

    def test_should_mark_the_own_account_and_the_settings(self):
        member = make_user("member", VIEW_OWN, corporation_id=2002)

        own = [href for href, is_active in self.tabs(self.get(member, "own_account")) if is_active]
        settings = [href for href, is_active in self.tabs(self.get(self.admin, "settings")) if is_active]

        self.assertEqual(own, [reverse("eos_auth_monitor:own_account")])
        self.assertEqual(settings, [reverse("eos_auth_monitor:settings")])


class TestOwnAccountServices(ViewTestCase):
    def test_should_link_the_own_services_to_alliance_auths_services_page(self):
        member = make_user("member", VIEW_OWN, corporation_id=2001)
        snapshot = Snapshot.objects.get()
        main_id = member.profile.main_character.character_id
        snapshot.data["corporations"][0]["accounts"].append(account_row(member.pk, main_id, services={}))
        snapshot.save()

        response = self.get(member, "own_account")

        self.assertContains(response, f'<a href="{reverse("services:services")}" class="stretched-link"', count=1)

    def test_should_keep_the_corporation_list_on_someone_elses_account(self):
        response = self.get(self.ceo, "account", 11)

        self.assertNotContains(response, f'<a href="{reverse("services:services")}" class="stretched-link"')
        self.assertContains(
            response, f'<a href="{reverse("eos_auth_monitor:corporation_service", args=[2001, "discord"])}"'
        )

    def tile_colours(self, user, name, *args):
        """Service key -> colour of its tile (border, icon and text agree, or it fails)."""
        content = self.get(user, name, *args).content.decode()
        tiles = re.findall(
            r'<div class="card h-100 text-center border-(\w+)">\s*<div class="card-body position-relative">\s*'
            r'<i class="fa[bs] fa-(\w+) fa-lg mb-2 text-(\w+)"></i>\s*<div class="small">[^<]*</div>\s*'
            r'<div class="fw-bold text-(\w+)">',
            content,
        )
        self.assertTrue(all(border == icon == text for border, _, icon, text in tiles), tiles)
        return {icon_name: border for border, icon_name, _, _ in tiles}

    def with_all_services(self, user_id, main_id, **linked):
        snapshot = Snapshot.objects.get()
        snapshot.data["services"] = ["discord", "mumble", "qq", "telegram"]
        snapshot.data["corporations"][0]["accounts"] = [account_row(user_id, main_id, services=linked)]
        snapshot.save()

    def test_should_grey_out_unlinked_qq_and_telegram_on_my_account(self):
        member = make_user("member", VIEW_OWN, corporation_id=2001)
        self.with_all_services(member.pk, member.profile.main_character.character_id)

        self.assertEqual(
            self.tile_colours(member, "own_account"),
            {"discord": "danger", "headset": "danger", "qq": "secondary", "telegram": "secondary"},
        )

    def test_should_keep_a_linked_telegram_green_on_my_account(self):
        member = make_user("member", VIEW_OWN, corporation_id=2001)
        self.with_all_services(member.pk, member.profile.main_character.character_id, telegram=True)

        self.assertEqual(self.tile_colours(member, "own_account")["telegram"], "success")

    def test_should_keep_unlinked_qq_red_on_someone_elses_account(self):
        self.with_all_services(11, 1101, telegram=True)

        self.assertEqual(
            self.tile_colours(self.ceo, "account", 11),
            {"discord": "danger", "headset": "danger", "qq": "danger", "telegram": "success"},
        )


class TestCorporationExport(ViewTestCase):
    """The to-do list of 2002 as CSV: two mains without an audit, two members Auth does not know."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        row = snapshot.data["corporations"][1]
        row["accounts"].append(account_row(33, 3301, [character_row(3301, [AUDIT_MISSING], corporation_id=2002)], {}))
        row["member_count"] = 5
        # a name a spreadsheet would run as a formula
        row["unregistered"] = [{"id": 7001, "name": "Stranger A"}, {"id": 7002, "name": "=Stranger B"}]
        snapshot.save()

    def export(self, user, corporation_id=2002, group=None):
        self.client.force_login(user)
        url = reverse("eos_auth_monitor:corporation_export", args=[corporation_id])
        return self.client.get(url, {"group": group} if group else {})

    @staticmethod
    def lines(response):
        return list(csv.reader(io.StringIO(response.content.decode("utf-8-sig"))))

    def test_should_export_one_group_as_a_name_per_line(self):
        response = self.export(self.leader, group="char_audit_missing")

        self.assertEqual(response["Content-Type"], "text/csv; charset=utf-8")
        self.assertEqual(response["Content-Disposition"], 'attachment; filename="C2002-char_audit_missing.csv"')
        self.assertEqual(self.lines(response), [["Name"], ["Char 2201"], ["Char 3301"]])

    def test_should_export_the_unregistered_members(self):
        response = self.export(self.leader, group="unregistered")

        self.assertEqual(self.lines(response), [["Name"], ["Stranger A"], ["'=Stranger B"]])

    def test_should_export_the_whole_list_with_the_problem_of_each_name(self):
        response = self.export(self.leader)

        self.assertEqual(response["Content-Disposition"], 'attachment; filename="C2002-todo.csv"')
        self.assertEqual(
            self.lines(response),
            [
                ["Problem", "Name"],
                ["Audit missing", "Char 2201"],
                ["Audit missing", "Char 3301"],
                ["Not registered in Auth", "Stranger A"],
                ["Not registered in Auth", "'=Stranger B"],
            ],
        )

    def test_should_start_with_a_byte_order_mark_for_excel(self):
        self.assertTrue(self.export(self.leader).content.startswith("\ufeff".encode()))

    def test_should_export_only_what_the_viewer_may_see(self):
        self.assertEqual(self.export(self.ceo).status_code, 403)
        self.assertEqual(self.export(make_user("nobody")).status_code, 403)
        self.assertEqual(self.export(make_user("member", VIEW_OWN, corporation_id=2002)).status_code, 403)

    def test_should_let_the_ceo_export_the_own_corporation(self):
        ceo = make_user("ceo2", BASIC_ACCESS, corporation_id=2002)

        self.assertEqual(self.export(ceo).status_code, 200)

    def test_should_not_find_an_empty_or_unknown_group(self):
        self.assertEqual(self.export(self.leader, group="nonsense").status_code, 404)
        self.assertEqual(self.export(self.leader, corporation_id=2001).status_code, 404)
        self.assertEqual(self.export(self.leader, corporation_id=2999).status_code, 404)

    def test_should_offer_a_csv_button_beside_each_copy_button_and_for_the_whole_list(self):
        content = self.get(self.leader, "corporation", 2002).content.decode()
        url = reverse("eos_auth_monitor:corporation_export", args=[2002])

        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]
        self.assertIn(f'href="{url}"', todos)
        self.assertIn(f'href="{url}?group=char_audit_missing"', todos)
        self.assertIn(f'href="{url}?group=unregistered"', todos)
        # and once more beside the list of the unregistered members further down
        self.assertEqual(content.count(f'href="{url}?group=unregistered"'), 2)


class TestAltsInAnotherCorporation(ViewTestCase):
    """An alt counts in the Corporation it is in: its problems show there, beside its main's name."""

    def setUp(self):
        super().setUp()
        self.ceo_2002 = make_user("ceo2002", BASIC_ACCESS, corporation_id=2002)
        snapshot = Snapshot.objects.get()
        # account 11's main is in 2001; its alt with a problem is in 2002
        snapshot.data["corporations"][0]["accounts"][0]["characters"].append(
            character_row(1102, [AUDIT_MISSING], corporation_id=2002)
        )
        # and its main is a Director of 2001
        snapshot.data["corporations"][0]["directors"] = [
            {"id": 1101, "name": "Char 1101", "in_auth": True, "user_id": None, "main_name": None, "tokens": {}}
        ]
        snapshot.save()

    def test_should_show_the_alt_on_the_page_of_its_corporation(self):
        response = self.get(self.leader, "corporation", 2002)
        content = response.content.decode()

        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]
        self.assertIn('data-eos-auth-monitor-copy="Char 1101, Char 2201"', todos)
        self.assertContains(response, 'class="card h-100 border-danger"', count=2)
        self.assertContains(response, "Main in Corp 2001")
        self.assertContains(response, reverse("eos_auth_monitor:account", args=[11]))

    def test_should_name_the_other_corporations_of_the_alts_on_the_mains_card(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["characters"][0]["problems"] = [AUDIT_MISSING]
        snapshot.save()

        content = self.get(self.leader, "corporation", 2001).content.decode()

        card = main_cards(content)["Char 1101"]
        self.assertRegex(card, r'eos-auth-monitor-alt-corporations">\s*<i class="[^"]*"></i> Alts in Corp 2002\s*</div>')
        # the page of 2002 has no main with alts elsewhere: its own main's card has no such line
        self.assertNotIn("eos-auth-monitor-alt-corporations", self.get(self.leader, "corporation", 2002).content.decode())

    def link(self, corporation_id):
        url = reverse("eos_auth_monitor:corporation", args=[corporation_id])
        return f'<a href="{url}" class="eos-auth-monitor-corporation-link">Corp {corporation_id} [C{corporation_id}]</a>'

    def test_should_link_the_alts_corporation_in_the_table_and_not_the_mains(self):
        content = self.get(self.leader, "account", 11).content.decode()

        table = content[content.index("<tbody>"):content.index("</tbody>")]
        self.assertIn(self.link(2002), table)
        self.assertEqual(content.count("eos-auth-monitor-corporation-link"), 1)

    def test_should_link_the_alts_corporation_in_the_folded_list_and_on_my_account(self):
        viewer = make_user("viewer", VIEW_ALL, VIEW_OWN, corporation_id=2001)
        main_id = viewer.profile.main_character.character_id
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"].append(
            account_row(viewer.pk, main_id, [character_row(main_id), character_row(9901, corporation_id=2002)], {})
        )
        snapshot.save()

        for content in (
            self.get(self.leader, "account", viewer.pk).content.decode(),
            self.get(viewer, "own_account").content.decode(),
        ):
            folded = content[content.index("eos-auth-monitor-problem-free"):content.index("</details>")]
            self.assertIn(self.link(2002), folded)
            self.assertNotIn("Corp 2001 [C2001]</a>", folded)

    def test_should_not_link_a_corporation_the_viewer_may_not_open(self):
        # a CEO has the own Corporation's page only; a member without view_all none
        self.assertNotIn("eos-auth-monitor-corporation-link", self.get(self.ceo, "account", 11).content.decode())

    def test_should_not_link_a_corporation_outside_the_overview(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["characters"][1]["corporation_id"] = 3001
        snapshot.save()

        self.assertNotIn("eos-auth-monitor-corporation-link", self.get(self.leader, "account", 11).content.decode())

    def test_should_mark_a_main_without_problems_with_a_tooltip_icon(self):
        content = self.get(self.leader, "corporation", 2001).content.decode()
        listed = content[content.index("eos-auth-monitor-problem-free"):]

        self.assertRegex(listed, r'fa-right-to-bracket[^>]*eos-auth-monitor-alt-corporations" title="Alts in Corp 2002"')

    def test_should_keep_the_main_corporation_free_of_the_alts_problem(self):
        response = self.get(self.leader, "corporation", 2001)

        self.assertNotContains(response, "eos-auth-monitor-todos")
        self.assertNotContains(response, 'class="card h-100 border-danger"')

    def test_should_not_link_a_ceo_to_an_account_of_another_corporation(self):
        response = self.get(self.ceo_2002, "corporation", 2002)

        self.assertContains(response, "Main in Corp 2001")
        self.assertNotContains(response, reverse("eos_auth_monitor:account", args=[11]))
        self.assertContains(response, reverse("eos_auth_monitor:account", args=[22]))

    def test_should_list_only_the_own_mains_in_the_service_list(self):
        response = self.get(self.leader, "corporation_service", 2002, "discord")

        self.assertNotContains(response, reverse("eos_auth_monitor:account", args=[11]))
        self.assertContains(response, reverse("eos_auth_monitor:account", args=[22]))

    def test_should_hide_the_services_and_the_crown_of_a_visiting_main_from_a_ceo(self):
        card = main_cards(self.get(self.ceo_2002, "corporation", 2002).content.decode())["Char 1101"]

        self.assertNotIn("fa-discord", card)
        self.assertNotIn("eos-auth-monitor-director", card)

    def test_should_show_them_to_leadership(self):
        card = main_cards(self.get(self.leader, "corporation", 2002).content.decode())["Char 1101"]

        self.assertIn("fa-discord", card)
        self.assertIn("eos-auth-monitor-director", card)

    def section(self, user):
        """2002's page cut into the grid of its own mains and the section of mains elsewhere."""
        content = self.get(user, "corporation", 2002).content.decode()
        start = content.index("eos-auth-monitor-other-mains")
        return content[content.index("Mains of this Corporation"):start], content[start:]

    def test_should_card_the_main_elsewhere_in_a_section_of_its_own(self):
        grid, section = self.section(self.leader)

        self.assertIn("Char 2201", grid)
        self.assertNotIn("Char 1101", grid)
        self.assertIn("Main in Corp 2001", section)
        # the alts here, by name
        self.assertRegex(section, r'eos-auth-monitor-visiting-alts">\s*Char 1102\s*</div>')
        self.assertTrue(main_cards(grid + section)["Char 1101"].startswith('border-danger"'))

    def test_should_card_a_main_elsewhere_with_nothing_open(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["characters"][-1]["problems"] = []
        snapshot.save()

        _grid, section = self.section(self.ceo_2002)

        self.assertRegex(section, r'<div class="card h-100">\s*<div class="card-body position-relative')
        self.assertIn("Main in Corp 2001", section)
        self.assertIn("Char 1102", section)

    def test_should_name_a_main_from_the_member_list_once(self):
        snapshot = Snapshot.objects.get()
        row = next(row for row in snapshot.data["corporations"] if row["id"] == 2002)
        row["other_mains"] = [
            {
                "user_id": 11,
                "main_id": 1101,
                "main_name": "Char 1101",
                "main_corporation_name": "Corp 2001",
                "characters": [{"id": 1102, "name": "Char 1102"}],
            },
            {
                "user_id": 99,
                "main_id": 9900,
                "main_name": "Visitor main",
                "main_corporation_name": "Corp 5005",
                "characters": [{"id": 9002, "name": "Visitor alt"}],
            },
        ]
        snapshot.save()

        grid, section = self.section(self.leader)

        self.assertIn('Alts of mains in other Corporations <span class="badge text-bg-secondary">2</span>', grid)
        self.assertEqual(section.count("Char 1102"), 1)
        self.assertIn("Visitor main", section)
        self.assertIn("Visitor alt", section)


class TestAccountGroups(ViewTestCase):
    """The account's Auth groups, in brackets after the main's name in the title of the table."""

    def setUp(self):
        super().setUp()
        self.target = make_user("target", corporation_id=2001)
        main_id = self.target.profile.main_character.character_id
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"].append(account_row(self.target.pk, main_id, services={}))
        snapshot.save()
        state = State.objects.create(name="Group state", priority=9999)
        for name in ("Logistics", "Beta", "Handed out"):
            self.target.groups.add(Group.objects.create(name=name))
        Group.objects.get(name="Handed out").authgroup.states.add(state)

    def test_should_list_all_groups_sorted_with_the_states_groups_for_view_all(self):
        content = self.get(self.leader, "account", self.target.pk).content.decode()

        self.assertIn('eos-auth-monitor-groups">(Beta, Handed out, Logistics)</span>', content)

    def test_should_list_the_groups_for_the_corporations_ceo(self):
        response = self.get(self.ceo, "account", self.target.pk)

        self.assertContains(response, 'eos-auth-monitor-groups">(Beta, Handed out, Logistics)</span>')

    def test_should_list_the_own_groups_for_a_member(self):
        member = make_user("member2", VIEW_OWN, corporation_id=2001)
        member.groups.add(Group.objects.get(name="Beta"))
        snapshot = Snapshot.objects.get()
        main_id = member.profile.main_character.character_id
        snapshot.data["corporations"][0]["accounts"].append(account_row(member.pk, main_id, services={}))
        snapshot.save()

        response = self.get(member, "own_account")

        self.assertContains(response, 'eos-auth-monitor-groups">(Beta)</span>')

    def test_should_show_no_brackets_for_an_account_without_groups(self):
        self.target.groups.clear()

        response = self.get(self.leader, "account", self.target.pk)

        self.assertNotContains(response, "eos-auth-monitor-groups")


class TestDirectorIcon(ViewTestCase):
    """A crown on a main's card or line when a character of the account directs the main's Corporation."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        for row, director_id in zip(snapshot.data["corporations"], [1101, 2201]):
            row["directors"] = [{"id": director_id, "name": f"Char {director_id}", "in_auth": True,
                                 "user_id": None, "main_name": None, "tokens": {}}]
        snapshot.save()

    def test_should_crown_the_card_of_a_main_with_problems(self):
        content = self.get(self.leader, "corporation", 2002).content.decode()

        # from the card up to its portrait: the crown sits in the corner, before everything else
        card = content[content.index('class="card h-100 border-danger"'):]
        card = card[:card.index("<img")]
        self.assertIn("eos-auth-monitor-director position-absolute", card)
        self.assertIn("Director of the main's Corporation: Char 2201", card)

    def test_should_crown_the_line_of_a_main_without_problems(self):
        content = self.get(self.leader, "corporation", 2001).content.decode()

        line = content[content.index("eos-auth-monitor-problem-free"):]
        self.assertIn("eos-auth-monitor-director position-relative", line)
        self.assertIn("Director of the main's Corporation: Char 1101", line)

    def test_should_crown_nobody_without_directors(self):
        snapshot = Snapshot.objects.get()
        for row in snapshot.data["corporations"]:
            row["directors"] = []
        snapshot.save()

        self.assertNotContains(self.get(self.leader, "corporation", 2001), "eos-auth-monitor-director")
        self.assertNotContains(self.get(self.leader, "corporation", 2002), "eos-auth-monitor-director")


class TestCharacterDirectorIcon(ViewTestCase):
    """A crown beside each character on the account pages that directs its own Corporation."""

    def setUp(self):
        super().setUp()
        self.member = make_user("member", VIEW_OWN, corporation_id=2002)
        self.main_id = self.member.profile.main_character.character_id
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["accounts"].append(
            account_row(
                self.member.pk,
                self.main_id,
                [character_row(self.main_id, corporation_id=2002), character_row(9901, corporation_id=2002)],
                {},
            )
        )
        for row, director_id in zip(snapshot.data["corporations"], [9901, 2201]):
            row["directors"] = [{"id": director_id, "name": f"Char {director_id}", "in_auth": True,
                                 "user_id": None, "main_name": None, "tokens": {}}]
        snapshot.save()

    def test_should_crown_a_director_in_the_problem_table(self):
        content = self.get(self.leader, "account", 22).content.decode()

        row = content[content.index("<tbody>"):content.index("</tbody>")]
        self.assertIn('eos-auth-monitor-character-director" role="img" title="Director"', row)

    def test_should_crown_only_the_director_in_the_folded_list(self):
        content = self.get(self.member, "own_account").content.decode()

        folded = content[content.index("eos-auth-monitor-problem-free"):content.index("</details>")]
        # 9901 is listed as a Director of 2001, not of its own 2002; 2201 of 2002 is not this account's
        self.assertEqual(folded.count("eos-auth-monitor-character-director"), 0)
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["directors"][0]["id"] = 9901
        snapshot.save()
        folded = self.get(self.member, "own_account").content.decode()
        folded = folded[folded.index("eos-auth-monitor-problem-free"):folded.index("</details>")]
        self.assertEqual(folded.count("eos-auth-monitor-character-director"), 1)
        self.assertLess(folded.index("Char 9901"), folded.index("eos-auth-monitor-character-director"))


class TestCharacterAuditList(ViewTestCase):
    """Behind the Character Audit tile: every main with the checks its account fails."""

    def test_should_list_every_main_with_its_failed_checks(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["accounts"][0]["characters"].append(
            character_row(2202, [AUDIT_MISSING], corporation_id=2002)
        )
        snapshot.save()

        response = self.get(self.leader, "character_audit")

        content = response.content.decode()
        self.assertContains(response, "1 of 2 mains complete")
        self.assertContains(response, '<small class="text-muted">Character Audit</small>')
        # most problems first, each account linked; two characters fail the same check
        self.assertLess(content.index("Char 2201"), content.index("Char 1101"))
        self.assertContains(response, reverse("eos_auth_monitor:account", args=[11]))
        tags = content[content.index("eos-auth-monitor-tags"):]
        self.assertIn("Audit missing &times;2</span>", tags)
        self.assertContains(response, '<span class="badge text-bg-success">complete</span>', count=1)

    def test_should_not_exist_without_character_checks(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"] = ["corp_token_missing"]
        snapshot.save()

        self.assertEqual(self.get(self.leader, "character_audit").status_code, 404)

    def test_should_keep_everyone_but_leadership_out(self):
        self.assertEqual(self.get(self.ceo, "character_audit").status_code, 403)
        self.assertEqual(self.get(self.leader, "character_audit").status_code, 200)


class TestDirectorList(ViewTestCase):
    """Behind the Corporation Audit and Structures tiles: every Director and whether it has the token."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"] += ["corp_token_missing", "structures_no_owner"]
        snapshot.data["members_fetched"] = True
        snapshot.data["corporations"][0]["directors"] = [
            {
                "id": 1101,
                "name": "Char 1101",
                "in_auth": True,
                "user_id": 11,
                "main_name": "Char 1101",
                "tokens": {"corptools_corporations": True, "structures": False},
            }
        ]
        snapshot.data["corporations"][1]["directors"] = [
            {
                "id": 9001,
                "name": "Stranger",
                "in_auth": False,
                "user_id": None,
                "main_name": None,
                "tokens": {"corptools_corporations": False, "structures": False},
            }
        ]
        snapshot.save()

    def test_should_list_the_directors_without_the_token_first(self):
        response = self.get(self.leader, "directors", "corptools_corporations")

        content = response.content.decode()
        self.assertContains(response, "1 of 2 Directors with a token")
        self.assertContains(response, '<small class="text-muted">Corporation Audit</small>')
        self.assertLess(content.index("Stranger"), content.index("Char 1101"))
        self.assertContains(response, 'eos-auth-monitor-no-token">no token</span>', count=1)
        self.assertContains(response, 'eos-auth-monitor-not-in-auth">not in Auth</span>', count=1)
        self.assertContains(response, f'<a href="{reverse("eos_auth_monitor:account", args=[11])}">Char 1101</a>')

    def test_should_ask_each_list_for_its_own_token(self):
        response = self.get(self.leader, "directors", "structures")

        self.assertContains(response, "0 of 2 Directors with a token")
        self.assertContains(response, 'eos-auth-monitor-no-token">no token</span>', count=2)

    def test_should_not_exist_for_a_group_without_a_director_list(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["checks"] = ["char_audit_missing", "corp_token_missing"]
        snapshot.save()

        for group in ("structures", "corptools_characters", "nothing"):
            with self.subTest(group):
                self.assertEqual(self.get(self.leader, "directors", group).status_code, 404)

    def test_should_say_that_only_corptools_directors_are_known_without_esi(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["members_fetched"] = False
        snapshot.save()

        response = self.get(self.leader, "directors", "corptools_corporations")

        self.assertContains(response, "Only the Directors corptools knows are listed")

    def test_should_say_where_the_roles_could_not_be_read(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["no_director_token"] = True
        snapshot.save()

        with_marker = self.get(self.leader, "directors", "corptools_corporations")
        snapshot.data["corporations"][1]["no_director_token"] = False
        snapshot.save()
        without = self.get(self.leader, "directors", "corptools_corporations")

        self.assertContains(with_marker, "No Director token could read the roles of 1 Corporation")
        self.assertNotContains(without, "No Director token could read the roles")

    def test_should_keep_everyone_but_leadership_out(self):
        self.assertEqual(self.get(self.ceo, "directors", "corptools_corporations").status_code, 403)
        self.assertEqual(self.get(self.leader, "directors", "corptools_corporations").status_code, 200)


class TestUnknownCharacterList(ViewTestCase):
    """Behind the Members registered tile: every member of the Alliance without a main in Auth."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0].update(
            member_count=3,
            unregistered=[
                {"id": 7001, "name": "Stranger A", "in_auth": False},
                {"id": 7002, "name": "Mainless B", "in_auth": True},
            ],
        )
        snapshot.save()

    def test_should_have_no_tile_of_their_own_and_leave_them_out_of_the_service_totals(self):
        response = self.get(self.leader, "index")

        self.assertNotContains(response, "Unknown characters")
        # Discord: one linked main of two, the unknown members left out of the total
        discord = next(gauge for gauge in response.context["cockpit"] if gauge.service)
        self.assertEqual((discord.part, discord.total), (1, 2))

    def test_should_list_each_unknown_character_with_its_corporation_and_status(self):
        response = self.get(self.leader, "unknown_characters")

        content = response.content.decode()
        self.assertContains(response, "2 characters without a main in Auth")
        self.assertContains(response, '<small class="text-muted">Unknown characters</small>')
        self.assertContains(response, 'class="eos-auth-monitor-unknown"', count=2)
        # each row says which way it is unknown
        stranger = content[content.index("Stranger A"):]
        mainless = content[content.index("Mainless B"):]
        self.assertIn('eos-auth-monitor-not-in-auth">not in Auth</span>', stranger[: stranger.index("</tr>")])
        self.assertIn('eos-auth-monitor-no-main">no main</span>', mainless[: mainless.index("</tr>")])
        self.assertContains(response, reverse("eos_auth_monitor:corporation", args=[2001]))
        self.assertLess(content.index("Mainless B"), content.index("Stranger A"))
        # 2002's member list was not read: its unknown characters cannot be named
        self.assertContains(response, "The member list of 1 Corporation could not be read")

    def test_should_not_exist_without_a_member_list(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["member_count"] = None
        snapshot.save()

        self.assertEqual(self.get(self.leader, "unknown_characters").status_code, 404)

    def test_should_keep_everyone_but_leadership_out(self):
        self.assertEqual(self.get(self.ceo, "unknown_characters").status_code, 403)
        self.assertEqual(self.get(self.leader, "unknown_characters").status_code, 200)


class TestVoluntaryServices(ViewTestCase):
    """Discord, QQ and Telegram are up to the member: the overview's Corporations show their share without rating it."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        snapshot.data = snapshot_data([corporation_row(2001, [account_row(11, 1101)])], services=["discord", "mumble"])
        snapshot.save()

    def test_should_show_a_voluntary_share_uncoloured_on_the_tile(self):
        content = self.get(self.leader, "index").content.decode()

        def tile_class(icon, label):
            match = re.search(
                rf'<i class="{icon} fa-fw"></i> {label}</span>\s*<span class="text-nowrap fw-semibold ([^"]+)">', content
            )
            return match.group(1)

        self.assertEqual(tile_class("fab fa-discord", "Discord"), "text-body-secondary")
        self.assertEqual(tile_class("fas fa-headset", "Mumble"), "text-danger")

    def test_should_shorten_the_heads_of_the_table(self):
        content = self.get(self.leader, "index").content.decode()
        head = content[content.index("eos-auth-monitor-overview-table"):content.index("</thead>")]

        self.assertIn('<th title="Corporation" style="min-width: 14rem">Corp</th>', head)
        self.assertIn("</i> Chars</th>", head)
        # the columns of the tiles go through the same filter; this snapshot has no character check
        self.assertIn('<th title="Discord"><i class="fab fa-discord fa-fw"></i> Discord</th>', head)
        self.assertEqual(abbreviate("Corporation Audit"), "Corp Audit")

    def test_should_show_a_voluntary_share_uncoloured_in_the_table(self):
        content = self.get(self.leader, "index").content.decode()

        table = content[content.index("eos-auth-monitor-overview-table"):]
        table = table[:table.index("</table>")]
        # the columns in service order: Discord, then Mumble; then Active in Mumble, which nobody has a share of here
        self.assertEqual(
            re.findall(r'class="fw-semibold text-nowrap ([^"]+)"', table),
            ["text-body-secondary", "text-danger", "text-body-secondary"],
        )

    def test_should_keep_the_cockpit_coloured(self):
        content = self.get(self.leader, "index").content.decode()

        match = re.search(r'<i class="fab fa-discord fa-lg mb-2"></i>\s*<div class="fs-3 fw-bold ([^"]+)">', content)
        self.assertEqual(match.group(1), "text-danger")


def main_cards(content: str) -> dict[str, str]:
    """The Corporation page's main cards by main name, each card's HTML up to the next (the last to the end)."""
    # the other mains' cards read `card h-100">`, without a class after it
    parts = content[content.index("Mains of this Corporation"):].split('<div class="card h-100 ')[1:]
    return {re.search(r"Char \d+", part).group(): part for part in parts}


CAPITAL = spy_network.SpyMarker("capital_contracts", "Capital in contract", "A capital ship in a contract.")
SPY_MARKERS = {
    # the alt of 2001's account is in 2002: it counts there
    1102: [spy_network.SpyMarker("wallet", "ISK with hostiles", "Wallet entries with hostiles.")],
    2201: [
        spy_network.SpyMarker("membership", "Hostile membership", "In a hostile Corporation."),
        spy_network.SpyMarker("wallet", "ISK with hostiles", "Wallet entries with hostiles."),
    ],
}


@skipUnless(apps.is_installed("eos_spy_network"), "eos-spy-network is not installed")
class TestSpyNetwork(ViewTestCase):
    """eos-spy-network's markers for viewers with its view_suspects; the reader is a stand-in."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["characters"].append(character_row(1102, corporation_id=2002))
        snapshot.save()
        markers = patch.object(spy_network, "character_markers", return_value=SPY_MARKERS)
        kinds = patch.object(
            spy_network, "kinds", return_value=("membership", "corp_changes", "wallet", "capital_contracts")
        )
        self.markers = markers.start()
        kinds.start()
        self.addCleanup(markers.stop)
        self.addCleanup(kinds.stop)
        spy = "eos_spy_network.view_suspects"
        self.spy_leader = make_user("spyleader", VIEW_ALL, spy, corporation_id=2001)
        self.spy_ceo = make_user("spyceo", BASIC_ACCESS, spy, corporation_id=2002)

    def test_should_add_the_column_to_the_overview_table(self):
        content = self.get(self.spy_leader, "index").content.decode()
        table = content[content.index("eos-auth-monitor-overview-table"):]

        self.assertIn("</i> Spies</th>", table)
        counts = re.findall(
            r'<td data-order="(\d+)" class="[^"]*eos-auth-monitor-spy-count (text-[\w-]+)">\s*<a href="([^"]+)" class="text-reset">(\d+)</a>',
            table,
        )
        # the sort key is the count itself; markers in cyan, a clean Corporation green
        self.assertEqual(
            sorted(counts),
            sorted(
                [
                    ("0", "text-success", reverse("eos_spy_network:corporation", args=[2001]), "0"),
                    ("2", "text-info-emphasis", reverse("eos_spy_network:corporation", args=[2002]), "2"),
                ]
            ),
        )

    def test_should_add_the_row_to_the_overview_tiles(self):
        content = self.get(self.spy_leader, "index").content.decode()
        tiles = content[content.index('view-pane="tiles"'):content.index('view-pane="table"')]

        counts = re.findall(
            r'eos-auth-monitor-spy-row"[^>]*>\s*<span>.*?</span>\s*<span class="fw-semibold (text-[\w-]+)">(\d+)</span>',
            tiles,
        )
        # the table's numbers and colours, one row per tile
        self.assertEqual(sorted(counts), [("text-info-emphasis", "2"), ("text-success", "0")])
        self.assertNotContains(self.get(self.leader, "index"), "eos-auth-monitor-spy-row")

    def test_should_leave_the_markers_out_when_eos_spy_network_fails(self):
        self.markers.side_effect = RuntimeError("eos-spy-network broke")
        for page, args in (("index", ()), ("corporation", (2002,)), ("account", (22,))):
            with self.subTest(page), self.assertLogs("extensions.eos_auth_monitor.views", "ERROR"):
                response = self.get(self.spy_leader, page, *args)

                self.assertContains(response, "eos-spy-network could not be read")
                self.assertNotContains(response, "eos-auth-monitor-spy-")
                self.assertNotContains(response, "ISK with hostiles")

    def test_should_hide_everything_without_view_suspects(self):
        for page, args in (("index", ()), ("corporation", (2002,)), ("account", (22,))):
            with self.subTest(page):
                response = self.get(self.leader, page, *args)
                self.assertNotContains(response, "Spy network")
                self.assertNotContains(response, "ISK with hostiles")

    def test_should_show_the_cockpit_tile_with_the_alliance_count(self):
        content = self.get(self.spy_leader, "index").content.decode()
        tile = content[content.index("eos-auth-monitor-spy-tile"):content.index("eos-auth-monitor-view-pane")]

        # the column's sum: 2002's two, 2001's none
        self.assertRegex(tile, r'<div class="fs-3 fw-bold text-info-emphasis">2</div>')
        self.assertIn(f'href="{reverse("eos_spy_network:corporations")}"', tile)

    def test_should_show_the_tile_linking_to_the_spy_corporation(self):
        content = self.get(self.spy_leader, "corporation", 2002).content.decode()
        tile = content[content.index("eos-auth-monitor-spy-tile"):content.index("eos-auth-monitor-todos")]

        self.assertRegex(tile, r'<div class="fs-3 fw-bold text-info-emphasis">2</div>')
        self.assertIn(f'href="{reverse("eos_spy_network:corporation", args=[2002])}"', tile)

    def test_should_show_a_clean_corporation_with_a_green_zero(self):
        content = self.get(self.spy_leader, "corporation", 2001).content.decode()

        self.assertRegex(content, r'eos-auth-monitor-spy-tile[\s\S]*?<div class="fs-3 fw-bold text-success">0</div>')
        self.assertNotIn("eos-auth-monitor-spy-todo", content)

    def test_should_list_a_todo_per_marker_with_the_characters(self):
        content = self.get(self.spy_ceo, "corporation", 2002).content.decode()
        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]

        self.assertEqual(todos.count("eos-auth-monitor-spy-todo"), 2)
        self.assertEqual(todos.count("eos-auth-monitor-spy-tag"), 2)
        self.assertLess(todos.index("Hostile membership"), todos.index("ISK with hostiles"))
        self.assertIn('data-eos-auth-monitor-copy="Char 2201"', todos)
        self.assertIn('data-eos-auth-monitor-copy="Char 1102, Char 2201"', todos)
        url = reverse("eos_auth_monitor:corporation_export", args=[2002])
        self.assertIn(f'href="{url}?group=spy_wallet"', todos)

    def test_should_show_the_capital_contracts_marker_like_any_other(self):
        SPY_MARKERS[1101] = [
            spy_network.SpyMarker("capital_contracts", "Capital in contract", "A capital ship in a contract.")
        ]
        self.addCleanup(SPY_MARKERS.pop, 1101)

        content = self.get(self.spy_leader, "corporation", 2001).content.decode()
        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]

        self.assertIn("Capital in contract", main_cards(content)["Char 1101"])
        self.assertEqual(todos.count("eos-auth-monitor-spy-todo"), 1)
        self.assertIn('data-eos-auth-monitor-copy="Char 1101"', todos)
        export = reverse("eos_auth_monitor:corporation_export", args=[2001])
        response = self.client.get(f"{export}?group=spy_capital_contracts")
        self.assertContains(response, "Char 1101")

    def test_should_show_the_todo_card_for_markers_alone(self):
        # 2001 has no problem and no unregistered member: only the marker opens the card
        SPY_MARKERS[1101] = SPY_MARKERS[1102]
        self.addCleanup(SPY_MARKERS.pop, 1101)

        content = self.get(self.spy_leader, "corporation", 2001).content.decode()

        self.assertIn("eos-auth-monitor-todos", content)
        self.assertIn('data-eos-auth-monitor-copy="Char 1101"', content)

    def test_should_tag_the_main_cards_with_each_marker_once(self):
        # a second alt of 2001's account in 2002 with the same marker as 1102
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"][0]["characters"].append(character_row(1103, corporation_id=2002))
        snapshot.save()
        SPY_MARKERS[1103] = SPY_MARKERS[1102]
        self.addCleanup(SPY_MARKERS.pop, 1103)

        content = self.get(self.spy_leader, "corporation", 2002).content.decode()
        cards = main_cards(content)

        # 2201 carries both markers, in eos-spy-network's order; 1102 brings its visiting main a card of its own
        self.assertEqual(
            re.findall(r'eos-auth-monitor-spy-tag" title="[^"]*"><i class="fas fa-user-secret"></i> ([^<]+)<', cards["Char 2201"]),
            ["Hostile membership", "ISK with hostiles"],
        )
        self.assertTrue(cards["Char 2201"].startswith('border-danger"'))
        self.assertEqual(cards["Char 1101"].count("eos-auth-monitor-spy-tag"), 1)
        self.assertIn("ISK with hostiles", cards["Char 1101"])
        # the marker alone makes the card red
        self.assertTrue(cards["Char 1101"].startswith('border-danger"'))

    def test_should_give_a_main_with_markers_alone_a_card(self):
        SPY_MARKERS[1101] = SPY_MARKERS[1102]
        self.addCleanup(SPY_MARKERS.pop, 1101)

        content = self.get(self.spy_leader, "corporation", 2001).content.decode()

        self.assertTrue(main_cards(content)["Char 1101"].startswith('border-danger"'))
        self.assertNotIn("eos-auth-monitor-problem-free", content)

    def test_should_keep_a_marked_main_in_the_list_for_other_viewers(self):
        SPY_MARKERS[1101] = SPY_MARKERS[1102]
        self.addCleanup(SPY_MARKERS.pop, 1101)

        content = self.get(self.leader, "corporation", 2001).content.decode()

        self.assertEqual(main_cards(content), {})
        self.assertIn("eos-auth-monitor-problem-free", content)

    def test_should_export_a_marker_group_only_for_spy_viewers(self):
        self.client.force_login(self.spy_leader)
        url = reverse("eos_auth_monitor:corporation_export", args=[2002])
        response = self.client.get(url, {"group": "spy_wallet"})
        self.assertEqual(response.content.decode("utf-8-sig").split(), ["Name", "Char", "1102", "Char", "2201"])

        self.client.force_login(self.leader)
        self.assertEqual(self.client.get(url, {"group": "spy_wallet"}).status_code, 404)
        self.assertNotIn("ISK with hostiles", self.client.get(url).content.decode("utf-8-sig"))

    def test_should_show_the_markers_beside_the_characters_on_the_account_page(self):
        content = self.get(self.spy_leader, "account", 11).content.decode()
        table = content[content.index("<tbody>"):content.index("</tbody>")]

        # 1102 has no problem of its own: the markers bring it into the table
        self.assertIn("Char 1102", table)
        self.assertIn('eos-auth-monitor-spy-tag" title="Wallet entries with hostiles."><i class="fas fa-user-secret"></i> ISK with hostiles', table)
        self.assertIn(f'href="{reverse("eos_spy_network:corporation", args=[2001])}"', table)

    def account_row_of(self, name):
        content = self.get(self.spy_leader, "account", 11).content.decode()
        table = content[content.index("<tbody>"):content.index("</tbody>")]
        return next(row for row in table.split("<tr>") if name in row)

    def test_should_mark_capital_in_contract_with_the_problem_triangle(self):
        # 1102 has no problem of its own; any other marker leaves it without the triangle
        self.assertNotIn("eos-auth-monitor-problem", self.account_row_of("Char 1102"))

        self.addCleanup(SPY_MARKERS.__setitem__, 1102, SPY_MARKERS[1102])
        SPY_MARKERS[1102] = [CAPITAL]

        self.assertIn('text-danger flex-shrink-0 eos-auth-monitor-problem"', self.account_row_of("Char 1102"))

    def test_should_tag_the_character_audit_lists_for_its_viewers_only(self):
        for page, args in (("corporation_character_audit", (2002,)), ("character_audit", ())):
            with self.subTest(page):
                content = self.get(self.spy_leader, page, *args).content.decode()
                self.assertIn('eos-auth-monitor-spy-tag" title="Wallet entries with hostiles.">', content)
                self.assertNotContains(self.get(self.leader, page, *args), "eos-auth-monitor-spy-")

    def test_should_never_show_the_markers_on_my_account(self):
        owner = make_user("owner", VIEW_OWN, "eos_spy_network.view_suspects")
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][0]["accounts"].append(account_row(owner.pk, owner.profile.main_character.character_id))
        snapshot.save()
        SPY_MARKERS[owner.profile.main_character.character_id] = SPY_MARKERS[2201]
        self.addCleanup(SPY_MARKERS.pop, owner.profile.main_character.character_id)

        response = self.get(owner, "own_account")

        self.assertContains(response, "None of your characters has a problem.")
        self.assertNotContains(response, "ISK with hostiles")

    def test_should_show_the_spy_ceo_the_own_corporation(self):
        ceo = make_user("spyownceo", BASIC_ACCESS, "eos_spy_network.view_own_corporation", corporation_id=2002)
        content = self.get(ceo, "corporation", 2002).content.decode()

        self.markers.assert_called_with(2002)
        tile = content[content.index("eos-auth-monitor-spy-tile"):content.index("eos-auth-monitor-todos")]
        self.assertRegex(tile, r'<div class="fs-3 fw-bold text-info-emphasis">2</div>')
        self.assertIn(f'href="{reverse("eos_spy_network:corporation", args=[2002])}"', tile)
        self.assertIn("eos-auth-monitor-spy-todo", content)

    def test_should_show_the_spy_ceo_nothing_beyond_the_own_corporation(self):
        ceo = make_user("spyownleader", VIEW_ALL, "eos_spy_network.view_own_corporation", corporation_id=2002)

        for page, args in (("index", ()), ("corporation", (2001,))):
            with self.subTest(page):
                self.assertNotContains(self.get(ceo, page, *args), "eos-auth-monitor-spy-")

    def test_should_show_the_spy_ceo_nothing_on_another_corporation_page(self):
        # what eos-spy-network shows 2001's CEO includes 1102, an alt of 2001's account that counts in 2002
        ceo = make_user("spyownelsewhere", VIEW_ALL, "eos_spy_network.view_own_corporation", corporation_id=2001)

        self.assertNotContains(self.get(ceo, "corporation", 2002), "eos-auth-monitor-spy-")
        # the account page of 2001's main keeps the alt's marker, as eos-spy-network's own page does
        self.assertContains(self.get(ceo, "account", 11), "ISK with hostiles")

    def outside_main(self):
        """A main outside the Alliance (not rated here) with an alt in 2002 that eos-spy-network marked."""
        snapshot = Snapshot.objects.get()
        row = next(row for row in snapshot.data["corporations"] if row["id"] == 2002)
        row["other_mains"] = [
            {
                "user_id": 99,
                "main_id": 9900,
                "main_name": "Outside main",
                "main_corporation_name": "Corp 5005",
                "characters": [{"id": 9002, "name": "Outside alt"}],
            }
        ]
        snapshot.save()
        SPY_MARKERS[9002] = SPY_MARKERS[1102]
        self.addCleanup(SPY_MARKERS.pop, 9002)

    def test_should_mark_the_alt_of_a_main_outside_the_alliance(self):
        self.outside_main()
        content = self.get(self.spy_leader, "corporation", 2002).content.decode()

        card = content[content.index("eos-auth-monitor-other-mains"):]
        card = card[card.rindex('<div class="card h-100', 0, card.index("Outside main")):].split('<div class="col">')[0]
        self.assertTrue(card.startswith('<div class="card h-100 border-danger">'))
        self.assertIn("eos-auth-monitor-spy-tag", card)
        self.assertIn("ISK with hostiles", card)
        # the to-do names the alt without a link: there is no account page for it
        todos = content[content.index("eos-auth-monitor-todos"):content.index("Mains of this Corporation")]
        self.assertIn("Outside alt", todos)
        self.assertNotIn(reverse("eos_auth_monitor:account", args=[99]), content)
        # 1102, 2201 and the alt
        tile = content[content.index("eos-auth-monitor-spy-tile"):content.index("eos-auth-monitor-todos")]
        self.assertRegex(tile, r'<div class="fs-3 fw-bold text-info-emphasis">3</div>')

        url = reverse("eos_auth_monitor:corporation_export", args=[2002])
        self.assertIn("Outside alt", self.client.get(url, {"group": "spy_wallet"}).content.decode("utf-8-sig"))

    def test_should_show_the_alt_of_a_main_outside_the_alliance_only_to_its_viewers(self):
        self.outside_main()
        ceo_elsewhere = make_user("spyownoutside", VIEW_ALL, "eos_spy_network.view_own_corporation", corporation_id=2001)

        for user in (self.leader, ceo_elsewhere):
            with self.subTest(user.username):
                response = self.get(user, "corporation", 2002)
                self.assertContains(response, "Outside main")
                self.assertNotContains(response, "eos-auth-monitor-spy-")


class TestTileLists(ViewTestCase):
    """The pages behind the Corporation page's tiles Registered in Auth and Character Audit."""

    def setUp(self):
        super().setUp()
        snapshot = Snapshot.objects.get()
        corporation = snapshot.data["corporations"][0]
        corporation["member_count"] = 3
        corporation["unregistered"] = [{"id": 5, "name": "Stranger", "in_auth": False}]
        corporation["accounts"][0]["characters"].append(character_row(1102, [AUDIT_MISSING]))
        snapshot.save()

    def rows(self, response):
        return re.findall(r'<tr class="eos-auth-monitor-(\w+)[^"]*">.*?<span class="text-break">([^<]*)<', response.content.decode(), re.DOTALL)

    def test_should_link_both_tiles_on_the_corporation_page(self):
        response = self.get(self.ceo, "corporation", 2001)

        for name in ("corporation_registered", "corporation_character_audit"):
            self.assertContains(response, f'<a href="{reverse(f"eos_auth_monitor:{name}", args=[2001])}" class="stretched-link"')

    def test_should_list_the_members_without_a_main_first(self):
        response = self.get(self.ceo, "corporation_registered", 2001)

        self.assertEqual(self.rows(response), [("member", "Stranger"), ("member", "Char 1101"), ("member", "Char 1102")])
        self.assertContains(response, "not in Auth")
        self.assertContains(response, "eos-auth-monitor-registered", count=2)

    def test_should_list_the_failing_characters_then_the_unknown_then_the_rest(self):
        response = self.get(self.ceo, "corporation_character_audit", 2001)

        content = response.content.decode()
        order = [content.index(marker) for marker in ("eos-auth-monitor-audit-failed", "eos-auth-monitor-unknown", "eos-auth-monitor-complete")]
        self.assertEqual(order, sorted(order))
        self.assertContains(response, "1 of 3")

    def test_should_keep_another_corporations_lists_from_its_ceo(self):
        for name in ("corporation_registered", "corporation_character_audit"):
            self.assertEqual(self.get(self.ceo, name, 2002).status_code, 403)

    def test_should_have_no_member_list_where_none_was_read(self):
        self.assertEqual(self.get(self.leader, "corporation_registered", 2002).status_code, 404)

    def unread(self):
        snapshot = Snapshot.objects.get()
        snapshot.data["corporations"][1]["member_list_unread"] = True
        snapshot.save()

    def test_should_show_the_registered_tile_with_its_note_where_the_list_was_unreadable(self):
        self.unread()

        response = self.get(self.leader, "corporation", 2002)

        link = reverse("eos_auth_monitor:corporation_registered", args=[2002])
        self.assertContains(response, f'<a href="{link}" class="stretched-link"')
        self.assertContains(response, 'class="text-danger eos-auth-monitor-note"')
        # the count instead of a share: 2002's one known character, registered
        self.assertRegex(response.content.decode(), r'fs-3 fw-bold[^"]*">\s*1\s*</div>\s*<div class="small">Registered in Auth')

    def test_should_list_the_known_characters_with_the_note_where_the_list_was_unreadable(self):
        self.unread()

        response = self.get(self.leader, "corporation_registered", 2002)

        self.assertEqual(self.rows(response), [("member", "Char 2201")])
        self.assertContains(response, 'class="alert alert-warning small eos-auth-monitor-note"')

    def test_should_name_each_characters_corporation_in_the_character_audit_list(self):
        snapshot = Snapshot.objects.get()
        # an alt outside the Alliance counts with its main, here
        snapshot.data["corporations"][0]["accounts"][0]["characters"].append(character_row(1103, corporation_id=4001))
        snapshot.save()

        content = self.get(self.ceo, "corporation_character_audit", 2001).content.decode()

        # the partial's lines leave whitespace around the name
        pattern = re.compile(r'<tr class="eos-auth-monitor-(\w+)[^"]*">.*?class="text-break">([^<]*)<.*?<td class="text-break">\s*([^<]*?)\s*</td>', re.DOTALL)
        self.assertEqual(
            pattern.findall(content),
            [
                ("audited", "Char 1102", "Corp 2001 [C2001]"),
                ("unknown", "Stranger", "Corp 2001 [C2001]"),
                ("audited", "Char 1101", "Corp 2001 [C2001]"),
                ("audited", "Char 1103", "Corp 4001 [C4001]"),
            ],
        )

    def button(self, name, corporation_id):
        return f'<a href="{reverse(f"eos_auth_monitor:{name}", args=[corporation_id])}" class="btn btn-sm btn-outline-secondary'

    def test_should_link_both_lists_in_the_header_of_the_other_pages_of_a_corporation(self):
        for page, args in (("corporation_service", (2001, "discord")), ("corporation_registered", (2001,)), ("account", (11,))):
            response = self.get(self.leader, page, *args)
            for name in ("corporation_registered", "corporation_character_audit"):
                with self.subTest(page=page, name=name):
                    self.assertContains(response, self.button(name, 2001))

    def test_should_keep_the_lists_once_on_the_corporation_page(self):
        response = self.get(self.leader, "corporation", 2001)

        # the tiles link them; the header there has no buttons
        for name in ("corporation_registered", "corporation_character_audit"):
            self.assertContains(response, f'href="{reverse(f"eos_auth_monitor:{name}", args=[2001])}"', count=1)

    def test_should_show_the_count_on_the_registered_button_where_the_list_was_unreadable(self):
        self.unread()

        content = self.get(self.leader, "account", 22).content.decode()

        self.assertRegex(content, re.compile(re.escape(self.button("corporation_registered", 2002)) + r'[^"]*">.*?<span class="text-nowrap">1</span>', re.DOTALL))
        self.assertNotIn("/None", content)


class TestHelpMode(ViewTestCase):
    """The navbar's Help mode switch, on by default and remembered per user, and the question marks it hides (help.js)."""

    def save(self, user, on):
        self.client.force_login(user)
        return self.client.post(reverse("eos_auth_monitor:help_mode"), {"on": on})

    def test_should_render_the_switch_on_for_help_js(self):
        content = self.get(self.leader, "index").content.decode()

        self.assertRegex(content, r'<li class="nav-item d-none eos-auth-monitor-help-mode">')
        self.assertRegex(content, r'id="eos-auth-monitor-help-mode" checked data-eos-auth-monitor-help-toggle')
        self.assertIn(f'data-eos-auth-monitor-help-url="{reverse("eos_auth_monitor:help_mode")}"', content)
        self.assertIn("Help mode", content)
        # the manifest storage adds a hash to the name
        self.assertIn("eos_auth_monitor/js/help.", content)

    def test_should_remember_the_switch_for_the_user(self):
        self.assertEqual(self.save(self.leader, "0").status_code, 204)
        off = self.get(self.leader, "index").content.decode()
        self.save(self.leader, "1")
        on = self.get(self.leader, "index").content.decode()

        self.assertRegex(off, r'id="eos-auth-monitor-help-mode" data-eos-auth-monitor-help-toggle')
        self.assertRegex(on, r'id="eos-auth-monitor-help-mode" checked data-eos-auth-monitor-help-toggle')

    def test_should_keep_the_switch_of_other_users(self):
        self.save(self.leader, "0")

        self.assertEqual(list(HelpMode.objects.values_list("user", "on")), [(self.leader.pk, False)])
        self.assertTrue(self.get(self.admin, "settings").context["help_mode"])

    def test_should_save_only_by_post_with_an_app_permission(self):
        self.client.force_login(self.leader)
        self.assertEqual(self.client.get(reverse("eos_auth_monitor:help_mode")).status_code, 405)
        self.assertEqual(self.save(make_user("nobody"), "0").status_code, 403)
        self.assertFalse(HelpMode.objects.exists())

    def test_should_explain_the_overview(self):
        response = self.get(self.leader, "index")
        content = response.content.decode()

        self.assertIn("The Alliance at a glance", content)
        self.assertIn("Hides the Corporations without problems.", content)
        self.assertIn("Filters the Corporations by name or ticker.", content)
        self.assertNotRegex(content, r'class="[^"]*d-none[^"]*eos-auth-monitor-help"')
        for row in response.context["cockpit"]:
            with self.subTest(str(row.label)):
                self.assertTrue(row.help)
                self.assertIn(escape(str(row.help)), content)

    def test_should_put_the_question_mark_in_a_tiles_corner(self):
        content = self.get(self.leader, "index").content.decode()

        # within the Character Audit tile, before the next card starts
        self.assertRegex(
            content,
            re.compile(
                r"fas fa-user-check fa-lg mb-2(?:(?!card h-100).)*position-absolute top-0 end-0 m-2 eos-auth-monitor-help",
                re.DOTALL,
            ),
        )

    def test_should_explain_the_corporation_page(self):
        response = self.get(self.leader, "corporation", 2002)
        content = response.content.decode()
        corporation = response.context["corporation"]

        self.assertIn("Everything to chase, grouped by problem.", content)
        self.assertIn("A card per main with something open.", content)
        for row in corporation.check_rows + corporation.service_counts:
            with self.subTest(str(row.label)):
                self.assertTrue(row.help)
                self.assertIn(escape(str(row.help)), content)

    def test_should_speak_to_the_member_on_my_account(self):
        member = make_user("member", VIEW_OWN, corporation_id=2002)
        snapshot = Snapshot.objects.get()
        main_id = member.profile.main_character.character_id
        snapshot.data["corporations"][1]["accounts"].append(
            account_row(member.pk, main_id, [character_row(main_id, [AUDIT_MISSING], corporation_id=2002)], {})
        )
        snapshot.save()

        own = self.get(member, "own_account").content.decode()
        other = self.get(self.leader, "account", 22).content.decode()

        self.assertIn("Your characters in the Alliance with their problems and how to fix them.", own)
        self.assertNotIn("characters in the Alliance with their problems and what to do", own)
        header = other[other.index("card-title"):][:800]
        self.assertIn("characters in the Alliance with their problems and what to do about them.", other, header)
