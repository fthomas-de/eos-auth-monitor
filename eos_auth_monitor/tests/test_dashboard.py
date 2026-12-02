from unittest.mock import patch

from django.test import RequestFactory
from django.urls import reverse

from allianceauth.hooks import get_hooks
from allianceauth.tests.auth_utils import AuthUtils

from eos_auth_monitor import auth_hooks
from eos_auth_monitor.models import Snapshot
from eos_auth_monitor.permissions import BASIC_ACCESS, VIEW_ALL, VIEW_OWN
from eos_auth_monitor.sources import gm_transactions, spy_network
from eos_auth_monitor.views import dashboard_corporation, dashboard_own

from .base import (
    MonitorTestCase,
    account_row,
    character_row,
    configure,
    corporation_row,
    make_user,
    snapshot_data,
    store_snapshot,
)

AUDIT_MISSING = {"check": "char_audit_missing", "detail": []}
SCOPES_MISSING = {"check": "char_scopes_missing", "detail": ["esi-skills.read_skills.v1"]}


def render(widget, user):
    request = RequestFactory().get("/")
    request.user = user
    return widget(request)


class DashboardTestCase(MonitorTestCase):
    """Corporation 2001 with a member whose main and alt fail checks; 2002 without problems."""

    def setUp(self):
        super().setUp()
        configure()
        self.member = make_user("member", VIEW_OWN, corporation_id=2001)
        self.ceo = make_user("ceo", BASIC_ACCESS, corporation_id=2001)
        main_id = self.member.profile.main_character.character_id
        # real users, not fixed IDs: with --keepdb and other modules first, a user a test creates could get one
        others = [make_user("other-a").pk, make_user("other-b", corporation_id=2002).pk]
        store_snapshot(
            snapshot_data(
                [
                    corporation_row(
                        2001,
                        [
                            account_row(
                                self.member.pk,
                                main_id,
                                [
                                    character_row(main_id, [AUDIT_MISSING, SCOPES_MISSING]),
                                    character_row(9901, [AUDIT_MISSING]),
                                    character_row(9902),
                                ],
                                {"discord": True},
                            ),
                            account_row(others[0], 3301, [character_row(3301, [AUDIT_MISSING])], {}),
                        ],
                    ),
                    corporation_row(2002, [account_row(others[1], 4401, corporation_id=2002)]),
                ],
                checks=["char_audit_missing", "char_scopes_missing"],
                services=["discord"],
            )
        )
        self.snapshot = Snapshot.objects.get()
        self.snapshot.data["corporations"][0]["member_count"] = 4
        self.snapshot.data["corporations"][0]["unregistered"] = [{"id": 7001, "name": "Stranger A"}]
        self.snapshot.save()


class TestHooks(MonitorTestCase):
    def test_should_put_both_widgets_where_eos_invoices_has_its_own(self):
        ours = [hook() for hook in get_hooks("dashboard_hook") if hook.__module__ == auth_hooks.__name__]

        self.assertEqual([item.view_function for item in ours], [dashboard_own, dashboard_corporation])
        self.assertEqual({item.order for item in ours}, {4})


class TestOwnWidget(DashboardTestCase):
    def test_should_show_the_own_problems_in_short(self):
        html = render(dashboard_own, self.member)

        self.assertIn('id="eos-auth-monitor-dashboard-own"', html)
        self.assertIn(f"Char {self.member.profile.main_character.character_id}", html)
        # each failed check once, with the number of characters failing it
        self.assertRegex(html, r"Audit missing</span>\s*<span[^>]*>\s*2 characters")
        self.assertRegex(html, r"Scopes missing</span>\s*<span[^>]*>\s*1 character\s*<")
        self.assertIn("border-danger", html)
        self.assertNotIn("border-success", html)
        # none of the other accounts of the Corporation
        self.assertNotIn("Char 3301", html)

    def test_should_show_which_services_are_linked(self):
        self.assertIn("Discord: linked", render(dashboard_own, self.member))

    def test_should_link_to_my_account(self):
        self.assertIn(f'href="{reverse("eos_auth_monitor:own_account")}"', render(dashboard_own, self.member))

    def test_should_be_named_after_my_account(self):
        self.assertRegex(render(dashboard_own, self.member), r"<h4[^>]*>\s*My account\s*</h4>")

    def test_should_say_when_there_is_no_problem(self):
        fine = make_user("fine", VIEW_OWN, corporation_id=2002)
        self.snapshot.data["corporations"][1]["accounts"].append(
            account_row(fine.pk, fine.profile.main_character.character_id, corporation_id=2002)
        )
        self.snapshot.save()

        html = render(dashboard_own, fine)

        self.assertIn("No character of this account has a problem.", html)
        self.assertNotIn("border-danger", html)
        self.assertIn('class="card h-100 border-success"', html)

    def test_should_need_view_own(self):
        # in the snapshot, so only the missing permission can hide the widget
        main_id = self.ceo.profile.main_character.character_id
        self.snapshot.data["corporations"][0]["accounts"].append(
            account_row(self.ceo.pk, main_id, [character_row(8801, [AUDIT_MISSING])])
        )
        self.snapshot.save()

        self.assertEqual(render(dashboard_own, self.ceo), "")

    def test_should_hide_an_account_outside_the_overview(self):
        outsider = make_user("outsider", VIEW_OWN, corporation_id=2999)

        self.assertEqual(render(dashboard_own, outsider), "")

    def test_should_hide_without_a_snapshot(self):
        Snapshot.objects.all().delete()

        self.assertEqual(render(dashboard_own, self.member), "")


