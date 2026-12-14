# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.5] - 2026-12-14

### Added

- **A Corporation column in a Corporation's Character Audit list**: each
  character's Corporation, so an alt outside the Alliance, counted with its
  main, stands out.

### Changed

- **The header of a Corporation's pages links every list**: *Registered in
  Auth* and *Character Audit* are buttons like the services, so the service
  lists, both lists and the account page lead to each other.

## [0.1.4] - 2026-12-02

### Changed

- **The *My account* dashboard widget counts as *My Corporation* does**:
  "Characters: 2" instead of "2 characters", so both widgets name what they
  count.

## [0.1.3] - 2026-12-02

### Added

- **Capital in contract gets the red warning triangle** at the character on
  the account page, like any other problem, and ranks with the problems there.
- **The Character Audit lists show eos-spy-network's markers and eos-tax's GM
  transactions** beside the checks, for their viewers. Whether a main or
  character is complete stays corptools' audit, as on the tiles.

### Changed

- **GM transactions are counted by characters.** A GM transaction still marks
  the whole account's card, but the Corporation tile, the *GM* column, the
  cockpit tile, the to-do list, its CSV and both dashboard widgets now count
  and name the characters, alts in other Corporations included.
- **Spy and GM tags look the same everywhere**, with their description as
  tooltip; the check tags on the main cards got their tooltip as well.

### Fixed

- **The *My Corporation* widget shows Corporation problems in red**, as the
  Corporation page does, not in the warning colour.

## [0.1.2] - 2026-12-02

### Added

- **The dashboard widgets show eos-spy-network's markers and eos-tax's GM
  transactions**: *My account* with the number of characters, *My
  Corporation* as its to-do list counts them, both with a red border. Only for
  viewers with those apps' permissions; a failure there leaves the lines out
  without a notice on the dashboard.

### Changed

- **Capital in contract counts as a problem.** eos-spy-network's marker stays
  a spy tag, but for viewers who see it the character counts as a problem
  character: its account becomes a problem account, with the counts, order
  and colours that go with it.

## [0.1.1] - 2026-11-28

### Changed

- **GM transactions need eos-tax 0.4.31 or newer.** The fallback to building
  eos-tax's GM Transactions page, for an eos-tax without its read API, is gone.
  With an older eos-tax, the page shows the notice that eos-tax could not be
  read.
- **Markers need eos-spy-network 0.1.10 or newer.** The checks for older
  releases (without the read API, or without the Corporation filter of the
  CEO role) are gone. With an older release, the page shows the notice that
  eos-spy-network could not be read.

## [0.1.0] - 2026-11-26

### Added

- **The overview's Corporation tiles show the spy and GM numbers**, like the
  table's *Spies* and *GM* columns, to viewers with eos-spy-network's or
  eos-tax's permissions.

### Changed

- **A failing eos-spy-network or eos-tax no longer fails the page.** Their
  markers and GM transactions are read on every page view; an exception there
  now leaves that part out of the page, logs it with its traceback and shows a
  notice, instead of an error page.
- **GM transactions come from eos-tax's read API** (`eos_tax.api`) instead of
  building eos-tax's whole GM Transactions page on every page view. An eos-tax
  older than that API still works through the old path.
- **The Corporation page's to-do card is yellow when it holds only
  warnings**, like the main cards. A problem, unregistered members, a spy
  marker or a GM transaction keep it red.

### Removed

- `Corporation.problem_count`: no page used it; the pages count the accounts
  with problems.

## [0.0.42] - 2026-11-26

### Changed

- **Auth groups on *Main details* and *My account* include the groups a state
  hands out.** They were left out, so an account whose groups all come from a
  state showed none.

## [0.0.41] - 2026-11-26

### Added

- **Auth groups on *Main details* and *My account***: the account's groups, in
  brackets after the main's name in the title of the table. Groups a state
  hands out are left out. Display only.

### Changed

- **Active in Mumble is weighted by days**: on the Corporation tiles, the
  overview and the cockpit it is now the days in Mumble of all mains' days in
  EVE, one point per day, so a main with more days weighs more. It was the
  mean of the mains' shares, each main once. A main's own share is unchanged.

## [0.0.40] - 2026-11-24

### Added

- **Alts' Corporations link to their page** on *Main details* and *My
  account*: in the Corporation column of the table and of the folded list, every
  Corporation of the Alliance other than the main's links to its Corporation
  page, for viewers with *view_all*. Corporations outside the Alliance and
  everyone without *view_all* keep plain text.

## [0.0.39] - 2026-11-19

### Added

