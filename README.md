# EOS Auth Monitor

An [Alliance Auth](https://gitlab.com/allianceauth/allianceauth) app that shows
which accounts and Corporations of an Alliance need attention: characters
whose corptools audit is incomplete, Corporations without a working corptools
or aa-structures token, members not registered in Auth, and how many members
have linked Discord, Mumble, QQ and Telegram.

The app reads what Alliance Auth and the installed apps already hold. Its
only ESI calls are the member list and the roles of each Corporation, which no
installed app stores (see [ESI](#esi)). Every check can be switched off.

> **Status: in development.** Releases are tagged (`v0.0.1` is the first);
> install a tag, not the branch.

## Features

- **Cockpit**: percentages across the whole Alliance at a glance - share of
  mains with Discord, Mumble, QQ and Telegram linked (mains only: members
  Auth does not know stay out), share of members
  registered in Auth, share of characters with a complete corptools
  Character Audit, share of Corporations with a working corptools
  Corporation Audit and aa-structures owner - and a tile with the number of
  connections per service. Every tile opens a list, see *Service lists*,
  *Audit lists* and *Unknown characters*
- **Unknown characters** behind the *Members registered* tile: every member
  of the Alliance without a main in Auth, with its Corporation and whether it
  is *not in Auth* or in Auth on an account with *no main*; sortable
- **Most problems first**: Corporation tiles, mains, characters and the service
  lists are ordered by the number of problems, then by name
- **Filter** above the Corporations of the overview: name or ticker, and a
  switch to show only the Corporations with problems
- **Table or tiles**: the Corporations of the overview as one sortable table
  line each (the default) or as tiles; the browser remembers the choice
- **Service tiles** on the overview and on each Corporation page: the share of
  mains that linked Discord, Mumble, QQ or Telegram, each opening its list;
  on the Corporation page preceded by a tile per checked app (registered
  members, Character Audit, Corporation Audit, Structures)
- **Active in Mumble**: of the days a main played EVE, the share on which it
  was connected to Mumble too - on the Mumble tiles, per Corporation on the
  overview and per main in the Mumble lists, see
  [Active in Mumble](#active-in-mumble)
- **One tile per Corporation**: its name as the title, the number of
  accounts with problems, below it each app with its share of complete
  entries (registered members, Character Audit, Corporation Audit,
  Structures, every service)
- **Each character counts where it is**: an account may have characters in
  several Corporations of the Alliance, and each is rated in the Corporation
  it is in - an alt with a problem turns its own Corporation red, not its
  main's. A character in a Corporation outside the overview counts with its
  main
- **Corporation detail**: a to-do list first - per failed check the mains it
  concerns (also mains elsewhere whose alts here fail it) and what they have
  to do (in aa-charlink where it is installed), and the members not registered in Auth,
  each group with a button that copies the names for an EVE mail and one that
  downloads them as a CSV file; a further button downloads the whole list, a
  line per name with its problem. Then every
  member of the Corporation, reduced to mains: the own mains with problems (or
  with spy markers or GM transactions, see below) as
  cards with keywords naming their problems - a card names the other
  Corporations of the Alliance where the main's alts are ("Alts in ...", an
  icon with the same text in the list below; display only, nothing is rated
  by it) - the
  others as a compact list; then a section *Alts of mains in other
  Corporations* - a card per main elsewhere with its alts here, marked
  "Main in ...", red or yellow when an alt here has something open, the
  same order as the own cards and those with nothing open last (without that
  account's service icons and Director crown for a viewer without
  `view_all`); mains outside the Alliance, which are not checked, only named,
  with eos-spy-network's markers of their alts here where those show - and
  members unknown to Auth as a compact list. The tile *Registered in Auth* opens every
  member with its main, those without a main first; the tile *Character
  Audit* opens every character it rates with its failed checks, failing ones
  first, then the members unknown to Auth, which count as failing - corptools
  cannot audit them
- **Account detail**: the characters with problems, with the details of
  each problem - which scopes are missing (the first two and how many more,
  the whole list as a tooltip), which sections are stale - and
  what to do about it, with a link to
  [aa-charlink](https://github.com/Maestro-Zacht/aa-charlink) where it is
  installed (otherwise to the app where it is done); a missing Director token
  points to the box *Corporation Audit (Full)* that this app adds to
  aa-charlink (see below), the Corporation's own
  problems in the header as well; each character's name links to its
  corptools Character Audit; the characters without problems folded away
  below
- **Service lists**: per Corporation and per service every main and whether
  it has linked that service; per service the same for the whole Alliance
- **Audit lists** behind the cockpit tiles, for the whole Alliance: *Character
  Audit* lists every main with a tag per failed character check (and how many
  of its characters fail it); *Corporation Audit* and *Structures* list every
  Director of the Alliance's Corporations with its main and whether it has
  the app's token - a token with every Corporation-audit scope, or a place
  among the enabled characters of the Corporation's aa-structures owner -
  those without first. A Director unknown to Auth is tagged *not in Auth*;
  see [Directors](#directors)
- **Page header**: the app's name and version, below it the page - Corporation
  overview, Corporation details, Main details, Active in Mumble, the service's
  name
- **Rebuild now** with a progress bar while the task runs
- **Build figures** in the footer for holders of `view_all` or `manage_settings`:
  duration, time per step, database queries, sizes of the Alliance and of the
  stored result
- **My account** for members: their own characters, what is wrong and what
  to do about it - nothing about other accounts; the service tiles open
  Alliance Auth's services page (an unlinked QQ or Telegram tile is grey, not
  red: nobody has to use them), and each problem links to aa-charlink where
  it is installed, with a hint which app to tick there (otherwise to the app
  of the check, with that app's hint)
- **Navbar tabs** from the narrowest view to the widest: *My account*, *My
  Corporation* (the Corporation of the own main), *Alliance overview*, then
  *Settings* - each only for those who may open it
- **Dashboard widgets** on Alliance Auth's dashboard: *My account*, the
  own account in short (failed checks with the number of characters, linked
  services) for holders of `view_own`, and *My Corporation*, the own main's Corporation in short (its problems, each
  to-do group with the number of mains, the unregistered members) for holders
  of `basic_access`; each links to its page in the app and is hidden while the
  overview has nothing about the viewer. Viewers who may see eos-spy-network's
  markers or eos-tax's GM transactions (see below) get them on both widgets
  too, counted like the rest, and a red border; if one of those apps fails,
  its lines are left out without a notice
- **Notice to members**: a text from the settings page, shown as an info box
  on *My account* and *My Corporation*; no box while it is empty
- **Settings page**: the Alliance, chosen from a searchable dropdown; a
  switch for every check, grouped by app, and for every service; which
  corptools sections and scopes the checks count; the notice to members
- **eos-spy-network markers** where
  [eos-spy-network](https://github.com/fthomas-de/eos-spy-network) 0.1.10 or
  newer is installed, for viewers holding its `view_suspects`: a *Spy network* column in the overview table (characters
  with markers per Corporation), a tile with that number on the Corporation
  page opening the Corporation in eos-spy-network, a to-do entry per marker
  with the characters, a tag per marker on the main's card on the
  Corporation page (the card's border turns red, a main with markers alone
  gets one), and each character's markers on the account page.
  Each character counts in the Corporation it is in. The markers are shown
  only - except *Capital in contract*: it stays a spy tag, but for the
  viewers who see it the character counts as a problem (problem accounts,
  counts, order and colours). No marker changes the smart filter; the
  *My account* page never shows them
- **eos-tax GM transactions** where
  [eos-tax](https://github.com/fthomas-de/eos-tax) is installed, for viewers
  holding `eos_tax.admin_view` or `eos_tax.gm_bots_access` (eos-tax's own
  rule for its *GM Transactions* tab; its CEO role `eos_tax.basic_access`
  for the own Corporation only, see the permissions below): the characters its GM Transactions
  page lists against "GM X", alts outside the Alliance included. A card
  stands for the whole account: a main is marked wherever it has a card
  (own main, main elsewhere with alts here, main outside the Alliance named
  by the member list) when any character of its account has one. The
  Corporation tile and the overview column count those mains, the cockpit
  tile sums the Corporations (an account with cards in two Corporations
  counts twice); the tiles open eos-tax's page. A pink to-do entry with the
  mains concerned, a pink tag on their cards on the Corporation page (like
  the spy tags) and a pink marker beside each such character on the account
  page. Only shown, like the spy markers
- **Smart filter** for
  [allianceauth-securegroups](https://github.com/Solar-Helix-Independent-Transport/allianceauth-secure-groups),
  see [Smart filter](#smart-filter)
- Sortable tables, in pages of 100 rows (25 to 500 to choose) where they are
  longer than 25; the overview's Corporation table keeps its own filter and
  no pages; the pages work on a phone
- Checks and services of an app that is not installed are hidden
  automatically

## aa-charlink box

With corptools and [aa-charlink](https://github.com/Maestro-Zacht/aa-charlink)
installed, this app adds a box **Corporation Audit (Full)** to
CharLink's page (CharLink's `charlink` hook). It is CharLink's own *Corporation
Audit* box plus the scope `esi-structures.read_corporation.v1`: CharLink's box
takes its scopes from `corptools.views.CORP_REQUIRED_SCOPES`, which lacks it,
while the *Director token missing* check asks for every scope of
`corptools.app_settings.CORP_REQUIRED_SCOPES`, which has it. A Director who
ticks the new box gets a token the check accepts; CharLink's own box is not
needed as well, hence *Full*. CharLink's admin lists it
under this app; it can be hidden there like any other box. Its *added* status
is CharLink's own for the Corporation Audit: the Corporation is in the audit.

## How accounts are counted

An account belongs to the overview when its **main character** is in a
Corporation of the configured Alliance. It appears on the tile of the main's
Corporation. All characters of the account are checked, including alts
outside the Alliance: a missing token on an alt is a problem of the account.
Only *Director token missing* stays with the Alliance: a Director of a
Corporation elsewhere owes the Alliance no Corporation token, and that
Corporation is not asked for its roles. With *Only characters in the
Alliance* on, the alts outside the Alliance are left out altogether: not
checked, not shown, not counted.

Services are linked per Auth account, not per character, so the service
figures count mains.

The tiles show every Corporation Auth knows as a member of the Alliance, and
the Corporation of every main on top of that.

On the Corporation page, a member from the ESI member list is shown under
its main when Auth knows its account. A member Auth does not know - or an
account without a main - is listed as "Not registered in Auth". It stays out
of the service shares, which count mains only; the cockpit's *Members
registered* tile lists them all.

## Checks

A check only runs when its app is installed and it is switched on in the
settings.

### corptools - Character Audit

| Check | A character fails when |
|---|---|
| Audit missing | it has no `CharacterAudit` |
| Scopes missing | none of its tokens carries all scopes corptools asks for (`get_character_scopes()`), minus the scopes left out in the settings; the detail names the scopes the most complete token lacks |
| Audit inactive | a section corptools counts has not updated for longer than `CT_CHAR_MAX_INACTIVE_DAYS`, minus the sections left out in the settings; the detail names them |
| Director token missing | the character is in the Alliance, corptools has read its roles and it is a Director, but none of its tokens carries all scopes of the Corporation audit (`CORP_REQUIRED_SCOPES` plus the roles scope), minus the Corporation scopes left out in the settings; the detail names what the most complete token lacks. The Directors come from the roles corptools read and, with *Fetch data from ESI* on, from ESI (see [ESI](#esi)), which also names Directors without any token |

*Scopes missing* is a problem only from the number of missing scopes set as
*Scopes missing: a problem from* (5 by default). Fewer is a **warning**: it
shows in the warning colour on the Corporation page (a card with a yellow
border and a to-do group of its own, *Scopes missing (warning)*, also in the
CSV export), on the account page, on *My account* and in the dashboard
widgets (a yellow border while there is nothing worse), but it is no problem
anywhere: not on the overview, in the cockpit, the percentages, the problem
counts, the sorting, the Character Audit list or the smart filter. A main with
a warning and any problem keeps its red card. *Director token missing* stays
a problem with any number of scopes - unless another Director of the same
account in the same Corporation has a token with every Corporation-audit
scope: then it is a warning in the same way (*Director token missing
(warning)*), since the Corporation audit runs on that token already. It
takes a rebuild with 0.0.31 or later; until then it stays a problem.

A Corporation where no Director's token could read the roles (the ESI call in
[ESI](#esi) found no token, or none worked) carries a small info mark beside
its name, *No Director token* as its tooltip, on the overview and its page:
the check cannot see its Directors there. The mark is not a problem and does
not count in the percentages; it only exists while *Fetch data from ESI* is
on together with the check or a Director list.

### Directors

The Director lists behind the *Corporation Audit* and *Structures* tiles take
the Directors of each Corporation of the Alliance from ESI (with *Fetch data
from ESI* on, see [ESI](#esi)) and from the roles corptools read. Without ESI
they know only the Directors corptools read - characters with a token - and
say so. A list exists while at least one check of its app is on; the lists
change no percentage and no problem count.

"Audit inactive" follows the conditions of corptools'
`CharacterAudit.is_active()` - which sections count depends on corptools'
`CT_CHAR_*_MODULE` settings and its own configuration - but is worked out by
this app: `is_active()` saves the audit, and this app does not write to
corptools' tables.

### corptools - Corporation Audit

| Check | A Corporation fails when |
|---|---|
| Corporation audit missing | it has no `CorporationAudit` |
| Corporation token missing | no character of the Corporation has one token with all scopes corptools needs for the Corporation audit (`CORP_REQUIRED_SCOPES` plus the roles scope), minus the scopes left out in the settings |
| Corporation data stale | a section of the Corporation audit (Assets, Wallet, Tracking, ...) has not updated for longer than *Stale after* on the settings page, usually because the character behind the token lost its roles; an audit that never updated at all counts too. Sections left out in the settings do not count |

A section corptools has never written a timestamp for is left alone: corptools
only writes one once the module has run, and some modules never apply to a
Corporation.

### aa-structures

| Check | A Corporation fails when |
|---|---|
| No structure owner | it is not set up as an owner |
| Structure owner inactive | the owner exists but is switched off; the other checks are skipped then |
| No structure owner character | the owner has no enabled character left to fetch data with |
| Structure sync failing | aa-structures reports a sync that is not up to date (`Owner.are_all_syncs_ok`); the detail names it: Structures, Notifications, Forwarding or Assets |

## Services

| Service | Source | A main counts as linked when |
|---|---|---|
| Discord | Alliance Auth service `allianceauth.services.modules.discord` | the account has a `DiscordUser` |
| Mumble | Alliance Auth service `allianceauth.services.modules.mumble` | the account has a `MumbleUser` |
| QQ | [aa-qqbot](https://github.com/yilifaer/aa-qqbot-plugin) | the account has a `Binding` (verified or trusted) |
| Telegram | [aa-discord-telegram-bridge](https://github.com/radioactive68/AUTH-Discord-Telegram-Bridge) | the account has a `TelegramUser` with a Telegram user ID |

### Active in Mumble

With the Mumble service and corptools installed, the app notes per main with
Mumble linked and per day (EVE time) whether it played EVE and whether it was
connected to Mumble. A main's share is its days with both out of its days in
EVE, over the last *Mumble activity: days* whole days - but no day before
*Mumble activity: from*, if set - today is left out. A
day in Mumble without EVE changes nothing; a main without Mumble linked or
without a day in EVE has no share ("-").

| Shown | Where |
|---|---|
| The mean of the mains' shares, each main counting once | below the linked share on the Mumble tile of the cockpit and of the Corporation page; per Corporation as a row of its overview tile and a column of the overview table |
| A main's share, its days as tooltip | a column of the Mumble lists (Alliance and Corporation) |
| A main's share with its days | below *linked* on the Mumble tile of the account page (not *My account*) |
| A main's days one by one | behind the Mumble tile of the account page: every day of the window, today first and marked as not counted yet, with *yes* for EVE and Mumble and a red *no* for a day in EVE without Mumble |

It is shown, never rated: no problem, border or sorting follows from it.

Where the days come from - the app asks neither ESI nor the Mumble server:

| Day | Source | Counts |
|---|---|---|
| Mumble | `MumbleUser.last_connect` and `last_disconnect`, written by Alliance Auth's Mumble authenticator | the day of the connect, the day of the disconnect, and today while connected - for at most 24 hours after the connect, which assumes a Mumble server restarted daily; without that a lost disconnect would count for ever |
| EVE | `CharacterAudit.last_known_login` and `last_known_logoff` of every character of the account the overview counts, read by corptools with `esi-location.read_online.v1` | the day of the login, the day of the logoff, and the day corptools read it while the character was online |

ESI only knows a character's last session and corptools reads it about once
a day per character: a day in EVE shows up to a day late, and of two sessions
on different days between two reads the earlier day is lost. A lost day drops
out of both sides of the share. A character without a corptools token
contributes no days.

## ESI

No installed app stores who is in a Corporation - corptools' member tracking
only updates characters it already audits. The task therefore reads, per
Corporation:

| Endpoint | Scope | Token |
|---|---|---|
| `GET /corporations/{corporation_id}/members/` | `esi-corporations.read_corporation_membership.v1` | any token with that scope of a character in that Corporation, from django-esi's store - whichever app it was granted for; corptools' Corporation audit requires the scope anyway. No in-game role needed |
| `GET /corporations/{corporation_id}/roles` | `esi-corporations.read_corporation_membership.v1` | Corporations of the Alliance only; a token of a character corptools knows as a Director of that Corporation (ESI lists the roles of all members to a Director, Personnel Manager or a character with grantable roles). Names every Director, also those corptools never read the roles of because they have no token - for the check *Director token missing* and the Director lists. Skipped where no such token exists |
| `POST /universe/names/` | none | for members and Directors Auth has no name for |

django-esi caches the responses and honours their expiry. The app asks for
no scopes of its own and adds no login step. When it uses a token, django-esi
refreshes it and saves the new access token, as for any app. A token that
fails (a character who left the Corporation keeps its token) is skipped and the
next one tried, on every run; failed calls are not cached and count towards
ESI's error limit. When ESI itself does not answer (a server error, the error
limit, no network), the run fails and the last result stays. *Fetch data from ESI*
in the settings switches all of these calls off; the Corporation page then
shows the registered accounts only, and the check *Director token missing*
and the Director lists know only the Directors corptools read.

The character count of a Corporation on the overview is not read from ESI by
this app: it is the member count Auth keeps on the Corporation
(`EveCorporationInfo.member_count`, public ESI data that Auth refreshes
itself). Where the member list was read, its count is used instead.

## How the data is updated

A periodic task, `eos_auth_monitor.tasks.update_snapshot`, reads the other
apps and stores the result; the pages only show that result and say how old
it is. The task runs once at a time (`QueueOnce`), keeps a single row and
replaces it on every run.

The task also runs after the settings are saved, and on *Rebuild now*, which
holders of `view_all` or `manage_settings` find above every page once an
Alliance is chosen. Settings saved while a run is under way make that run
start over once with what was saved. While it is
queued or running, a progress bar shows its step; the page reloads itself
once the task is done. The progress lives in the default cache for up to an
hour.

While it builds, the task measures itself: the seconds per step, the number and
duration of its database queries, and how many Corporations, accounts and
characters it read. The figures are stored inside the snapshot and shown as a
line at the foot of the pages to holders of `view_all` or `manage_settings`
(the step times as its tooltip). ESI time is part of the *Reading member
lists* step. A page view only reads the settings and the stored result and
is not part of the figures.

A second periodic task, `eos_auth_monitor.tasks.record_activity`, notes the
days for [Active in Mumble](#active-in-mumble) for the mains of the last
result and deletes the days older than the setting keeps. It reads two tables
and writes its own; without a stored result, the Mumble service or corptools
it does nothing. The pages read the days when they are shown.

## Requirements

| | |
|---|---|
| Alliance Auth | 5.1.4 or newer, below 6 (the migrations need `eveonline` 0025, first in 5.1.4) |
| Python | 3.10 or newer |
| Optional | allianceauth-corptools, aa-structures, aa-qqbot, aa-discord-telegram-bridge, eos-spy-network (0.1.10 or newer), eos-tax (0.4.31 or newer), the Discord and Mumble services of Alliance Auth |

None of the optional apps is a dependency of the package. `pip install` will
not pull them in, nor upgrade the ones you have.

## Installation

1. Install the package into the virtual environment of your Alliance Auth:

   ```bash
   pip install git+https://github.com/fthomas-de/eos-auth-monitor.git@v0.0.1
   ```

   Use the latest tag from the repository in place of `v0.0.1`.

2. Add `"eos_auth_monitor",` to `INSTALLED_APPS` in `local.py`, and the
   periodic tasks below it (the second only for
   [Active in Mumble](#active-in-mumble)):

   ```python
   CELERYBEAT_SCHEDULE["eos_auth_monitor_update_snapshot"] = {
       "task": "eos_auth_monitor.tasks.update_snapshot",
       "schedule": crontab(minute="*/30"),
   }
   CELERYBEAT_SCHEDULE["eos_auth_monitor_record_activity"] = {
       "task": "eos_auth_monitor.tasks.record_activity",
       "schedule": crontab(minute="*/15"),
   }
   ```

3. Run migrations and collect static files:

   ```bash
   python manage.py migrate
   ```

   ```bash
   python manage.py collectstatic --noinput
   ```

4. Restart supervisor.

5. Give the permissions below to the groups or states that should see the
   app, then choose the Alliance on *Auth Monitor → Settings*. Until an
   Alliance is chosen, the overview stays empty.

The app creates no groups, states, permission assignments or periodic tasks
by itself.

## Permissions

| Permission | Who | What |
|---|---|---|
| `eos_auth_monitor.basic_access` | CEOs, directors | The Corporation of their own main: its members, accounts and service lists, the CSV export of its to-do list, its widget on the dashboard; the progress bar |
| `eos_auth_monitor.view_all` | Leadership | Cockpit and every Corporation of the Alliance, the Alliance-wide service and audit lists, the CSV export of every to-do list, *Rebuild now* |
| `eos_auth_monitor.manage_settings` | Admins | The settings page: Alliance, checks, services, corptools sections and scopes; *Rebuild now* |
| `eos_auth_monitor.view_own` | Members (a state is fine) | *My account* and its widget on the dashboard: their own account - characters, problems, what to do, which services are linked. Nothing about other accounts or the Corporation's figures |

The menu entry shows for anyone holding one of them; a logged-in user
without the permission a page needs gets "403 Forbidden". Only the **main
character** counts for `basic_access`, and like every Alliance Auth app page,
the app needs a main character. Superusers hold every permission and see
everything.

`basic_access` shows every account of the Corporation with **all its alts**,
alts outside the Alliance included (unless *Only characters in the Alliance*
is on), and for members whose main is elsewhere
that main and its Corporation. Give it to a leadership group, **never to a
state**: every member would see who plays which alt. `basic_access` follows
the main, not in-game roles - someone who loses the CEO role keeps it until
removed from the group.

A holder of `view_own` alone is sent from the menu entry to *My account*. An
account whose main is not in the Alliance is not part of the overview, and
the page says so; its dashboard widget is not shown.

The dashboard widget of the Corporation follows `basic_access` only:
leadership with `view_all` alone sees no widget.

eos-spy-network's markers (overview column, Corporation tile and to-dos,
account page, their CSV export) need its permission
`eos_spy_network.view_suspects` on top of the page's own (`view_evidence` is
gone since eos-spy-network 0.0.31); without it nothing of eos-spy-network
shows. Its CEO
role `eos_spy_network.view_own_corporation` alone shows them for the Corporation of the viewer's main only - its tile,
to-dos, card tags, CSV export and account pages, no cockpit tile or overview
column - and only the markers eos-spy-network's own page shows that CEO.

eos-tax's GM transactions need `eos_tax.admin_view` or
`eos_tax.gm_bots_access` on top of the page's own; without either nothing of
eos-tax shows. eos-tax's CEO role `eos_tax.basic_access` alone shows them for
the Corporation of the viewer's main only - its tile, to-dos, card tags, CSV
export and account pages, no cockpit tile or overview column - and only the
characters eos-tax's own page lists for that CEO.

## Settings

Everything is set on the settings page in the app; there is nothing else to
put in `local.py`.

| Setting | Meaning |
|---|---|
| Alliance | The Alliance whose accounts and Corporations are monitored; a searchable dropdown of the Alliances Auth knows |
| Stale after (days) | When a section of the corptools Corporation audit counts as stale. Empty (the default): the same limit corptools uses for characters, `CT_CHAR_MAX_INACTIVE_DAYS` |
| Scopes missing: a problem from | How many Character Audit scopes a character must lack for *Scopes missing* to be a problem; fewer is a warning (see [corptools - Character Audit](#corptools---character-audit)). 5 by default, 1 rates every missing scope a problem; only with corptools installed |
| Fetch data from ESI | See [ESI](#esi); on by default |
| Only characters in the Alliance | Leaves out every character of an account that is not in the Alliance - in the checks, the pages and the counts (see [How accounts are counted](#how-accounts-are-counted)); off by default |
| Mumble activity: days | Over how many past days [Active in Mumble](#active-in-mumble) is worked out, and how long its days are kept; 30 by default |
| Mumble activity: from | A date before which no day counts for [Active in Mumble](#active-in-mumble), on top of the days window; days noted earlier are hidden, not deleted. Empty: no limit. Saving it alone starts no rebuild |
| Checks | One switch per check, grouped by app |
| Services | One switch per service, to hide a service the Alliance does not use |
| corptools: what the checks count | Four lists - Character Audit sections and scopes, Corporation Audit sections and scopes. Untick what the Alliance does not use, e.g. *Moon Observations* and `esi-industry.read_corporation_mining.v1` for an Alliance without moons; a section and its scope are separate entries |
| Notice to members | Plain text, shown as an info box on *My account* and on *My Corporation* (the Corporation page of the viewer's own main, not other Corporations); line breaks are kept and web addresses become links. Empty (the default): no box. Changing only the notice starts no rebuild |

A check, section or scope added in a later release starts switched on.

## Third-party assets

The searchable dropdown uses [Tom Select](https://tom-select.js.org/) 2.6.2,
loaded from cdnjs with a subresource integrity hash, on the settings page
only. Tables use the DataTables bundle Alliance Auth ships.

## Data protection

The app stores its settings, the last result of the task and the days of
[Active in Mumble](#active-in-mumble).
The result holds what other apps already hold - character and Corporation
names, whether an account has linked Discord, Mumble, QQ or Telegram, which
checks a character fails, which alts belong to which main - plus the IDs
and names of Corporation members not registered in Auth, read from ESI:
people who never signed in to Auth. It is shown to the holders of the
permissions above, alts and cross-Corporation mains included (see
[Permissions](#permissions)). It stores whether a service is linked, not the
Discord, QQ or Telegram account itself. Every run replaces the result, so a
member who left is gone from it after the next run; nothing is kept longer.

Active in Mumble is the one thing kept over time, and a record of activity:
per main with Mumble linked and per day, whether it played EVE and whether it
was connected to Mumble - two yes/no values, no times, characters or
channels. The days are kept as long as *Mumble activity: days* says (30 by
default) and deleted after that, and with the Auth account. Leadership sees
each main's share in the Mumble lists (`view_all`; `basic_access` for the own
Corporation); members do not see it. Without the periodic task
`record_activity` nothing is noted.

eos-spy-network's markers are not stored here: each page reads them from
eos-spy-network's own stored result while it is shown, and only for viewers
holding its `view_suspects`. eos-tax's GM transactions are read the
same way from eos-tax's last stored GM report.

## Languages

English, German, Russian and Simplified Chinese. The German, Russian and
Chinese texts are machine-generated and may be inaccurate; a correction goes
into `tools/glossary.py`. EVE terms - Corporation, Alliance, Character, Main -
stay English. The compiled catalogues are part of the package, no extra step
is needed.

## Upgrading

```bash
pip install -U git+https://github.com/fthomas-de/eos-auth-monitor.git@<tag>
```

```bash
python manage.py migrate
```

```bash
python manage.py collectstatic --noinput
```

Then restart supervisor.

**From 0.0.1:** the securegroups smart filter is gone, and migration 0005
drops its table. Before upgrading, remove *Smart Filter: Auth Monitor
problems* from every smart group and delete it in the Django admin; a
binding left behind (*Smart Filter Catalog*) points to a table that no
longer exists and breaks securegroups' group updates. The smart filter of
today, *Auth Monitor character problems*, is a new one with a table of its
own (migration 0007).

## Smart filter

With allianceauth-securegroups installed, the Django admin offers *Smart
Filter: Auth Monitor character problems*. It passes an account none of
whose characters has a problem - the character checks, not the
Corporation's own problems; alts in other Corporations count, as far as
*Only characters in the Alliance* keeps them. *Reversed logic* passes the
accounts that have problems instead. The group audit names the failed
checks.

The filter reads the last stored result, so it is as current as the last
rebuild. An account the overview does not know - main outside the
Alliance - fails either way. **Before the first result is stored,
everyone fails**: a smart group using the filter would lose its members
until the next rebuild, so run *Rebuild now* before binding it to a group.

## Uninstalling

1. Remove *Smart Filter: Auth Monitor character problems* from every smart
   group and delete it in the Django admin, then remove the app's tables:

   ```bash
   python manage.py migrate eos_auth_monitor zero
   ```

2. Remove `"eos_auth_monitor",` and the `CELERYBEAT_SCHEDULE` entry from
   `local.py`.
3. Uninstall the package and restart supervisor:

   ```bash
   pip uninstall eos-auth-monitor
   ```

4. Remove the app's permissions and content types, by app label only, in
   `python manage.py shell`:

   ```python
   from django.contrib.contenttypes.models import ContentType
   ContentType.objects.filter(app_label="eos_auth_monitor").delete()
   ```

   Deleting the content types takes their permissions with them. Do not use
   `remove_stale_contenttypes --include-stale-apps`: it also removes what
   other uninstalled apps left behind.

The data of the other apps is not touched: the app only reads it (django-esi
refreshing a token it used aside).

## Possible extensions

- Checks for the services themselves, e.g. "main without Discord"
- Checks for further apps, each in its own group in the settings

## License

[MIT](LICENSE)