class TestCorporationWidget(DashboardTestCase):
    def test_should_show_the_to_do_groups_of_the_own_corporation(self):
        html = render(dashboard_corporation, self.ceo)

        self.assertIn('id="eos-auth-monitor-dashboard-corporation"', html)
        self.assertIn("Corp 2001", html)
        # mains per failed check, as on the Corporation page
        self.assertRegex(html, r"Audit missing</span>\s*<span[^>]*>Mains: 2<")
        self.assertRegex(html, r"Scopes missing</span>\s*<span[^>]*>Mains: 1<")
        self.assertRegex(html, r"Not registered in Auth</span>\s*<span[^>]*>Characters: 1<")
        # counts only, no names
        self.assertNotIn("Char 3301", html)
        self.assertNotIn("Stranger A", html)
        self.assertIn('class="card h-100 border-danger"', html)
        self.assertNotIn("border-success", html)

    def test_should_be_named_after_my_corporation(self):
        self.assertRegex(render(dashboard_corporation, self.ceo), r"<h4[^>]*>\s*My Corporation\s*</h4>")

    def test_should_show_the_problems_of_the_corporation_itself(self):
        self.snapshot.data["corporations"][0]["problems"] = [{"check": "corp_audit_missing", "detail": []}]
        self.snapshot.save()

        # red, as in the Corporation page's header: they count as problems
        self.assertIn(
            '<span class="badge text-bg-danger text-wrap" title="The Corporation has no corptools Corporation Audit.">'
            "Corporation audit missing</span>",
            render(dashboard_corporation, self.ceo),
        )

    def test_should_link_to_the_own_corporation(self):
        html = render(dashboard_corporation, self.ceo)

        self.assertIn(f'href="{reverse("eos_auth_monitor:corporation", args=[2001])}"', html)

    def test_should_say_when_there_is_nothing_to_do(self):
        ceo = make_user("ceo2", BASIC_ACCESS, corporation_id=2002)

        html = render(dashboard_corporation, ceo)

        self.assertIn("Nothing to do.", html)
        self.assertNotIn("border-danger", html)
        self.assertIn('class="card h-100 border-success"', html)

    def test_should_need_basic_access(self):
        self.assertEqual(render(dashboard_corporation, self.member), "")
        self.assertEqual(render(dashboard_corporation, make_user("leader", VIEW_ALL, corporation_id=2001)), "")

    def test_should_hide_a_corporation_outside_the_overview(self):
        outsider = make_user("outsider", BASIC_ACCESS, corporation_id=2999)

        self.assertEqual(render(dashboard_corporation, outsider), "")

    def test_should_hide_without_a_snapshot(self):
        Snapshot.objects.all().delete()

        self.assertEqual(render(dashboard_corporation, self.ceo), "")


class TestScopeWarnings(DashboardTestCase):
    """2002's member lacks one scope, below the threshold of 3: both widgets turn to the warning colour."""

    def setUp(self):
        super().setUp()
        self.warned = make_user("warned", VIEW_OWN, corporation_id=2002)
        main_id = self.warned.profile.main_character.character_id
        self.snapshot.data["critical_scope_count"] = 3
        self.snapshot.data["corporations"][1]["accounts"] = [
            account_row(self.warned.pk, main_id, [character_row(main_id, [SCOPES_MISSING], 2002)], corporation_id=2002)
        ]
        self.snapshot.save()

    def test_should_show_the_own_warning_in_the_warning_colour(self):
        html = render(dashboard_own, self.warned)

        self.assertIn('class="card h-100 border-warning"', html)
        self.assertRegex(html, r'text-bg-warning text-wrap"[^>]*>Scopes missing</span>\s*<span[^>]*>\s*1 character\s*<')

    def test_should_show_the_corporation_warning_in_the_warning_colour(self):
        html = render(dashboard_corporation, make_user("ceo2", BASIC_ACCESS, corporation_id=2002))

        self.assertIn('class="card h-100 border-warning"', html)
        self.assertRegex(html, r'text-bg-warning text-wrap"[^>]*>Scopes missing \(warning\)</span>\s*<span[^>]*>Mains: 1<')

    def test_should_keep_the_widgets_red_with_a_problem_beside_the_warning(self):
        self.assertIn('class="card h-100 border-danger"', render(dashboard_own, self.member))
        self.assertIn('class="card h-100 border-danger"', render(dashboard_corporation, self.ceo))