- **Mumble activity: from**: a start date for Active in Mumble. No day before
  it counts, on top of the window of *Mumble activity: days*; days noted
  earlier are hidden, not deleted. Saving it alone starts no rebuild.
  Migration `0012`.
- **Alts in ...** on a main's card on the Corporation page, and an icon with
  the same text in the list *Without problems*: the other Corporations of the
  Alliance where the main's alts are. Display only.

### Tests

- eos-spy-network's marker `capital_contracts` is covered like the other
  kinds (card tag, to-do, CSV group; the app offers the kind).

## [0.0.38] - 2026-11-19

### Changed

- **eos-tax GM transactions mark the whole account**: a main's card on the
  Corporation page turns pink and red, and the main joins the GM to-do and
  its CSV, when any character of its account has a GM transaction - also an
  alt in another Corporation, before only the characters counted on that
  page. The same for the cards of mains elsewhere in *Alts of mains in other
  Corporations*. One rule for every viewer, the full GM view and eos-tax's
  CEO role alike; the CEO still sees findings on the own Corporation's page
  only.
- **GM transactions of characters outside the Alliance count too**: the
  rule of 0.0.15 (only characters still in a Corporation of the Alliance)
  is gone; such an alt shows its marker on the account page and marks its
  main's card.
- **The GM tile and the overview's *GM* column count mains**, the number in
  the GM to-do, instead of characters; the cockpit tile sums the
  Corporations, as the spy tile does - an account with cards in two
  Corporations counts in both.
- Deploy together with or after the next eos-tax release (its CEO view of
  GM transactions by whole accounts): with an older eos-tax a CEO sees only
  the characters in the own Corporation or booked while in it, so an alt
  elsewhere marks nothing for him. Nothing breaks with either version.

### Added

- **GM transactions of mains outside the Alliance**: as the spy markers of
  0.0.37, a main outside the Alliance named in *Alts of mains in other
  Corporations* gets a pink tag and a red border when its alt here or its
  main has a GM transaction, and joins the GM to-do (unlinked) and its CSV.

## [0.0.37] - 2026-11-19

### Changed

- **Alts of mains in other Corporations in a section of their own** on the
  Corporation page: a main elsewhere whose alts here have something open no
  longer stands among the Corporation's own mains. The section, which
  replaces *Members whose main is in another Corporation*, gives every main
  elsewhere a card with its alts here - red or yellow as before, in the same
  order as the own cards, those with nothing open last and plain. Mains the
  overview does not rate (outside the Alliance) are named as before, and a
  main is no longer listed twice. Without a member list (ESI off) the mains
  elsewhere now show as well.
- **eos-spy-network markers need `view_suspects` only**: eos-spy-network
  0.0.31 dropped `view_evidence`, which the markers here needed as well.
  Deploy together with eos-spy-network 0.0.31: with an older one, a holder
  of `view_suspects` alone sees the markers here before eos-spy-network
  shows them the evidence. With 0.0.31 the CEO role also brings the markers
  of a visiting main's alts in the own Corporation (eos-spy-network's whole
  visitor accounts); they show on its card in the new section.

### Added

- **eos-spy-network markers on alts of mains outside the Alliance**:
  eos-spy-network 0.0.31 checks such accounts and shows them to the CEO of
  the alt's Corporation; this app does not rate them. Their markers now show
  for eos-spy-network's viewers on the Corporation page: spy tags and a red
  border on the main's card in *Alts of mains in other Corporations* (those
  first), the alts in the spy to-do (without a link - there is no account
  page) and its CSV group, counted in the spy tile and the overview's
  *Spies* column. Needs the Corporation's member list (or the characters
  Auth knows there), which names these mains.

## [0.0.36] - 2026-11-18

### Changed

- **403 instead of the login page**: a logged-in user without the page's
  permission now gets "403 Forbidden"; before, they were sent to the login
  page as if logged out. Users who are not logged in still go to the login.

### Fixed

- **CEO roles of eos-tax and eos-spy-network kept to their Corporation**: a
  viewer with `view_all` and only eos-tax's `basic_access` or
  eos-spy-network's `view_own_corporation` saw GM transactions and spy
  markers of their own Corporation's characters on the page of another
  Corporation, where such a character now is or counts - card tags, red
  border, the GM to-do and its CSV group. They show on the own Corporation's
  page and the account pages only, as the README says.

## [0.0.35] - 2026-11-18

### Changed

- **Help mode remembered per user**: the switch keeps its state across
  pages, sessions and devices; on until the user switches it off. Saved in
  the new model `HelpMode` (migration `0011`), one row per user who used the
  switch.

## [0.0.34] - 2026-11-17

### Added