CAPITAL = spy_network.SpyMarker("capital_contracts", "Capital in contract", "A capital ship in a contract.")
WALLET = spy_network.SpyMarker("wallet", "ISK with hostiles", "Wallet entries with hostiles.")


class TestSpyAndGm(DashboardTestCase):
    """eos-spy-network's markers and eos-tax's GM transactions on both widgets; the readers are stand-ins."""

    def setUp(self):
        super().setUp()
        self.markers = {9901: [CAPITAL], 9902: [WALLET]}
        self.gm_ids = {9902}
        self.spy_viewer = self.patch(spy_network, "can_view", True)
        self.spy_markers = self.patch(spy_network, "character_markers", self.markers)
        self.patch(spy_network, "kinds", ("wallet", "capital_contracts"))
        self.patch(spy_network, "ceo_corporation_id", None)
        self.gm_viewer = self.patch(gm_transactions, "can_view", True)
        self.patch(gm_transactions, "character_ids", self.gm_ids)
        self.patch(gm_transactions, "ceo_corporation_id", None)

    def patch(self, module, name, value):
        patcher = patch.object(module, name, return_value=value)
        self.addCleanup(patcher.stop)
        return patcher.start()

    def test_should_count_the_own_markers_and_gm_transactions_by_character(self):
        html = render(dashboard_own, self.member)

        self.assertRegex(html, r"Capital in contract</span>\s*<span[^>]*>\s*1 character\s*<")
        self.assertRegex(html, r"ISK with hostiles</span>\s*<span[^>]*>\s*1 character\s*<")
        self.assertRegex(html, r"GM transactions</span>\s*<span[^>]*>\s*1 character\s*<")
        # in eos-spy-network's colour, not as a check
        self.assertIn('<span class="badge text-bg-info text-wrap eos-auth-monitor-spy-tag" title="A capital ship in a contract.">', html)

    def test_should_count_the_corporations_markers_and_gm_transactions_as_its_page(self):
        html = render(dashboard_corporation, self.ceo)

        self.assertRegex(html, r"Capital in contract</span>\s*<span[^>]*>Characters: 1<")
        self.assertRegex(html, r"ISK with hostiles</span>\s*<span[^>]*>Characters: 1<")
        self.assertRegex(html, r"GM transactions</span>\s*<span[^>]*>Characters: 1<")

    def test_should_show_nothing_of_them_without_their_permissions(self):
        self.spy_viewer.return_value = False
        self.gm_viewer.return_value = False

        for widget, user in ((dashboard_own, self.member), (dashboard_corporation, self.ceo)):
            with self.subTest(widget.__name__):
                html = render(widget, user)
                self.assertNotIn("eos-auth-monitor-spy-", html)
                self.assertNotIn("eos-auth-monitor-gm-", html)

    def test_should_leave_the_markers_out_silently_when_eos_spy_network_fails(self):
        self.spy_markers.side_effect = RuntimeError("eos-spy-network broke")

        # RequestFactory has no message storage: a notice would raise MessageFailure
        with self.assertLogs("extensions.eos_auth_monitor.views", "ERROR"):
            html = render(dashboard_own, self.member)

        self.assertNotIn("eos-auth-monitor-spy-", html)
        self.assertIn("eos-auth-monitor-gm-marker", html)

    def test_should_count_a_gm_transaction_of_an_alt_in_another_corporation(self):
        # the card is the whole account's: an alt counted in 2002 still shows on My account
        self.snapshot.data["corporations"][0]["accounts"][0]["characters"][2] = character_row(9902, corporation_id=2002)
        self.snapshot.save()

        html = render(dashboard_own, self.member)

        self.assertRegex(html, r"GM transactions</span>\s*<span[^>]*>\s*1 character\s*<")

    def test_should_turn_red_for_markers_alone(self):
        fine = make_user("fine", VIEW_OWN, corporation_id=2002)
        main_id = fine.profile.main_character.character_id
        self.snapshot.data["corporations"][1]["accounts"].append(account_row(fine.pk, main_id, corporation_id=2002))
        self.snapshot.save()
        self.markers.clear()
        self.markers[main_id] = [WALLET]

        own = render(dashboard_own, fine)
        corporation = render(dashboard_corporation, make_user("ceo2", BASIC_ACCESS, corporation_id=2002))

        for html in (own, corporation):
            self.assertIn('class="card h-100 border-danger"', html)
            self.assertIn("eos-auth-monitor-spy-tag", html)
        self.assertNotIn("No character of this account has a problem.", own)
        self.assertNotIn("Nothing to do.", corporation)


class TestDashboardPage(DashboardTestCase):
    def test_should_show_both_widgets_on_alliance_auths_dashboard(self):
        # the member of the snapshot, as their Corporation's CEO as well
        AuthUtils.add_permissions_to_user_by_name([BASIC_ACCESS], self.member)
        self.client.force_login(self.member)

        content = self.client.get(reverse("authentication:dashboard")).content.decode()

        self.assertLess(
            content.index("eos-auth-monitor-dashboard-own"), content.index("eos-auth-monitor-dashboard-corporation")
        )