- **Help mode**: a *Help mode* switch in the app navbar, on with every page
  load, shows a question mark beside each area of the Alliance overview, the
  Corporation page and the account pages (*My account* in its own words);
  a click opens a popover saying what the area shows. On the tiles it sits
  in the top right corner. Switching it off hides them until the next page
  load. Not on the settings, the lists or the dashboard widgets.

## [0.0.33] - 2026-11-17

### Added

- **GM transactions for eos-tax's CEO role**: a viewer with
  `eos_tax.basic_access` but neither `eos_tax.admin_view` nor
  `eos_tax.gm_bots_access` now sees the GM transactions of their main's own
  Corporation - the Corporation tile (linked to eos-tax's page, which shows
  that CEO the same Corporation), the pink to-do, the card tags, the CSV
  group and the markers on the account pages. The characters are the ones
  eos-tax's page lists for that CEO. No cockpit tile or overview column for
  them, and nothing with an eos-tax too old to filter by Corporation.
- **Spy markers for eos-spy-network's CEO role**: the same for
  `eos_spy_network.view_own_corporation` without `view_suspects` and
  `view_evidence` - the markers eos-spy-network's own Corporation page shows
  that CEO, on their main's Corporation only. Needs eos-spy-network 0.0.30
  or later; an older one shows a CEO nothing.

## [0.0.32] - 2026-11-17

### Added

- **Director crown per character on the account pages**: *Main details* and
  *My account* show a crown beside each character that is a Director of its
  own Corporation (any of the Alliance's), in the problem table and in the
  folded list of characters without problems. Display only. The Directors
  come from the snapshot, so they only appear while the Corporation Audit or
  Structures checks run and the roles could be read.

## [0.0.31] - 2026-11-17

### Changed

- **Director token missing only warns when the account covers the
  Corporation**: where another Director of the same account in the same
  Corporation has a token with every Corporation-audit scope, a Director
  without one is a warning (yellow card, to-do group *Director token missing
  (warning)*, complete in the Character Audit share, dashboard widget yellow,
  passed by the smart filter) instead of a problem. Directors in another
  Corporation stay problems. Takes effect with the next rebuild.
- **aa-charlink box renamed to *Corporation Audit (Full)*** (was *Corporation
  Audit (Sovereignty)*): it carries every scope the Director check asks for,
  not only the sovereignty one, so CharLink's own *Corporation Audit* box is
  not needed as well. The hints of *Director token missing* name the new
  label.

## [0.0.30] - 2026-11-17

### Changed

- **Registered in Auth without a member list**: where no token could read a
  Corporation's member list, the Corporation page still shows the tile, with
  the number of its characters Auth knows that have a main and the reason
  instead of a share. Its list shows those characters with the same notice.
  Characters known to Auth on an account without a main count as unregistered,
  as with a member list: they appear in the to-do list and the Character Audit.
  The Alliance overview keeps leaving the row out. Takes effect with the next
  snapshot.

## [0.0.29] - 2026-11-17

### Changed

- **Main details numbers the characters**: a `#` column in the problem table,
  continued in the folded list of characters without problems, so the last
  number is the count shown. A number stays with its character when the table
  is sorted.
- **Alliance overview**: the Corporation column of the table keeps a minimum
  width of 14rem, so a long name no longer breaks over many lines.

## [0.0.28] - 2026-11-17

### Added

- **aa-charlink box *Corporation Audit (Sovereignty)***, with corptools and
  aa-charlink installed: CharLink's Corporation Audit plus the sovereignty
  scope `esi-structures.read_corporation.v1`, which CharLink's own box does
  not ask for.
- **Lists behind the Corporation page's tiles**: *Registered in Auth* opens
  every member with its main, those without a main first; *Character Audit*
  opens every character it rates with its failed checks, the failing ones
  first, then the members unknown to Auth, then the rest. Same access as the
  Corporation page.

### Changed

- **Director token missing** links to aa-charlink in every case and names the
  new box; before, a token lacking the sovereignty scope linked to *Add Token*
  in the corptools Corporation Audit. Without aa-charlink it still does.
- **Character Audit counts members without a main in Auth as failing**:
  corptools cannot audit them. The share of the Corporation tiles, the
  overview table and the cockpit drops where a member list was read
  (for example 0 of 283 instead of 0 of 4).

## [0.0.27] - 2026-11-16

### Added

- **Active in Mumble day by day**: the Mumble tile of the account page
  (*Main details*) shows the main's share with its days and opens a new page
  with every day of the window - today first, marked as not counted yet -
  and whether the main was in EVE and in Mumble; a day in EVE without Mumble
  is red. Without Mumble linked the page says so. Same access as the account
  page; *My account* is unchanged.

### Changed

- The Mumble tile of the account page leads to the main's days instead of the
  Corporation's Mumble list.

## [0.0.26] - 2026-11-16

### Added

- **Active in Mumble**: of the days a main played EVE, the share on which it
  was connected to Mumble too, over the last 30 whole days (setting *Mumble
  activity: days*). Shown below the linked share on the Mumble tile of the
  cockpit and of the Corporation page, per Corporation on the overview (tile
  row and table column) and per main as a column of the Mumble lists, with
  its days as tooltip. A tile shows the mean of its mains' shares. Only mains
  with Mumble linked are rated; shown, never a problem. The days come from
  the timestamps Alliance Auth's Mumble authenticator and corptools already
  store - no call to ESI or the Mumble server. Needs the Mumble service and
  corptools.

### Upgrade notes

- Migration 0010. Active in Mumble needs a new periodic task in `local.py`,
  see the README's *Installation*; without it the shares stay empty:

  ```python
  CELERYBEAT_SCHEDULE["eos_auth_monitor_record_activity"] = {
      "task": "eos_auth_monitor.tasks.record_activity",
      "schedule": crontab(minute="*/15"),
  }
  ```

- The app now keeps a record over time: per main and day, whether it played
  EVE and was in Mumble (see the README's *Data protection*).

## [0.0.25] - 2026-11-16

### Added

- The Corporation header says when the Corporation joined the configured
  Alliance, with the date and how long ago, after the number of characters.
  The rebuild reads it from the Corporation's public alliance history on ESI,
  without a token; when ESI does not answer, the header leaves it out and the
  rebuild goes on. Shown after the next rebuild.

## [0.0.24] - 2026-11-13

### Changed

- A rebuild fails when ESI does not answer (a server error, the error limit,
  no network) and keeps the last good overview. Before, the outage was stored
  as "no token could read it": the member lists, the unregistered members and
  the Directors only ESI names disappeared until the next run, and with them
  their *Director token missing* problems - also for the smart filter. A
  token that cannot read a Corporation (revoked, or a 4xx from ESI) is still
  skipped for the next one.
- On the Corporation page, the card of a main from another Corporation shows
  neither that account's service icons nor its Director crown to a viewer
  without `view_all`, who may not open the account either.

### Fixed

- The service list of a Corporation lists its own mains only. A main from
  another Corporation with an alt here had a row too, which the count above
  the list never included.
- Settings saved while a rebuild is running are built: the run starts over
  once with what was saved. Before, the second task was dropped and the page
  still said the overview was being rebuilt.
- With every required scope unticked in the settings, a character without a
  token no longer gets *Scopes missing* or *Director token missing* with an
  empty list.

## [0.0.23] - 2026-11-11

### Fixed

- The Alliance overview ranks Corporations by the number it shows: accounts
  with problems first, then the Corporation's own problems, then the name.
  The Problems column, the tiles and the table's first order counted every
  single problem before, so a Corporation showing 1 could rank above one
  showing 3.

## [0.0.22] - 2026-11-10

### Changed

- The main cards on the Corporation page are sorted by their border: red
  first (problems, eos-spy-network markers or GM transactions), then yellow
  (warnings alone). Within each colour the accounts with a Director of the
  main's Corporation (the crown) come first, then those with GM transactions,
  then the rest; within those most problems first, as before. A card with
  markers alone came after the warning cards before.

## [0.0.21] - 2026-11-10

### Added

- The main cards on the Corporation page show the account's eos-spy-network
  markers (a cyan tag per marker kind) and eos-tax GM transactions (a pink
  tag), for the viewers of those apps. Such a card has a red border, as for a
  problem, also for a main with markers or GM transactions alone, who leaves
  the *Without problems* list for it. Otherwise still display only: no
  problem count, order or dashboard changes.

## [0.0.20] - 2026-11-10

### Changed

- eos-spy-network markers get a colour of their own, Bootstrap's *info*
  (cyan): the marker badges on the account page and in the Corporation
  page's to-do list (yellow before, like a warning) and the spy counts in
  the overview's *Spies* column and on the spy tiles (red before, like a
  problem; now *info-emphasis*, readable in the light and the dark theme). A
  count of 0 stays green. Still display only.
- The Corporation header shows the Corporation's problems in red instead of
  yellow: they count as problems.

## [0.0.19] - 2026-11-09

### Added

- Setting *Scopes missing: a problem from* (default 5, migration 0009): a
  character lacking fewer Character Audit scopes gets a **warning** instead
  of a problem. Warnings show in the warning colour on the Corporation page
  (a yellow-bordered main card while the main has no problem, a to-do group
  *Scopes missing (warning)* with copy and CSV), on the account page, on
  *My account* and in the dashboard widgets (yellow border while nothing is
  worse). They count nowhere else: overview, cockpit, percentages, problem
  counts, sorting, the Character Audit list and the smart filter ignore them.
  *Director token missing* is unaffected.

### Changed

- With the default of 5, *Scopes missing* with one to four missing scopes is
  a warning after the update, no longer a problem; set the threshold to 1 to
  keep the old rating. A stored result from before the update keeps rating
  every missing scope a problem until the next rebuild.

## [0.0.18] - 2026-11-07

### Added

- A crown on the Corporation page's main cards (top right) and in its list of
  mains without problems when a character of the account - the main or any
  alt - is a Director of the main's Corporation; the tooltip names them. Also
  on the cards of mains from another Corporation. Directors are known only
  where the Corporation Audit or Structures checks run (the Director lists'
  data); display only, no problem.

## [0.0.17] - 2026-11-06

### Changed

- The *GM transactions* link on the account page opens eos-tax's
  *GM Transactions* page searched for the account's main name, in quotes so
  only that name matches (`?search=`; eos-tax versions without it ignore the
  parameter).

## [0.0.16] - 2026-11-06

### Added

- A *Spy network* cockpit tile on the overview for viewers with both
  `eos_spy_network.view_suspects` and `view_evidence`: the Alliance's
  characters with markers (the sum of the *Spies* column), linked to
  eos-spy-network's Corporations page. The Corporation page's spy tile now
  uses the same template.

## [0.0.15] - 2026-11-06

### Added

- **eos-tax GM transactions** for viewers who see eos-tax's *GM Transactions*
  tab (`eos_tax.admin_view` or `eos_tax.gm_bots_access`): a cockpit tile on
  the overview with the Alliance's characters booked against "GM X", a *GM*
  column in the overview table (count only, no link), a tile on the Corporation page
  (both tiles open eos-tax's GM Transactions page), a pink to-do entry
  naming the mains concerned, linked to their account pages (copy and CSV
  like the others), and a pink marker with a link to eos-tax beside each
  such character on the account page. Only characters still in a
  Corporation of the Alliance count, each in its own Corporation. Display
  only: no problem count, order, dashboard widget or smart filter changes,
  and *My account* never shows them.

### Changed

- The overview table's heads say "Corp" and "Char" instead of "Corporation"
  and "Character" (e.g. *Corp*, *Chars*, *Char Audit*), the whole name as
  tooltip, to keep the table narrow. The *Spy network* column is headed
  *Spies*.

## [0.0.14] - 2026-11-04

### Changed

- Internal clean-up without a visible change: one `Row` class for tile lines
  and statistic tiles (`Gauge` is gone), the cockpit's Connections tile reads
  its numbers from the service tiles (`Report.connections()` is gone), the
  unused `Account.characters_by_problems` removed, `charlink_url` set once
  for every page, a shorter `any_permission_required`, and one helper for the
  missing-scopes rule of *Scopes missing* and *Director token missing*.

## [0.0.13] - 2026-11-04

### Changed

- The names in the *Spy network* to-do groups of a Corporation page link to the
  account page of their main, like the names in the other groups.

## [0.0.12] - 2026-11-04

### Added

- eos-spy-network's markers, for viewers holding both of its view
  permissions (`view_suspects` and `view_evidence`) and only where
  eos-spy-network 0.0.10 or newer is installed: a column *Spy network* in the
  overview table with the number of characters with markers per Corporation;
  on the Corporation page a tile with that number, opening the Corporation in
  eos-spy-network, and a to-do entry per marker with the characters (copy and
  CSV buttons as for the other entries); on the account page each character's
  markers beside its problems. Each character counts in the Corporation it is
  in. The markers are only shown: they change no problem count, order,
  colour, dashboard widget or smart filter, and *My account* never shows them.
  An older eos-spy-network, without its read API, is left alone: nothing of
  it shows, and the pages keep working.

## [0.0.11] - 2026-10-09

### Added

- The cockpit tile *Members registered* opens a list of the rest: every
  member of the Alliance without a main in Auth - not registered, or on an
  account without a main - where the member list could be read, sortable,
  with their Corporation and which of the two it is (after the next rebuild;
  a stored result from before does not say).
- The lists (service, audit, Director, unknown characters, the account's
  characters) are split into pages of 100 rows; the page size can be changed
  (25 to 500). A list of 25 rows or fewer shows no paging. The overview's
  table of Corporations keeps its own filter and stays on one page.

### Changed

- The service shares (cockpit, Corporation tiles and table, Corporation page)
  count the mains only: a member unknown to Auth no longer counts as a main
  that linked nothing. Discord reads, for example, *12 of 40* instead of
  *12 of 55*; the unknown members are what *Members registered* lacks.
- The Alliance overview shows its Corporations as a table by default; the
  tiles are one click away, and a browser that chose them before keeps them.

## [0.0.10] - 2026-09-30

### Changed

- *My account* shows an unlinked QQ or Telegram tile in grey instead of red:
  nobody has to use them. Discord and Mumble stay red, and the account page
  seen by a CEO or the Alliance's leadership keeps every service red.

## [0.0.9] - 2026-09-30

### Changed

- *Director token missing* sends the Director to *Add Token* in the corptools
  Corporation Audit, with every box ticked, where the token lacks
  `esi-structures.read_corporation.v1`: aa-charlink asks for corptools' fixed
  list of Corporation scopes, which leaves it out. Other missing scopes keep
  the link to aa-charlink; the to-do list on the Corporation page follows the
  same rule.
- Both dashboard widgets have a green border when nothing is wrong, and keep
  the red one otherwise; before, a widget without problems had none.

### Fixed

- Without aa-charlink, the link of *Director token missing* is labelled
  *corptools - Corporation Audit*, the page it opens, instead of *Character
  Audit*.

## [0.0.8] - 2026-09-30

### Added

- *Notice to members* on the settings page: a text shown as an info box on
  *My account* and *My Corporation*; while it is empty no box is shown.
  Saving only a changed notice starts no rebuild. Migration 0008.

### Changed

- The two dashboard widgets are named *My account* and *My Corporation*
  instead of both *Auth Monitor*.
- A list of missing scopes (*Scopes missing*, *Director token missing*) names
  the first two and how many more; the whole list is the tooltip.

## [0.0.7] - 2026-09-30

### Added

- On the account page and on *My account* each character's name links to its
  corptools Character Audit.
- Smart filter for allianceauth-securegroups, *Smart Filter: Auth Monitor
  character problems*: passes an account none of whose characters has a
  problem, or with *Reversed logic* one that has; the audit names the failed
  checks. It reads the last result: an account outside the overview fails
  either way, and so does everyone before the first result is stored.
  Created in the Django admin; migration 0007 adds its table.

### Changed

- Discord, QQ and Telegram are voluntary: on the overview's Corporation tiles
  and in its table their share is shown in grey instead of green, yellow or
  red. Mumble keeps its colours, and so do the cockpit, the Corporation page
  and the account page. None of the services ever counted as a problem.
- The Corporation's own problems in the header of the Corporation pages and
  the account page link to aa-charlink where it is installed, with a hint
  saying which box a Director or Station Manager ticks, instead of to
  corptools or aa-structures. *Structure owner inactive* keeps its hint
  without a link: an admin switches the owner on in aa-structures.
- On the Corporation page *Registered in Auth*, *Character Audit*,
  *Corporation Audit* and *Structures* are tiles with their percentage, before
  the service tiles, instead of lines in the header. A Corporation-level tile
  names the failed checks below its percentage.

## [0.0.6] - 2026-09-30

### Added

- Lists behind the audit tiles of the cockpit: *Character Audit* shows every
  main of the Alliance with a tag per failed character check; *Corporation
  Audit* and *Structures* show every Director of the Alliance's Corporations
  with its main and whether it has a Corporation-audit token or fetches data
  for the aa-structures owner, those without first. Directors unknown to
  Auth are tagged *not in Auth*. The lists appear after the next rebuild.

- *My account* asks whether one of the member's characters is missing and
  links to aa-charlink, or to Alliance Auth's *Add Character* without it.

### Changed

- *My account* speaks to the member throughout: the hints, the line when
  nothing is wrong and the count of characters left out (German with *du*),
  also without aa-charlink.
- A character counts in the Corporation of the Alliance it is in, not in its
  main's: an alt in another Corporation of the Alliance turns that
  Corporation's tile and page red, shows there as a card with "Main in ..."
  and puts its main into that page's to-do list. A character in a
  Corporation outside the overview still counts with its main. The account
  page and the Alliance-wide lists keep the whole account. On the
  Corporation page, a CEO sees such a main without a link to its account.
- With aa-charlink installed, the to-do list of the Corporation page says
  what to do in aa-charlink instead of naming the corptools pages.
- The Character Audit, Corporation Audit and Structures tiles of the cockpit
  open these lists instead of corptools and aa-structures.
- With *Fetch data from ESI* on, the Director roles are also read when the
  Director check is off but a Director list needs them, and *No Director
  token* marks a Corporation in that case too.

- With aa-charlink installed, the problems of the characters on the account
  page link to aa-charlink as well, like on *My account*. The hints on both
  pages say what to do there - which app to tick before logging in with the
  character - instead of naming the corptools pages. The Corporation's own
  problems in the header, the Corporation page and every page without
  aa-charlink keep the link to the app of the check.

## [0.0.5] - 2026-09-29

### Added

- With *Only characters in the Alliance* on, the account page and *My
  account* say how many characters of the account are outside the Alliance
  and neither shown nor checked there. A snapshot built before this release
  shows no such line until it is rebuilt.

### Changed

- The problems on *My account* link to aa-charlink, where members add a
  character to every app at once; without aa-charlink they keep the link to
  the app of the check. Every other page keeps linking to that app.

### Fixed

- *Director token missing* flagged a main whose alt is a Director of a
  Corporation outside the Alliance. Only Directors in the Alliance count
  now, whatever *Only characters in the Alliance* says, and the roles are
  no longer asked for Corporations outside the Alliance - which also spares
  those ESI calls.

## [0.0.4] - 2026-09-29

### Added

- Setting *Only characters in the Alliance* (off by default): with it on,
  the characters of an account outside the Alliance are left out of every
  check, page and count, and their Corporations are no longer asked for
  Director roles. Migration `0006`.

## [0.0.3] - 2026-09-29

### Added

- The app navbar has a tab per view, from the narrowest to the widest:
  *My account* (`view_own`), *My Corporation* (the Corporation of the own
  main, for `basic_access` and `view_all`), *Alliance overview* (`view_all`),
  then *Settings*. A Corporation page marks *My Corporation* only for the own
  Corporation; any other one belongs to the Alliance overview.
- Two widgets on Alliance Auth's dashboard, at the same place as eos-invoices'
  (order 4): the own account in short - each failed check with the number of
  characters, the linked services - with a link to *My account*
  (`view_own`), and the own main's Corporation in short - its own problems,
  each to-do group with the number of mains, the members not registered in
  Auth - with a link to the Corporation page (`basic_access`). Both stay
  hidden when the snapshot has nothing about the viewer.
- CSV export of the to-do list on the Corporation page: a button beside each
  *Copy names* for that group (one name per line) and one for the whole list
  (problem and name per line). Excel opens the file as UTF-8, and a name that
  a spreadsheet would run as a formula is written as text.

### Changed

- The service tiles of *My account* open Alliance Auth's services page, where
  a member links the service.
- The navbar tab *Overview* is called *Alliance overview* and comes after
  *My account* and *My Corporation*.

## [0.0.2] - 2026-09-29

### Added

- The page header names the page under the app's name: Corporation overview,
  Corporation details, Main details, the settings; a service list is named
  after its service (Discord, Mumble, QQ, Telegram).
- The overview shows the Corporations as tiles or as a sortable table, one
  line per Corporation; the browser remembers the choice.
- A switch above the overview shows only the Corporations with problems.
- Each Corporation tile shows the number of accounts with problems, and the
  Corporation's own problems beside it.
- The Corporation page starts with a to-do list: per failed check the mains
  it concerns and what they have to do, and the members not registered in
  Auth. A button per group copies the names for an EVE mail.
- Every check has a hint what to do about it, with a link to the app where it
  is done, on the account page and for the Corporation's own problems.
- Permission `view_own` and the page *My account*: a member sees their own
  account - characters, problems, what to do - and nothing about others.
- Saving the settings or *Rebuild now* while the task queue is unreachable
  says so instead of failing with an error page; the progress bar is not left
  waiting.

### Changed

- On the Corporation page only the mains with problems get a card; the
  others, and the members not registered in Auth, are a compact list.
- The account page lists the characters with problems; those without are
  folded away below it.
- *No Director token* is a small info mark with a tooltip beside the name
  instead of a badge.
- Alliance Auth 5.1.4 is the minimum: migration 0002 needs `eveonline` 0025,
  which 5.0.0 to 5.1.3 lack.
- The README describes what the ESI calls use and cost, what `basic_access`
  reveals, installing a tag, and a complete uninstall.

### Removed

- The smart filter for allianceauth-securegroups. Without a result every
  account failed it, and a smart group would have removed all its members.
  Migration 0005 drops its table: remove the filter from every smart group and
  delete it before upgrading.

- The cockpit tiles Character Audit complete and Corporation Audit working
  link to corptools, Structures working to aa-structures, instead of Auth's
  services page. A tile whose app is not installed has no link.
- The version stands in brackets beside the app's name.
- The service list of a Corporation shows one row per main, as a service
  links an account and not each character, and no longer shows problems.
- Every table column is left-aligned; DataTables put the service and
  problem columns to the right.

### Fixed

- The Members registered tile of the cockpit linked to the list of the
  service tile before it.

## [0.0.1] - 2026-09-29

### Added

- Project skeleton: package metadata (flit), the `testauth` test project.
- Permissions `basic_access` (own Corporation), `view_all` (whole Alliance)
  and `manage_settings` (settings page), and a menu entry "Auth Monitor" for
  anyone holding one of them.
- Overview with a cockpit of percentages - linked Discord, Mumble, QQ and
  Telegram per main, members registered in Auth, complete Character Audits,
  working Corporation Audits and structure owners - a tile with the number
  of connections per service, and one tile per Corporation listing each app
  with its share of complete entries.
- Corporation page with every member reduced to mains: the Corporation's
  mains as tiles with keywords for their problems, members whose main is in
  another Corporation, and members not registered in Auth.
- Member lists of the Corporations read from ESI with tokens corptools
  already holds - the app's only ESI call; can be switched off.
- Account page with every character and the details of each problem.
- Service lists per Corporation, with problem characters marked, and per
  Alliance. All tables are sortable.
- Checks from corptools (Character Audit missing, scopes missing, audit
  inactive; Corporation Audit missing, token missing, data stale) and
  aa-structures (no owner, owner inactive, no owner character, sync failing).
- Settings page: Alliance as a searchable dropdown, the limit for stale
  Corporation data, a switch per check grouped by app and a switch per
  service, and which corptools sections and scopes the checks count.
- Periodic task `eos_auth_monitor.tasks.update_snapshot` that builds the
  overview, also started after saving the settings and by "Rebuild now",
  with a progress bar while it runs.
- Smart filter for allianceauth-securegroups: does an account have problems?
- Translations into German, Russian and Simplified Chinese (machine-generated),
  kept in `tools/glossary.py` and written into the catalogues by
  `tools/translate.py`. EVE jargon (Corporation, Alliance, Character, Main)
  stays English.
- Number of characters per Corporation on the overview and on the Corporation
  page, from the member count Auth stores (no token needed); the member list
  wins where it could be read.
- The roles of a Corporation are read from ESI with a Director's token
  (`GET /corporations/{id}/roles`), so the Director check also finds
  Directors corptools never read the roles of. Runs with the member lists
  switch.
- Check "Director token missing" (corptools Character Audit group): a
  character that is a Director of its Corporation and has no token with all
  scopes of the Corporation audit. It shows as a keyword on the main's tile
  and as a problem of the character. Switchable like the other checks.
- Filter above the Corporation tiles of the overview, by name or ticker.
- Statistic tiles for the linked services (Discord, Mumble, QQ, Telegram) on
  the Corporation page: the share of the Corporation's mains that linked
  each one, linking to the Corporation's service list. They replace the
  service buttons in the header of that page (the other Corporation pages keep
  the buttons). The overview had them for the whole Alliance already; both use
  the same tile now.
- Corporations where no Director's token could read the roles are marked
  "No Director token" on the overview tile and on the Corporation page: the
  check *Director token missing* cannot see their Directors. It is a marker,
  not a problem, and does not count in the percentages.
- Footer with the cost of the last rebuild for holders of `view_all` or
  `manage_settings`: duration and time per step, database queries with their
  time, Corporations, accounts and characters read, member lists read, size
  of the stored result. The figures are kept inside the snapshot; snapshots
  from before show no footer until the next run.

### Changed

- The cockpit tiles Character Audit, Corporation Audit and Structures link to
  Alliance Auth's services page.
- The settings switch *Fetch member lists from ESI* is now called *Fetch data
  from ESI*, as it also covers the roles call (migration 0004, help text only).
- The cockpit's and the Corporation tiles' service shares count members Auth
  does not know as mains that linked nothing (before: only the registered
  mains, so 0 of 1 for a Corporation of 279 members).
- Corporation tiles, mains, characters and the service lists are ordered by
  the number of problems, most first, then by name (before: by name, on the
  Corporation page problem accounts first).
- The account page shows one tile per service for the main, green when the
  account linked it and red when not, linking to the Corporation's list of
  that service; the header's service buttons and the badges are gone there.
- Members not registered in Auth are listed on the Corporation page as cards
  like the mains, each marked "Not registered in Auth", instead of a table.
- The build backend is hatchling instead of flit, so the wheel no longer
  contains `eos_auth_monitor/tests`; the sdist holds the package, the
  README, the LICENSE and the CHANGELOG only.
