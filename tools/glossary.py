"""Translations of every eos_auth_monitor message: (de, ru, zh_Hans).

The German, Russian and Simplified Chinese translations are machine-generated and may be inaccurate.
Checked for sense, not by a native speaker - a correction goes here.

The source of truth for the catalogues - tools/translate.py writes these into
the .po files and refuses to run while a message is missing here. Add a new
message here, never in a .po file: the next run would overwrite a hand edit.

EVE jargon stays English in every language: Corporation, Alliance, Main,
Character, ISK. A term Alliance Auth translates itself (Alliance, Corporation)
needs the "EVE jargon" context in the code as well, or AA's catalogue wins
and the English never shows.

A short word Alliance Auth translates differently ("Open", "Name", "Overview")
needs the "eos-auth-monitor" context in the code; the translation test in
tests/test_translations.py names every such clash.

Plural forms: de 2, ru 3, zh_Hans 1.
"""

LANGUAGES = ("de", "ru", "zh_Hans")

PLURAL_FORMS = {
    "de": "nplurals=2; plural=(n != 1);",
    "ru": "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);",
    "zh_Hans": "nplurals=1; plural=0;",
}

TRANSLATIONS = {
    "Auth Monitor": ("Auth Monitor", "Auth Monitor", "Auth Monitor"),
    "corptools - Character Audit": (
        "corptools - Character-Audit",
        "corptools - аудит Character",
        "corptools - Character 审计",
    ),
    "corptools - Corporation Audit": (
        "corptools - Corporation-Audit",
        "corptools - аудит Corporation",
        "corptools - Corporation 审计",
    ),
    "aa-structures": ("aa-structures", "aa-structures", "aa-structures"),
    "Audit missing": ("Audit fehlt", "Аудит отсутствует", "缺少审计"),
    "The character has no corptools Character Audit.": (
        "Der Character hat kein corptools-Character-Audit.",
        "У Character нет аудита Character в corptools.",
        "该 Character 没有 corptools Character 审计。",
    ),
    "Scopes missing": ("Scopes fehlen", "Не хватает скоупов", "缺少 Scope"),
    "None of the character's tokens carries all scopes corptools asks for.": (
        "Keiner der Tokens des Characters trägt alle Scopes, die corptools verlangt.",
        "Ни один из токенов Character не содержит все скоупы, которые требует corptools.",
        "该 Character 的令牌中没有一个包含 corptools 所需的全部 Scope。",
    ),
    "Audit inactive": ("Audit inaktiv", "Аудит неактивен", "审计未激活"),
    "corptools marks the audit inactive: a section has not updated for too long.": (
        "corptools markiert das Audit als inaktiv: Ein Abschnitt wurde zu lange nicht aktualisiert.",
        "corptools считает аудит неактивным: один из разделов слишком долго не обновлялся.",
        "corptools 将该审计标记为未激活：某个部分太久没有更新。",
    ),
    "Director token missing": ("Director-Token fehlt", "Нет токена Director", "缺少 Director 令牌"),
    "No Director token": ("Kein Director-Token", "Токен Director отсутствует", "无 Director 令牌"),
    "No Director of this Corporation has a token that can read its roles, so Directors without a token go unseen here.": (
        "Kein Director dieser Corporation hat einen Token, der ihre Rollen lesen kann; Director ohne Token bleiben hier unsichtbar.",
        "Ни у одного Director этой Corporation нет токена, способного читать её роли, поэтому Director без токена здесь остаются незамеченными.",
        "该 Corporation 没有任何 Director 的令牌能够读取其角色，因此这里无法发现没有令牌的 Director。",
    ),
    "The character is a Director of its Corporation, but none of its tokens carries all scopes corptools needs for the Corporation audit.": (
        "Der Character ist Director seiner Corporation, aber keiner seiner Tokens trägt alle Scopes, die corptools für das Corporation-Audit braucht.",
        "Character — Director своей Corporation, но ни один из его токенов не содержит все скоупы, нужные corptools для аудита Corporation.",
        "该 Character 是其 Corporation 的 Director，但其令牌中没有一个包含 corptools 进行 Corporation 审计所需的全部 Scope。",
    ),
    "Corporation audit missing": (
        "Corporation-Audit fehlt",
        "Аудит Corporation отсутствует",
        "缺少 Corporation 审计",
    ),
    "The Corporation has no corptools Corporation Audit.": (
        "Die Corporation hat kein corptools-Corporation-Audit.",
        "У Corporation нет аудита Corporation в corptools.",
        "该 Corporation 没有 corptools Corporation 审计。",
    ),
    "Corporation token missing": (
        "Corporation-Token fehlt",
        "Нет токена Corporation",
        "缺少 Corporation 令牌",
    ),
    "No character of the Corporation has a token with the scopes the Corporation audit needs.": (
        "Kein Character der Corporation hat einen Token mit den Scopes, die das Corporation-Audit braucht.",
        "Ни у одного Character из Corporation нет токена со скоупами, нужными для аудита Corporation.",
        "该 Corporation 没有任何 Character 拥有 Corporation 审计所需 Scope 的令牌。",
    ),
    "Corporation data stale": (
        "Corporation-Daten veraltet",
        "Данные Corporation устарели",
        "Corporation 数据已过期",
    ),
    "A section of the Corporation audit has not updated within the limit.": (
        "Ein Abschnitt des Corporation-Audits wurde nicht innerhalb der Frist aktualisiert.",
        "Один из разделов аудита Corporation не обновлялся в пределах установленного срока.",
        "Corporation 审计的某个部分未在期限内更新。",
    ),
    "No structure owner": ("Kein Structure-Owner", "Нет владельца структур", "没有建筑所有者"),
    "The Corporation is not set up as an owner in aa-structures.": (
        "Die Corporation ist in aa-structures nicht als Owner eingerichtet.",
        "Corporation не настроена как владелец в aa-structures.",
        "该 Corporation 未在 aa-structures 中设置为所有者。",
    ),
    "Structure owner inactive": (
        "Structure-Owner inaktiv",
        "Владелец структур неактивен",
        "建筑所有者未启用",
    ),
    "The aa-structures owner of the Corporation is switched off.": (
        "Der aa-structures-Owner der Corporation ist ausgeschaltet.",
        "Владелец aa-structures для Corporation отключён.",
        "该 Corporation 的 aa-structures 所有者已被关闭。",
    ),
    "No structure owner character": (
        "Kein Structure-Owner-Character",
        "Нет Character владельца структур",
        "没有建筑所有者 Character",
    ),
    "The aa-structures owner has no enabled character left to fetch data with.": (
        "Dem aa-structures-Owner ist kein aktivierter Character mehr geblieben, mit dem Daten abgerufen werden können.",
        "У владельца aa-structures не осталось включённого Character для получения данных.",
        "该 aa-structures 所有者没有剩余的已启用 Character 可用于获取数据。",
    ),
    "Structure sync failing": (
        "Structure-Sync schlägt fehl",
        "Синхронизация структур не удаётся",
        "建筑同步失败",
    ),
    "aa-structures reports a sync that is not up to date.": (
        "aa-structures meldet einen Sync, der nicht aktuell ist.",
        "aa-structures сообщает о синхронизации, которая не актуальна.",
        "aa-structures 报告有同步未保持最新。",
    ),
    "Discord": ("Discord", "Discord", "Discord"),
    "Mumble": ("Mumble", "Mumble", "Mumble"),
    "QQ": ("QQ", "QQ", "QQ"),
    "Telegram": ("Telegram", "Telegram", "Telegram"),
    "Character Audit: sections that count": (
        "Character-Audit: Abschnitte, die zählen",
        "Аудит Character: учитываемые разделы",
        "Character 审计：计入的部分",
    ),
    "A character is inactive when one of these has not updated within corptools' limit.": (
        "Ein Character gilt als inaktiv, wenn einer davon nicht innerhalb der corptools-Frist aktualisiert wurde.",
        "Character считается неактивным, если один из них не обновлялся в пределах срока corptools.",
        "如果其中任何一项未在 corptools 的期限内更新，Character 即被视为未激活。",
    ),
    "Character Audit: required scopes": (
        "Character-Audit: benötigte Scopes",
        "Аудит Character: необходимые скоупы",
        "Character 审计：所需 Scope",
    ),
    "A character's token must carry all of these.": (
        "Der Token eines Characters muss alle diese tragen.",
        "Токен Character должен содержать все из них.",
        "Character 的令牌必须包含以下全部内容。",
    ),
    "Corporation Audit: sections that count": (
        "Corporation-Audit: Abschnitte, die zählen",
        "Аудит Corporation: учитываемые разделы",
        "Corporation 审计：计入的部分",
    ),
    "A Corporation's data is stale when one of these has not updated within the limit above.": (
        "Die Daten einer Corporation gelten als veraltet, wenn einer davon nicht innerhalb der obigen Frist aktualisiert wurde.",
        "Данные Corporation считаются устаревшими, если один из них не обновлялся в пределах указанного выше срока.",
        "如果其中任何一项未在上述期限内更新，Corporation 的数据即被视为已过期。",
    ),
    "Corporation Audit: required scopes": (
        "Corporation-Audit: benötigte Scopes",
        "Аудит Corporation: необходимые скоупы",
        "Corporation 审计：所需 Scope",
    ),
    "One token of a Corporation member must carry all of these.": (
        "Ein Token eines Corporation-Mitglieds muss alle diese tragen.",
        "Один токен участника Corporation должен содержать все из них.",
        "Corporation 成员的某一个令牌必须包含以下全部内容。",
    ),
    "Alliance": ("Alliance", "Alliance", "Alliance"),
    "The Alliance whose accounts and Corporations are monitored.": (
        "Die Alliance, deren Accounts und Corporations überwacht werden.",
        "Alliance, чьи аккаунты и Corporation отслеживаются.",
        "被监控其账号和 Corporation 的 Alliance。",
    ),
    "Stale after (days)": ("Veraltet nach (Tagen)", "Устаревает через (дней)", "过期天数"),
    "Days after which a section of the corptools Corporation audit counts as stale. Empty: the same limit corptools uses for characters.": (
        "Tage, nach denen ein Abschnitt des corptools-Corporation-Audits als veraltet gilt. Leer: dieselbe Frist, die corptools für Characters verwendet.",
        "Через сколько дней раздел аудита Corporation в corptools считается устаревшим. Пусто: тот же срок, что corptools использует для Character.",
        "corptools Corporation 审计的某个部分在多少天后被视为过期。留空：使用 corptools 对 Character 采用的同一期限。",
    ),
    "Scopes missing: a problem from": (
        "Scopes fehlen: ein Problem ab",
        "Не хватает скоупов: проблема начиная с",
        "缺少 Scope：从此数量起视为问题",
    ),
    "A character lacking at least this many Character Audit scopes is a problem. Fewer is only a warning: shown, but no problem on the overview. 1: every missing scope is a problem.": (
        "Fehlen einem Character mindestens so viele Scopes des Character-Audits, ist das ein Problem. Weniger ist nur eine Warnung: angezeigt, aber kein Problem in der Übersicht. 1: jeder fehlende Scope ist ein Problem.",
        "Если у Character не хватает хотя бы стольких скоупов аудита Character, это проблема. Меньше - только предупреждение: оно показывается, но в обзоре проблемой не считается. 1: каждый недостающий скоуп - проблема.",
        "Character 缺少的 Character 审计 Scope 达到此数量即为问题。少于此数量只是警告：会显示，但在概览中不算问题。1：每个缺少的 Scope 都是问题。",
    ),
    "Fetch data from ESI": (
        "Daten von ESI abrufen",
        "Получать данные из ESI",
        "从 ESI 获取数据",
    ),
    "Reads each Corporation's member list and Director roles with tokens corptools already has, to show members that are not registered in Auth and Directors without a token.": (
        "Liest die Mitgliederliste und die Director-Rollen jeder Corporation mit Tokens, die corptools bereits hat, um Mitglieder zu zeigen, die nicht in Auth registriert sind, und Director ohne Token.",
        "Читает список участников и роли Director каждой Corporation с помощью токенов, которые уже есть у corptools, чтобы показать участников, не зарегистрированных в Auth, и Director без токена.",
        "使用 corptools 已有的令牌读取每个 Corporation 的成员列表和 Director 角色，以显示未在 Auth 中注册的成员和没有令牌的 Director。",
    ),
    "Only characters in the Alliance": (
        "Nur Characters in der Alliance",
        "Только Character в Alliance",
        "仅限 Alliance 中的 Character",
    ),
    "In the Alliance since": ("In der Alliance seit", "В Alliance с", "加入 Alliance 时间"),
    "Active in Mumble": ("Aktiv im Mumble", "Активен в Mumble", "Mumble 活跃度"),
    "Mumble activity: from": ("Mumble-Aktivität: ab", "Активность в Mumble: с", "Mumble 活跃度：起始"),
    "Active in Mumble counts no day before this date. Empty: no limit.": (
        "Active in Mumble zählt keinen Tag vor diesem Datum. Leer: keine Grenze.",
        "Active in Mumble не учитывает дни до этой даты. Пусто: без ограничения.",
        "Active in Mumble 不统计此日期之前的任何一天。留空：不限制。",
    ),
    "Mumble activity: days": ("Mumble-Aktivität: Tage", "Активность в Mumble: дней", "Mumble 活跃度：天数"),
    "Active in Mumble compares, over this many past days, the days a main played EVE with the days it was also connected to Mumble. Older days are deleted.": (
        "Aktiv im Mumble vergleicht über so viele vergangene Tage die Tage, an denen ein Main EVE gespielt hat, mit den Tagen, an denen er zusätzlich im Mumble verbunden war. Ältere Tage werden gelöscht.",
        "Активен в Mumble сравнивает за указанное число прошедших дней дни, когда Main играл в EVE, с днями, когда он при этом был подключён к Mumble. Более старые дни удаляются.",
        "Mumble 活跃度在过去这些天内，比较 Main 玩 EVE 的天数与同时连接 Mumble 的天数。更早的天数会被删除。",
    ),
    "Day": ("Tag", "День", "日期"),
    "today": ("heute", "сегодня", "今天"),
    "Today is not over yet and does not count in the share.": (
        "Der heutige Tag ist noch nicht vorbei und zählt noch nicht zum Anteil.",
        "Сегодняшний день ещё не закончился и пока не учитывается в доле.",
        "今天尚未结束，暂不计入比例。",
    ),
    "yes": ("ja", "да", "是"),
    "no": ("nein", "нет", "否"),
    "Mumble is not linked: without it, no day is noted.": (
        "Mumble ist nicht verknüpft: ohne Verknüpfung wird kein Tag erfasst.",
        "Mumble не привязан: без привязки дни не записываются.",
        "未关联 Mumble：不关联就不会记录任何一天。",
    ),
    "Checks, shows and counts only the characters of an account that are in the Alliance; alts elsewhere are left out.": (
        "Prüft, zeigt und zählt nur die Characters eines Accounts, die in der Alliance sind; Alts anderswo werden weggelassen.",
        "Проверяет, показывает и считает только тех Character аккаунта, которые состоят в Alliance; альты в других местах не учитываются.",
        "只检查、显示和统计账号中属于该 Alliance 的 Character；其他地方的小号不计入。",
    ),
    "Configuration": ("Konfiguration", "Конфигурация", "配置"),
    "Corporation Audit": ("Corporation-Audit", "Аудит Corporation", "Corporation 审计"),
    "Structures": ("Structures", "Структуры", "建筑"),
    "Reading accounts": ("Accounts werden gelesen", "Чтение аккаунтов", "正在读取账号"),
    "Checking characters": ("Characters werden geprüft", "Проверка Character", "正在检查 Character"),
    "Checking Corporations": ("Corporations werden geprüft", "Проверка Corporation", "正在检查 Corporation"),
    "Reading member lists": ("Mitgliederlisten werden gelesen", "Чтение списков участников", "正在读取成员列表"),
    "Reading services": ("Dienste werden gelesen", "Чтение сервисов", "正在读取服务"),
    "Saving": ("Speichern", "Сохранение", "正在保存"),
    "never updated": ("nie aktualisiert", "ни разу не обновлялось", "从未更新"),
    "Registered in Auth": ("In Auth registriert", "Зарегистрированы в Auth", "已在 Auth 注册"),
    "Character Audit": ("Character-Audit", "Аудит Character", "Character 审计"),
    "Members registered": ("Mitglieder registriert", "Участники зарегистрированы", "已注册成员"),
    "Character Audit complete": (
        "Character-Audit vollständig",
        "Аудит Character завершён",
        "Character 审计完整",
    ),
    "%(app)s working": ("%(app)s funktioniert", "%(app)s работает", "%(app)s 正常运行"),
    "No problems": ("Keine Probleme", "Проблем нет", "没有问题"),
    "linked": ("verknüpft", "привязано", "已关联"),
    "not linked": ("nicht verknüpft", "не привязано", "未关联"),
    "Character": ("Character", "Character", "Character"),
    "Corporation": ("Corporation", "Corporation", "Corporation"),
    "Problems": ("Probleme", "Проблемы", "问题"),
    "Warnings": ("Warnungen", "Предупреждения", "警告"),
    "%(check)s (warning)": ("%(check)s (Warnung)", "%(check)s (предупреждение)", "%(check)s（警告）"),
    "Settings": ("Einstellungen", "Настройки", "设置"),
    "This Corporation is not part of the overview.": (
        "Diese Corporation gehört nicht zur Übersicht.",
        "Эта Corporation не входит в обзор.",
        "此 Corporation 不在概览中。",
    ),
    "Mains of this Corporation": (
        "Mains dieser Corporation",
        "Main этой Corporation",
        "此 Corporation 的 Main",
    ),
    "No main of this Corporation is registered in Auth.": (
        "Kein Main dieser Corporation ist in Auth registriert.",
        "Ни один Main этой Corporation не зарегистрирован в Auth.",
        "此 Corporation 没有任何 Main 在 Auth 中注册。",
    ),
    "Alts of mains in other Corporations": (
        "Alts von Mains anderer Corporations",
        "Альты Main из других Corporation",
        "其他 Corporation 的 Main 的小号",
    ),
    "The member list of this Corporation could not be read: no member has a token with the membership scope.": (
        "Die Mitgliederliste dieser Corporation konnte nicht gelesen werden: Kein Mitglied hat einen Token mit dem Membership-Scope.",
        "Не удалось прочитать список участников этой Corporation: ни у одного участника нет токена со скоупом членства.",
        "无法读取此 Corporation 的成员列表：没有任何成员拥有带成员资格 Scope 的令牌。",
    ),
    "Not registered in Auth": (
        "Nicht in Auth registriert",
        "Не зарегистрированы в Auth",
        "未在 Auth 注册",
    ),
    "Main": ("Main", "Main", "Main"),
    "Cockpit": ("Cockpit", "Панель", "仪表盘"),
    "Connections": ("Verbindungen", "Подключения", "连接"),
    "Corporations": ("Corporations", "Corporation", "Corporation"),
    "Filter Corporations ...": (
        "Corporations filtern ...",
        "Фильтр Corporation ...",
        "筛选 Corporation ...",
    ),
    "Filter Corporations": ("Corporations filtern", "Фильтр Corporation", "筛选 Corporation"),
    "Mains": ("Mains", "Main", "Main"),
    "Characters": ("Characters", "Character", "Character"),
    "No Corporation of the Alliance is known to Auth.": (
        "Auth kennt keine Corporation der Alliance.",
        "Auth не знает ни одной Corporation этой Alliance.",
        "Auth 中没有该 Alliance 的任何 Corporation。",
    ),
    "No Corporation matches the filter.": (
        "Keine Corporation passt zum Filter.",
        "Ни одна Corporation не соответствует фильтру.",
        "没有 Corporation 符合筛选条件。",
    ),
    "Accounts with problems": ("Accounts mit Problemen", "Аккаунты с проблемами", "有问题的账号"),
    "%(part)s of %(total)s": ("%(part)s von %(total)s", "%(part)s из %(total)s", "%(part)s / %(total)s"),
    "Last rebuild %(seconds)s s, %(queries)s queries (%(query_seconds)s s)": (
        "Letzter Neuaufbau %(seconds)s s, %(queries)s Abfragen (%(query_seconds)s s)",
        "Последняя пересборка %(seconds)s с, запросов: %(queries)s (%(query_seconds)s с)",
        "上次重建 %(seconds)s 秒，%(queries)s 次查询（%(query_seconds)s 秒）",
    ),
    "%(corporations)s Corporations, %(accounts)s accounts, %(characters)s characters": (
        "%(corporations)s Corporations, %(accounts)s Accounts, %(characters)s Characters",
        "Corporation: %(corporations)s, аккаунтов: %(accounts)s, Character: %(characters)s",
        "%(corporations)s 个 Corporation，%(accounts)s 个账号，%(characters)s 个 Character",
    ),
    "member lists %(lists)s/%(corporations)s": (
        "Mitgliederlisten %(lists)s/%(corporations)s",
        "списки участников %(lists)s/%(corporations)s",
        "成员列表 %(lists)s/%(corporations)s",
    ),
    "%(kilobytes)s KB stored": (
        "%(kilobytes)s KB gespeichert",
        "сохранено %(kilobytes)s КБ",
        "已存储 %(kilobytes)s KB",
    ),
    "No Alliance is chosen yet, so there is nothing to monitor.": (
        "Es ist noch keine Alliance gewählt, daher gibt es nichts zu überwachen.",
        "Alliance ещё не выбрана, поэтому отслеживать нечего.",
        "尚未选择 Alliance，因此没有可监控的内容。",
    ),
    "Choose one in the settings.": (
        "In den Einstellungen eine wählen.",
        "Выберите её в настройках.",
        "请在设置中选择。",
    ),
    "The overview has not been built yet. It is built by a periodic task; the first run can take a few minutes.": (
        "Die Übersicht wurde noch nicht aufgebaut. Sie wird von einer periodischen Aufgabe aufgebaut; der erste Lauf kann einige Minuten dauern.",
        "Обзор ещё не построен. Его строит периодическая задача; первый запуск может занять несколько минут.",
        "概览尚未生成。它由定时任务生成，首次运行可能需要几分钟。",
    ),
    "The Alliance was changed. This is still the overview of the previous one until the rebuild has finished.": (
        "Die Alliance wurde geändert. Bis der Neuaufbau fertig ist, ist dies noch die Übersicht der vorherigen.",
        "Alliance была изменена. Пока пересборка не завершена, это всё ещё обзор прежней Alliance.",
        "Alliance 已更改。在重建完成之前，这仍是之前那个 Alliance 的概览。",
    ),
    "Data as of %(since)s ago": (
        "Daten von vor %(since)s",
        "Данные обновлены %(since)s назад",
        "数据更新于 %(since)s 前",
    ),
    "Rebuild now": ("Jetzt neu aufbauen", "Пересобрать сейчас", "立即重建"),
    "Waiting for a worker to start the rebuild ...": (
        "Warte darauf, dass ein Worker den Neuaufbau startet ...",
        "Ожидание запуска пересборки воркером ...",
        "正在等待 worker 开始重建 ...",
    ),
    "The rebuild failed. The overview shows the last good result.": (
        "Der Neuaufbau ist fehlgeschlagen. Die Übersicht zeigt das letzte gute Ergebnis.",
        "Пересборка не удалась. В обзоре показан последний удачный результат.",
        "重建失败。概览显示的是上一次成功的结果。",
    ),
    "Rebuild progress": ("Fortschritt des Neuaufbaus", "Ход пересборки", "重建进度"),
    "%(part)s of %(total)s mains linked": (
        "%(part)s von %(total)s Mains verknüpft",
        "Привязано Main: %(part)s из %(total)s",
        "已关联 %(part)s / %(total)s 个 Main",
    ),
    "Services": ("Dienste", "Сервисы", "服务"),
    "corptools: what the checks count": (
        "corptools: was die Prüfungen zählen",
        "corptools: что учитывают проверки",
        "corptools：检查所计入的内容",
    ),
    "Untick what the Alliance does not use, e.g. Moon Observations and the mining scope for an Alliance without moons. A section and its scope are separate entries.": (
        "Abwählen, was die Alliance nicht nutzt, z. B. Moon Observations und den Mining-Scope für eine Alliance ohne Monde. Ein Abschnitt und sein Scope sind getrennte Einträge.",
        "Снимите отметку с того, чем Alliance не пользуется, например Moon Observations и скоуп добычи для Alliance без лун. Раздел и его скоуп — отдельные пункты.",
        "取消勾选 Alliance 不使用的内容，例如没有月球的 Alliance 可取消 Moon Observations 及采矿 Scope。某个部分与其 Scope 是各自独立的条目。",
    ),
    "None of the apps the checks and services read from is installed.": (
        "Keine der Apps, aus denen die Prüfungen und Dienste lesen, ist installiert.",
        "Ни одно из приложений, из которых читают проверки и сервисы, не установлено.",
        "检查和服务所读取的应用均未安装。",
    ),
    "Save": ("Speichern", "Сохранить", "保存"),
    "Settings saved. The overview is being rebuilt.": (
        "Einstellungen gespeichert. Die Übersicht wird neu aufgebaut.",
        "Настройки сохранены. Обзор пересобирается.",
        "设置已保存。概览正在重建。",
    ),
    "The overview is being rebuilt.": (
        "Die Übersicht wird neu aufgebaut.",
        "Обзор пересобирается.",
        "概览正在重建。",
    ),
    'The player adds this character in the corptools Character Audit.': (
        'Der Spieler fügt diesen Character im corptools-Character-Audit hinzu.',
        'Игрок добавляет этого Character в аудит Character в corptools.',
        '玩家在 corptools Character 审计中添加此 Character。',
    ),
    'The player adds this character in the corptools Character Audit again and grants every scope it asks for.': (
        'Der Spieler fügt diesen Character im corptools-Character-Audit erneut hinzu und erteilt alle verlangten Scopes.',
        'Игрок заново добавляет этого Character в аудит Character в corptools и выдаёт все запрошенные скоупы.',
        '玩家在 corptools Character 审计中重新添加此 Character，并授予其要求的全部 Scope。',
    ),
    'The next corptools update usually clears this; if it stays, the player adds the character again.': (
        'Meist behebt das die nächste corptools-Aktualisierung; bleibt es, fügt der Spieler den Character erneut hinzu.',
        'Обычно это исчезает после следующего обновления corptools; если нет, игрок заново добавляет Character.',
        '通常下一次 corptools 更新后即可恢复；如果仍然存在，玩家需重新添加该 Character。',
    ),
    'The Director clicks Add Token in the corptools Corporation Audit, ticks every box and logs in with this character.': (
        'Der Director klickt im corptools-Corporation-Audit auf Add Token, setzt alle Häkchen und loggt sich mit diesem Character ein.',
        'Director нажимает Add Token в аудите Corporation в corptools, отмечает все флажки и входит этим Character.',
        '该 Director 在 corptools Corporation 审计中点击 Add Token，勾选所有选项，并用此 Character 登录。',
    ),
    'A Director adds the Corporation in the corptools Corporation Audit.': (
        'Ein Director fügt die Corporation im corptools-Corporation-Audit hinzu.',
        'Один из Director добавляет Corporation в аудит Corporation в corptools.',
        '由一名 Director 在 corptools Corporation 审计中添加该 Corporation。',
    ),
    'A Director adds a Corporation token in the corptools Corporation Audit.': (
        'Ein Director fügt im corptools-Corporation-Audit einen Corporation-Token hinzu.',
        'Один из Director добавляет токен Corporation в аудите Corporation в corptools.',
        '由一名 Director 在 corptools Corporation 审计中添加 Corporation 令牌。',
    ),
    'A Director checks the Corporation token in the corptools Corporation Audit and adds a new one if it lost its roles.': (
        'Ein Director prüft den Corporation-Token im corptools-Corporation-Audit und fügt einen neuen hinzu, falls er seine Rollen verloren hat.',
        'Один из Director проверяет токен Corporation в аудите Corporation в corptools и добавляет новый, если тот потерял роли.',
        '由一名 Director 在 corptools Corporation 审计中检查 Corporation 令牌，如其已失去角色则添加新令牌。',
    ),
    'A character with the Station Manager role adds the Corporation as an owner in aa-structures.': (
        'Ein Character mit der Rolle Station Manager fügt die Corporation in aa-structures als Owner hinzu.',
        'Character с ролью Station Manager добавляет Corporation как владельца в aa-structures.',
        '由拥有 Station Manager 角色的 Character 在 aa-structures 中将该 Corporation 添加为所有者。',
    ),
    'An admin switches the owner on again in the aa-structures admin.': (
        'Ein Admin schaltet den Owner in der aa-structures-Verwaltung wieder ein.',
        'Администратор снова включает владельца в админке aa-structures.',
        '由管理员在 aa-structures 管理后台重新启用该所有者。',
    ),
    'A character with the Station Manager role adds itself to the owner in aa-structures.': (
        'Ein Character mit der Rolle Station Manager fügt sich in aa-structures dem Owner hinzu.',
        'Character с ролью Station Manager добавляет себя к владельцу в aa-structures.',
        '由拥有 Station Manager 角色的 Character 在 aa-structures 中将自己添加到该所有者。',
    ),
    'Check the owner in aa-structures: its characters may have lost the Station Manager role.': (
        'Den Owner in aa-structures prüfen: Seine Characters haben womöglich die Rolle Station Manager verloren.',
        'Проверьте владельца в aa-structures: его Character могли потерять роль Station Manager.',
        '请在 aa-structures 中检查该所有者：其 Character 可能已失去 Station Manager 角色。',
    ),
    'Your account is not part of the overview: your main is not in a Corporation of the Alliance, or the overview has not been rebuilt since it joined.': (
        'Dein Account gehört nicht zur Übersicht: Dein Main ist in keiner Corporation der Alliance, oder die Übersicht wurde seit seinem Beitritt nicht neu aufgebaut.',
        'Ваш аккаунт не входит в обзор: ваш Main не состоит ни в одной Corporation этой Alliance, или обзор не пересобирался с момента его вступления.',
        '你的账号不在概览中：你的 Main 不在该 Alliance 的任何 Corporation 中，或者自其加入以来概览尚未重建。',
    ),
    'No character of this account has a problem.': (
        'Kein Character dieses Accounts hat ein Problem.',
        'Ни у одного Character этого аккаунта нет проблем.',
        '此账号的所有 Character 都没有问题。',
    ),
    'My account': (
        'Mein Account',
        'Мой аккаунт',
        '我的账号',
    ),
    'To do': (
        'Zu erledigen',
        'Что сделать',
        '待办',
    ),
    'These members have no account in Auth yet: they register and add their characters.': (
        'Diese Mitglieder haben noch keinen Account in Auth: Sie registrieren sich und fügen ihre Characters hinzu.',
        'У этих участников ещё нет аккаунта в Auth: они регистрируются и добавляют своих Character.',
        '这些成员在 Auth 中还没有账号：他们需要注册并添加自己的 Character。',
    ),
    'List': (
        'Liste',
        'Список',
        '列表',
    ),
    'Without problems': (
        'Ohne Probleme',
        'Без проблем',
        '无问题',
    ),
    'Only with problems': (
        'Nur mit Problemen',
        'Только с проблемами',
        '仅显示有问题的',
    ),
    'View': (
        'Ansicht',
        'Вид',
        '视图',
    ),
    'Tiles': (
        'Kacheln',
        'Плитки',
        '卡片',
    ),
    'Table': (
        'Tabelle',
        'Таблица',
        '表格',
    ),
    'Copied': (
        'Kopiert',
        'Скопировано',
        '已复制',
    ),
    'Copy the names for an EVE mail': (
        'Namen für eine EVE-Mail kopieren',
        'Скопировать имена для EVE-почты',
        '复制名字用于 EVE 邮件',
    ),
    'Copy names': (
        'Namen kopieren',
        'Копировать имена',
        '复制名字',
    ),
    'Corporation overview': (
        'Corporation-Übersicht',
        'Обзор Corporation',
        'Corporation 概览',
    ),
    'Corporation details': (
        'Corporation-Details',
        'Сведения о Corporation',
        'Corporation 详情',
    ),
    'Main details': (
        'Main-Details',
        'Сведения о Main',
        'Main 详情',
    ),
    'Settings saved, but the task queue is not reachable: the overview is rebuilt once it is back.': (
        'Einstellungen gespeichert, aber die Task-Warteschlange ist nicht erreichbar: Die Übersicht wird neu aufgebaut, sobald sie wieder da ist.',
        'Настройки сохранены, но очередь задач недоступна: обзор будет пересобран, когда она снова заработает.',
        '设置已保存，但任务队列无法访问：待其恢复后将重建概览。',
    ),
    'The rebuild could not be started: the task queue is not reachable.': (
        'Der Neuaufbau konnte nicht gestartet werden: Die Task-Warteschlange ist nicht erreichbar.',
        'Не удалось запустить пересборку: очередь задач недоступна.',
        '无法启动重建：任务队列无法访问。',
    ),
    # a foreign app failed on this page view: its part is left out
    'eos-spy-network could not be read: its markers are missing on this page.': (
        'eos-spy-network konnte nicht gelesen werden: Seine Marker fehlen auf dieser Seite.',
        'Не удалось прочитать eos-spy-network: его маркеры на этой странице отсутствуют.',
        '无法读取 eos-spy-network：本页缺少其标记。',
    ),
    'eos-tax could not be read: its GM transactions are missing on this page.': (
        'eos-tax konnte nicht gelesen werden: Seine GM-Transaktionen fehlen auf dieser Seite.',
        'Не удалось прочитать eos-tax: его GM-транзакции на этой странице отсутствуют.',
        '无法读取 eos-tax：本页缺少其 GM 交易。',
    ),
    "My Corporation": ("Meine Corporation", "Моя Corporation", "我的 Corporation"),
    "Alliance overview": ("Alliance-Übersicht", "Обзор Alliance", "Alliance 概览"),
    "View details": ("Details anzeigen", "Подробнее", "查看详情"),
    "Nothing to do.": ("Nichts zu tun.", "Делать ничего не нужно.", "无需处理。"),
    "Download the names as a CSV file": (
        "Die Namen als CSV-Datei herunterladen",
        "Скачать имена в виде файла CSV",
        "将名称下载为 CSV 文件",
    ),
    "Name": ("Name", "Имя", "名称"),
    "Problem": ("Problem", "Проблема", "问题"),
    # CharLink hints: about the player (account page, to-do list) and to the member (My account, "du")
    'The player ticks Character Audit in CharLink and logs in with this character.': (
        'Der Spieler setzt in CharLink den Haken bei Character Audit und loggt sich mit diesem Character ein.',
        'Игрок отмечает Character Audit в CharLink и входит этим Character.',
        '玩家在 CharLink 中勾选 Character Audit，并用此 Character 登录。',
    ),
    'Tick Character Audit in CharLink and log in with this character.': (
        'Setze in CharLink den Haken bei Character Audit und logge dich mit diesem Character ein.',
        'Отметь Character Audit в CharLink и войди этим Character.',
        '请在 CharLink 中勾选 Character Audit，并用此 Character 登录。',
    ),
    'Add this character in the corptools Character Audit.': (
        'Füge diesen Character im corptools-Character-Audit hinzu.',
        'Добавь этого Character в аудит Character в corptools.',
        '请在 corptools Character 审计中添加此 Character。',
    ),
    'The player ticks Character Audit in CharLink, logs in with this character again and grants every scope it asks for.': (
        'Der Spieler setzt in CharLink den Haken bei Character Audit, loggt sich erneut mit diesem Character ein und erteilt alle verlangten Scopes.',
        'Игрок отмечает Character Audit в CharLink, заново входит этим Character и выдаёт все запрошенные скоупы.',
        '玩家在 CharLink 中勾选 Character Audit，重新用此 Character 登录，并授予其要求的全部 Scope。',
    ),
    'Tick Character Audit in CharLink, log in with this character again and grant every scope it asks for.': (
        'Setze in CharLink den Haken bei Character Audit, logge dich erneut mit diesem Character ein und erteile alle verlangten Scopes.',
        'Отметь Character Audit в CharLink, заново войди этим Character и выдай все запрошенные скоупы.',
        '请在 CharLink 中勾选 Character Audit，重新用此 Character 登录，并授予其要求的全部 Scope。',
    ),
    'Add this character in the corptools Character Audit again and grant every scope it asks for.': (
        'Füge diesen Character im corptools-Character-Audit erneut hinzu und erteile alle verlangten Scopes.',
        'Заново добавь этого Character в аудит Character в corptools и выдай все запрошенные скоупы.',
        '请在 corptools Character 审计中重新添加此 Character，并授予其要求的全部 Scope。',
    ),
    'The next corptools update usually clears this; if it stays, the player ticks Character Audit in CharLink and logs in with this character again.': (
        'Meist behebt das die nächste corptools-Aktualisierung; bleibt es, setzt der Spieler in CharLink den Haken bei Character Audit und loggt sich erneut mit diesem Character ein.',
        'Обычно это исчезает после следующего обновления corptools; если нет, игрок отмечает Character Audit в CharLink и заново входит этим Character.',
        '通常下一次 corptools 更新后即可恢复；如果仍然存在，玩家需在 CharLink 中勾选 Character Audit 并重新用此 Character 登录。',
    ),
    'The next corptools update usually clears this; if it stays, tick Character Audit in CharLink and log in with this character again.': (
        'Meist behebt das die nächste corptools-Aktualisierung; bleibt es, setze in CharLink den Haken bei Character Audit und logge dich erneut mit diesem Character ein.',
        'Обычно это исчезает после следующего обновления corptools; если нет, отметь Character Audit в CharLink и заново войди этим Character.',
        '通常下一次 corptools 更新后即可恢复；如果仍然存在，请在 CharLink 中勾选 Character Audit 并重新用此 Character 登录。',
    ),
    'The next corptools update usually clears this; if it stays, add the character again.': (
        'Meist behebt das die nächste corptools-Aktualisierung; bleibt es, füge den Character erneut hinzu.',
        'Обычно это исчезает после следующего обновления corptools; если нет, заново добавь этого Character.',
        '通常下一次 corptools 更新后即可恢复；如果仍然存在，请重新添加该 Character。',
    ),
    'The Director ticks Corporation Audit (Full) in CharLink and logs in with this character.': (
        'Der Director setzt in CharLink den Haken bei Corporation Audit (Full) und loggt sich mit diesem Character ein.',
        'Director отмечает Corporation Audit (Full) в CharLink и входит этим Character.',
        '该 Director 在 CharLink 中勾选 Corporation Audit (Full)，并用此 Character 登录。',
    ),
    'Tick Corporation Audit (Full) in CharLink and log in with this character.': (
        'Setze in CharLink den Haken bei Corporation Audit (Full) und logge dich mit diesem Character ein.',
        'Отметь Corporation Audit (Full) в CharLink и войди этим Character.',
        '请在 CharLink 中勾选 Corporation Audit (Full)，并用此 Character 登录。',
    ),
    # CharLink hints of the Corporation's own problems (Corporation header); the box names stay as CharLink shows them
    'A Director ticks Corporation Audit in CharLink and logs in with the Director character.': (
        'Ein Director setzt in CharLink den Haken bei Corporation Audit und loggt sich mit dem Director-Character ein.',
        'Director отмечает Corporation Audit в CharLink и входит своим Character-Director.',
        '由一名 Director 在 CharLink 中勾选 Corporation Audit，并用该 Director 的 Character 登录。',
    ),
    'A Director ticks Corporation Audit in CharLink and logs in again with the Director character; the old token may have lost its roles.': (
        'Ein Director setzt in CharLink den Haken bei Corporation Audit und loggt sich erneut mit dem Director-Character ein; der alte Token hat womöglich seine Rollen verloren.',
        'Director отмечает Corporation Audit в CharLink и заново входит своим Character-Director; старый токен мог потерять роли.',
        '由一名 Director 在 CharLink 中勾选 Corporation Audit，并重新用该 Director 的 Character 登录；旧令牌可能已失去其角色。',
    ),
    'A character with the Station Manager role ticks Structures in CharLink and logs in.': (
        'Ein Character mit der Rolle Station Manager setzt in CharLink den Haken bei Structures und loggt sich ein.',
        'Character с ролью Station Manager отмечает Structures в CharLink и входит.',
        '由拥有 Station Manager 角色的 Character 在 CharLink 中勾选 Structures 并登录。',
    ),
    "A character with the Station Manager role ticks Structures in CharLink and logs in again; the owner's characters may have lost the role.": (
        'Ein Character mit der Rolle Station Manager setzt in CharLink den Haken bei Structures und loggt sich erneut ein; die Characters des Owners haben womöglich die Rolle verloren.',
        'Character с ролью Station Manager отмечает Structures в CharLink и заново входит; Character владельца могли потерять эту роль.',
        '由拥有 Station Manager 角色的 Character 在 CharLink 中勾选 Structures 并重新登录；该所有者的 Character 可能已失去该角色。',
    ),
    # the securegroups smart filter
    "Smart Filter: Auth Monitor character problems": (
        "Smart Filter: Auth-Monitor-Character-Probleme",
        "Smart Filter: проблемы Character в Auth Monitor",
        "Smart Filter：Auth Monitor Character 问题",
    ),
    "Pass accounts whose characters HAVE problems instead of those without.": (
        "Accounts durchlassen, deren Characters Probleme HABEN, statt solcher ohne.",
        "Пропускать аккаунты, у Character которых ЕСТЬ проблемы, а не тех, у кого их нет.",
        "放行其 Character 有问题的账号，而不是没有问题的账号。",
    ),
    "No Auth Monitor result yet": (
        "Noch kein Ergebnis des Auth Monitors",
        "Результатов Auth Monitor пока нет",
        "Auth Monitor 尚无结果",
    ),
    "Not in the Auth Monitor overview": (
        "Nicht in der Auth-Monitor-Übersicht",
        "Нет в обзоре Auth Monitor",
        "不在 Auth Monitor 概览中",
    ),
    'Click Add Token in the corptools Corporation Audit, tick every box and log in with this character.': (
        'Klicke im corptools-Corporation-Audit auf Add Token, setze alle Häkchen und logge dich mit diesem Character ein.',
        'Нажми Add Token в аудите Corporation в corptools, отметь все флажки и войди этим Character.',
        '请在 corptools Corporation 审计中点击 Add Token，勾选所有选项，并用此 Character 登录。',
    ),
    # My account, to the member
    'None of your characters has a problem.': (
        'Keiner deiner Characters hat ein Problem.',
        'Ни у одного из твоих Character нет проблем.',
        '你的 Character 都没有问题。',
    ),
    'Is one of your characters missing here? Add it, so that it is checked too.': (
        'Fehlt hier einer deiner Characters? Füge ihn hinzu, damit er auch geprüft wird.',
        'Здесь не хватает одного из твоих Character? Добавь его, чтобы он тоже проверялся.',
        '这里缺少你的某个 Character 吗？请添加它，以便它也被检查。',
    ),
    'Add character': ('Character hinzufügen', 'Добавить Character', '添加 Character'),
    # the audit lists
    '%(part)s of %(total)s mains complete': (
        '%(part)s von %(total)s Mains vollständig',
        'Завершено Main: %(part)s из %(total)s',
        '已完成 %(part)s / %(total)s 个 Main',
    ),
    'complete': ('vollständig', 'завершён', '已完成'),
    'Alts in %(corporations)s': ('Alts in %(corporations)s', 'Альты в %(corporations)s', 'Alt 在 %(corporations)s'),
    'Main in %(corporation)s': ('Main in %(corporation)s', 'Main в %(corporation)s', 'Main 在 %(corporation)s'),
    # the crown on a main's card: a character of the account directs the main's Corporation
    "Director of the main's Corporation": (
        "Director der Corporation des Mains",
        "Director Corporation этого Main",
        "Main 所在 Corporation 的 Director",
    ),
    'Only the Directors corptools knows are listed: it reads the roles of characters with a token alone. Switch on Fetch data from ESI in the settings to list every Director.': (
        'Nur die Director, die corptools kennt, stehen hier: Es liest die Rollen nur von Characters mit Token. Schalte in den Einstellungen Daten von ESI abrufen ein, um jeden Director aufzulisten.',
        'Показаны только Director, известные corptools: он читает роли лишь Character с токеном. Включи в настройках получение данных из ESI, чтобы видеть всех Director.',
        '这里只列出 corptools 已知的 Director：它只读取有令牌的 Character 的角色。在设置中开启从 ESI 获取数据即可列出所有 Director。',
    ),
    'Directors': ('Director', 'Director', 'Director'),
    'Director': ('Director', 'Director', 'Director'),
    '%(part)s of %(total)s Directors with a token': (
        '%(part)s von %(total)s Director mit Token',
        'С токеном Director: %(part)s из %(total)s',
        '%(part)s / %(total)s 个 Director 有令牌',
    ),
    'Token': ('Token', 'Токен', '令牌'),
    'token': ('Token', 'токен', '令牌'),
    'no token': ('kein Token', 'нет токена', '无令牌'),
    'not in Auth': ('nicht in Auth', 'нет в Auth', '不在 Auth 中'),
    # the list of members without a main in Auth, behind Members registered
    'Unknown characters': ('Unbekannte Characters', 'Неизвестные Character', '未知 Character'),
    'Status': ('Status', 'Статус', '状态'),
    'no main': ('kein Main', 'нет Main', '无 Main'),
    # a member with a main in Auth, on the list behind Registered in Auth
    'registered': ('registriert', 'зарегистрирован', '已注册'),
    'Every member has a main in Auth.': (
        'Jedes Mitglied hat einen Main in Auth.',
        'У каждого участника есть Main в Auth.',
        '每个成员在 Auth 中都有 Main。',
    ),
    # the notice to members on the settings page
    'Notice to members': ('Hinweis an die Mitglieder', 'Объявление для участников', '致成员的通知'),
    'Shown as an info box on My account and My Corporation. Leave it empty to show none.': (
        'Wird als Infobox auf Mein Account und Meine Corporation angezeigt. Leer lassen, um keine anzuzeigen.',
        'Показывается как информационный блок на страницах «Мой аккаунт» и «Моя Corporation». '
        'Оставьте пустым, чтобы ничего не показывать.',
        '在“我的账号”和“我的 Corporation”页面上以信息框显示。留空则不显示。',
    ),
    'Settings saved.': ('Einstellungen gespeichert.', 'Настройки сохранены.', '设置已保存。'),
    # eos-spy-network's markers: overview column, Corporation tile, account link
    'Spy network': ('Spy Network', 'Spy Network', 'Spy Network'),
    'Characters with markers': ('Characters mit Markern', 'Character с маркерами', '有标记的 Character'),
    'Characters with markers in eos-spy-network': (
        'Characters mit Markern in eos-spy-network',
        'Character с маркерами в eos-spy-network',
        '在 eos-spy-network 中有标记的 Character',
    ),
    'Spies': ('Spione', 'Шпионы', '间谍'),
    # eos-tax's GM transactions: cockpit and Corporation tile, overview column, to-do, account marker
    'GM transactions': ('GM-Transaktionen', 'GM-транзакции', 'GM 交易'),
    'Characters with GM transactions': (
        'Characters mit GM-Transaktionen',
        'Character с GM-транзакциями',
        '有 GM 交易的 Character',
    ),
    'Characters with GM transactions in eos-tax': (
        'Characters mit GM-Transaktionen in eos-tax',
        'Character с GM-транзакциями в eos-tax',
        '在 eos-tax 中有 GM 交易的 Character',
    ),
    'A GM moved ISK for these characters.': (
        'Ein GM hat ISK für diese Characters bewegt.',
        'GM перевёл ISK для этих Character.',
        'GM 为这些 Character 转移了 ISK。',
    ),
    'A GM moved ISK against GM X in eos-tax.': (
        'Ein GM hat in eos-tax ISK gegen GM X bewegt.',
        'GM перевёл ISK против GM X в eos-tax.',
        'GM 在 eos-tax 中针对 GM X 转移了 ISK。',
    ),
    'A GM moved ISK for this character.': (
        'Ein GM hat ISK für diesen Character bewegt.',
        'GM перевёл ISK для этого Character.',
        'GM 为这个 Character 转移了 ISK。',
    ),
    # the help mode: the navbar switch and the question marks of partials/help.html
    "Help": ("Hilfe", "Справка", "帮助"),
    "Help mode": ("Hilfemodus", "Режим справки", "帮助模式"),
    "Corporations whose corptools Corporation Audit exists, has a token and updates in time.": (
        "Corporations, deren corptools-Corporation-Audit existiert, einen Token hat und rechtzeitig aktualisiert wird.",
        "Corporation, у которых аудит Corporation в corptools существует, имеет токен и обновляется вовремя.",
        "corptools Corporation 审计存在、有令牌且按时更新的 Corporation。",
    ),
    "Corporations set up as an active owner in aa-structures, with a character left and a sync that is up to date.": (
        "Corporations, die in aa-structures als aktiver Owner eingerichtet sind, mit einem verbleibenden Character und einem aktuellen Sync.",
        "Corporation, настроенные в aa-structures как активный владелец, с оставшимся Character и актуальной синхронизацией.",
        "在 aa-structures 中设为活跃所有者、仍有 Character 且同步为最新的 Corporation。",
    ),
    'The checks of this app that fail for the Corporation, or "No problems".': (
        'Die Prüfungen dieser App, die für die Corporation fehlschlagen, oder "Keine Probleme".',
        'Проверки этого приложения, не пройденные Corporation, или "Проблем нет".',
        '此应用对该 Corporation 未通过的检查，或"没有问题"。',
    ),
    "Share of mains that linked this service to their account in Auth.": (
        "Anteil der Mains, die diesen Dienst mit ihrem Account in Auth verknüpft haben.",
        "Доля Main, привязавших этот сервис к своему аккаунту в Auth.",
        "已在 Auth 中将此服务关联到其账号的 Main 所占比例。",
    ),
    "Active in Mumble: of the days the mains played EVE, the share they were in Mumble too; the period is set in the settings.": (
        "Aktiv im Mumble: von den Tagen, an denen die Mains EVE gespielt haben, der Anteil, an dem sie auch im Mumble waren; der Zeitraum steht in den Einstellungen.",
        "Активен в Mumble: из дней, когда Main играли в EVE, доля дней, когда они были и в Mumble; период задаётся в настройках.",
        "Mumble 活跃度：在 Main 玩 EVE 的天数中，同时在 Mumble 的天数所占比例；时间段在设置中设定。",
    ),
    "Members of this Corporation whose character belongs to an account in Auth. Click for the list.": (
        "Mitglieder dieser Corporation, deren Character zu einem Account in Auth gehört. Klick für die Liste.",
        "Участники этой Corporation, чей Character принадлежит аккаунту в Auth. Нажмите для списка.",
        "其 Character 属于 Auth 中某个账号的本 Corporation 成员。点击查看列表。",
    ),
    "Characters here with a complete Character Audit. Members not registered in Auth count as missing.": (
        "Characters hier mit vollständigem Character-Audit. Mitglieder, die nicht in Auth registriert sind, zählen als fehlend.",
        "Character здесь с полным аудитом Character. Участники, не зарегистрированные в Auth, считаются отсутствующими.",
        "此处拥有完整 Character 审计的 Character。未在 Auth 注册的成员计为缺失。",
    ),
    "Members of the Alliance's Corporations whose character belongs to an account in Auth. Only Corporations whose member list could be read count.": (
        "Mitglieder der Corporations der Alliance, deren Character zu einem Account in Auth gehört. Es zählen nur Corporations, deren Mitgliederliste gelesen werden konnte.",
        "Участники Corporation этого Alliance, чей Character принадлежит аккаунту в Auth. Учитываются только Corporation, чей список участников удалось прочитать.",
        "Alliance 各 Corporation 中其 Character 属于 Auth 中某个账号的成员。只计入成员列表可读取的 Corporation。",
    ),
    "Characters with a complete corptools Character Audit: present, all scopes granted, up to date. Members not registered in Auth count as missing.": (
        "Characters mit vollständigem corptools-Character-Audit: vorhanden, alle Scopes erteilt, aktuell. Mitglieder, die nicht in Auth registriert sind, zählen als fehlend.",
        "Character с полным аудитом Character в corptools: есть, все scope выданы, актуален. Участники, не зарегистрированные в Auth, считаются отсутствующими.",
        "拥有完整 corptools Character 审计的 Character：已存在、已授予所有 scope、为最新。未在 Auth 注册的成员计为缺失。",
    ),
    "Characters with markers in eos-spy-network. Only shown to its viewers.": (
        "Characters mit Markern in eos-spy-network. Nur für dessen Betrachter sichtbar.",
        "Character с маркерами в eos-spy-network. Видно только его зрителям.",
        "在 eos-spy-network 中有标记的 Character。仅对其查看者显示。",
    ),
    "Characters with a GM transaction in eos-tax, of every account with a card here - alts in other Corporations included. Only shown to its viewers.": (
        "Characters mit einer GM-Transaktion in eos-tax, aus jedem Account mit einer Karte hier - Alts in anderen Corporations eingeschlossen. Nur für dessen Betrachter sichtbar.",
        "Character с GM-транзакцией в eos-tax из каждого аккаунта с карточкой здесь - включая альтов в других Corporation. Видно только его зрителям.",
        "在 eos-tax 中有 GM 交易的 Character，来自此处有卡片的每个账号——包括其他 Corporation 中的小号。仅对其查看者显示。",
    ),
    "The Alliance at a glance: who is registered and audited, and whether the Corporation apps work. Click a tile for the list behind it.": (
        "Die Alliance auf einen Blick: wer registriert und geprüft ist und ob die Corporation-Apps funktionieren. Klick auf eine Kachel für die Liste dahinter.",
        "Alliance с первого взгляда: кто зарегистрирован и проверен и работают ли приложения Corporation. Нажмите на плитку, чтобы открыть список за ней.",
        "Alliance 一览：谁已注册并通过审计，以及 Corporation 应用是否正常。点击卡片查看其背后的列表。",
    ),
    "Every Corporation of the Alliance with its accounts with problems and the same shares as the cockpit. Click a Corporation for its page.": (
        "Jede Corporation der Alliance mit ihren Accounts mit Problemen und denselben Anteilen wie im Cockpit. Klick auf eine Corporation für ihre Seite.",
        "Каждая Corporation этого Alliance с её аккаунтами с проблемами и теми же долями, что на панели. Нажмите на Corporation, чтобы открыть её страницу.",
        "Alliance 的每个 Corporation，及其有问题的账号和与仪表盘相同的比例。点击 Corporation 打开其页面。",
    ),
    "Hides the Corporations without problems.": (
        "Blendet die Corporations ohne Probleme aus.",
        "Скрывает Corporation без проблем.",
        "隐藏没有问题的 Corporation。",
    ),
    "Filters the Corporations by name or ticker.": (
        "Filtert die Corporations nach Name oder Ticker.",
        "Фильтрует Corporation по названию или тикеру.",
        "按名称或简称筛选 Corporation。",
    ),
    "Two views of the same Corporations; this browser remembers the choice.": (
        "Zwei Ansichten derselben Corporations; dieser Browser merkt sich die Wahl.",
        "Два вида одних и тех же Corporation; этот браузер запоминает выбор.",
        "同一批 Corporation 的两种视图；此浏览器会记住你的选择。",
    ),
    "Everything to chase, grouped by problem. Copy a group's names for one EVE mail, or download the list as CSV.": (
        "Alles, was nachzuhalten ist, nach Problem gruppiert. Kopiere die Namen einer Gruppe für eine EVE-Mail oder lade die Liste als CSV herunter.",
        "Всё, чего нужно добиться, по группам проблем. Скопируйте имена группы для одного письма в EVE или скачайте список как CSV.",
        "所有需要跟进的事项，按问题分组。复制一组的名字发一封 EVE 邮件，或将列表下载为 CSV。",
    ),
    "A card per main with something open. A red border means a problem, a spy marker or a GM transaction; a warning alone stays open without counting as a problem. The crown marks a Director among the account's characters. 'Alts in' names the other Corporations of the Alliance where the main's alts are; it only shows, nothing is rated by it.": (
        "Eine Karte je Main mit offenen Punkten. Ein roter Rahmen bedeutet ein Problem, einen Spy-Marker oder eine GM-Transaktion; eine Warnung allein bleibt offen, ohne als Problem zu zählen. Die Krone markiert einen Director unter den Characters des Accounts. „Alts in“ nennt die anderen Corporations der Alliance, in denen die Alts des Mains sind; es wird nur angezeigt, nichts wird danach bewertet.",
        "Карточка на каждый Main с незакрытыми пунктами. Красная рамка означает проблему, маркер шпиона или GM-транзакцию; одно предупреждение остаётся открытым, не считаясь проблемой. Корона отмечает Director среди Character аккаунта. «Alts in» называет другие Corporation Alliance, где находятся альты Main; это только отображается и ничем не оценивается.",
        "每个有待处理事项的 Main 一张卡片。红色边框表示有问题、间谍标记或 GM 交易；仅有警告时保持待处理，但不计为问题。皇冠标记账号 Character 中的 Director。“Alts in”列出该 Main 的 Alt 所在的 Alliance 内其他 Corporation；仅作显示，不据此评级。",
    ),
    "Mains whose characters here have nothing open.": (
        "Mains, deren Characters hier nichts offen haben.",
        "Main, у чьих Character здесь нет незакрытых пунктов.",
        "其在此处的 Character 没有待处理事项的 Main。",
    ),
    "Mains in another Corporation with alts among the members here. The alts count here, the rest of the account with the main's Corporation; a card is red or yellow when an alt here has something open. A main outside the Alliance is not checked and only named.": (
        "Mains in einer anderen Corporation mit Alts unter den Mitgliedern hier. Die Alts zählen hier, der Rest des Accounts bei der Corporation des Mains; eine Karte ist rot oder gelb, wenn ein Alt hier etwas offen hat. Ein Main außerhalb der Alliance wird nicht geprüft und nur genannt.",
        "Main из другой Corporation, чьи альты входят в число участников здесь. Альты учитываются здесь, остальной аккаунт — в Corporation его Main; карточка красная или жёлтая, если у альта здесь есть что-то открытое. Main вне Alliance не проверяется и только упоминается.",
        "Main 在另一个 Corporation、其小号是此处成员。小号计入此处，账号的其余部分计入 Main 所在的 Corporation；此处的小号有未处理事项时，卡片为红色或黄色。Alliance 之外的 Main 不做检查，只列出名字。",
    ),
    "The member list could not be read: these are the characters Auth knows in this Corporation on an account without a main.": (
        "Die Mitgliederliste konnte nicht gelesen werden: das sind die Characters, die Auth in dieser Corporation auf einem Account ohne Main kennt.",
        "Список участников не удалось прочитать: это Character, которых Auth знает в этой Corporation на аккаунте без Main.",
        "无法读取成员列表：这些是 Auth 在本 Corporation 中所知、位于没有 Main 的账号上的 Character。",
    ),
    "Members from the EVE member list without an account in Auth. They register and add their characters.": (
        "Mitglieder aus der EVE-Mitgliederliste ohne Account in Auth. Sie registrieren sich und fügen ihre Characters hinzu.",
        "Участники из списка участников EVE без аккаунта в Auth. Они регистрируются и добавляют своих Character.",
        "EVE 成员列表中在 Auth 没有账号的成员。他们需要注册并添加自己的 Character。",
    ),
    "Whether you linked this service. Click to link it in Auth.": (
        "Ob du diesen Dienst verknüpft hast. Klick, um ihn in Auth zu verknüpfen.",
        "Привязали ли вы этот сервис. Нажмите, чтобы привязать его в Auth.",
        "你是否已关联此服务。点击在 Auth 中关联。",
    ),
    "Whether this account linked this service. Click for the Corporation's list of it, for Mumble the main's days.": (
        "Ob dieser Account den Dienst verknüpft hat. Klick für die Liste der Corporation dazu, bei Mumble für die Tage des Mains.",
        "Привязал ли этот аккаунт этот сервис. Нажмите, чтобы открыть список Corporation по нему, для Mumble — дни Main.",
        "此账号是否已关联此服务。点击查看 Corporation 的相关列表，Mumble 则查看 Main 的天数。",
    ),
    "Your characters in the Alliance with their problems and how to fix them.": (
        "Deine Characters in der Alliance mit ihren Problemen und wie du sie behebst.",
        "Ваши Character в Alliance с их проблемами и способами их исправить.",
        "你在 Alliance 中的 Character、它们的问题以及解决方法。",
    ),
    "The account's characters in the Alliance with their problems and what to do about them.": (
        "Die Characters des Accounts in der Alliance mit ihren Problemen und was dagegen zu tun ist.",
        "Character аккаунта в Alliance с их проблемами и тем, что с ними делать.",
        "该账号在 Alliance 中的 Character、它们的问题以及应对方法。",
    ),
    "Your other characters in the Alliance; nothing to do for them.": (
        "Deine übrigen Characters in der Alliance; für sie ist nichts zu tun.",
        "Ваши остальные Character в Alliance; для них ничего делать не нужно.",
        "你在 Alliance 中的其他 Character；它们无需处理。",
    ),
    "The account's other characters in the Alliance; nothing to do for them.": (
        "Die übrigen Characters des Accounts in der Alliance; für sie ist nichts zu tun.",
        "Остальные Character аккаунта в Alliance; для них ничего делать не нужно.",
        "该账号在 Alliance 中的其他 Character；它们无需处理。",
    ),
}

PLURALS = {
    "%(counter)s character": (
        ["%(counter)s Character", "%(counter)s Characters"],
        ["%(counter)s Character", "%(counter)s Character", "%(counter)s Character"],
        ["%(counter)s 个 Character"],
    ),
    '%(counter)s character outside the Alliance is neither shown nor checked here.': (
        [
            '%(counter)s Character außerhalb der Alliance wird hier weder angezeigt noch geprüft.',
            '%(counter)s Characters außerhalb der Alliance werden hier weder angezeigt noch geprüft.',
        ],
        [
            '%(counter)s Character вне Alliance здесь не показывается и не проверяется.',
            '%(counter)s Character вне Alliance здесь не показываются и не проверяются.',
            '%(counter)s Character вне Alliance здесь не показываются и не проверяются.',
        ],
        ['%(counter)s 个 Alliance 之外的 Character 在此既不显示也不检查。'],
    ),
    '%(counter)s character without problems': (
        ['%(counter)s Character ohne Probleme', '%(counter)s Characters ohne Probleme'],
        ['%(counter)s Character без проблем', '%(counter)s Character без проблем', '%(counter)s Character без проблем'],
        ['%(counter)s 个没有问题的 Character'],
    ),
    'account with problems': (
        ['Account mit Problemen', 'Accounts mit Problemen'],
        ['аккаунт с проблемами', 'аккаунта с проблемами', 'аккаунтов с проблемами'],
        ['个账号有问题'],
    ),
    '+ %(counter)s Corporation problem': (
        ['+ %(counter)s Corporation-Problem', '+ %(counter)s Corporation-Probleme'],
        ['+ %(counter)s проблема Corporation', '+ %(counter)s проблемы Corporation', '+ %(counter)s проблем Corporation'],
        ['+ %(counter)s 个 Corporation 问题'],
    ),
    '%(counter)s of your characters is outside the Alliance and neither shown nor checked here.': (
        [
            '%(counter)s deiner Characters ist außerhalb der Alliance und wird hier weder angezeigt noch geprüft.',
            '%(counter)s deiner Characters sind außerhalb der Alliance und werden hier weder angezeigt noch geprüft.',
        ],
        [
            '%(counter)s из твоих Character вне Alliance и здесь не показывается и не проверяется.',
            '%(counter)s из твоих Character вне Alliance и здесь не показываются и не проверяются.',
            '%(counter)s из твоих Character вне Alliance и здесь не показываются и не проверяются.',
        ],
        ['你有 %(counter)s 个 Character 在 Alliance 之外，在此既不显示也不检查。'],
    ),
    'No Director token could read the roles of %(counter)s Corporation, so its Directors without a token are missing here.': (
        [
            'Kein Director-Token konnte die Rollen von %(counter)s Corporation lesen; ihre Director ohne Token fehlen hier.',
            'Kein Director-Token konnte die Rollen von %(counter)s Corporations lesen; deren Director ohne Token fehlen hier.',
        ],
        [
            'Ни один токен Director не смог прочитать роли %(counter)s Corporation, поэтому её Director без токена здесь отсутствуют.',
            'Ни один токен Director не смог прочитать роли %(counter)s Corporation, поэтому их Director без токена здесь отсутствуют.',
            'Ни один токен Director не смог прочитать роли %(counter)s Corporation, поэтому их Director без токена здесь отсутствуют.',
        ],
        ['没有任何 Director 令牌能读取 %(counter)s 个 Corporation 的角色，因此这里缺少其中没有令牌的 Director。'],
    ),
    'The member list of %(counter)s Corporation could not be read, so its unknown characters are missing here.': (
        [
            'Die Mitgliederliste von %(counter)s Corporation konnte nicht gelesen werden; ihre unbekannten Characters fehlen hier.',
            'Die Mitgliederlisten von %(counter)s Corporations konnten nicht gelesen werden; deren unbekannte Characters fehlen hier.',
        ],
        [
            'Не удалось прочитать список участников %(counter)s Corporation, поэтому её неизвестные Character здесь отсутствуют.',
            'Не удалось прочитать списки участников %(counter)s Corporation, поэтому их неизвестные Character здесь отсутствуют.',
            'Не удалось прочитать списки участников %(counter)s Corporation, поэтому их неизвестные Character здесь отсутствуют.',
        ],
        ['无法读取 %(counter)s 个 Corporation 的成员列表，因此这里缺少其中的未知 Character。'],
    ),
    '%(counter)s character without a main in Auth': (
        ['%(counter)s Character ohne Main in Auth', '%(counter)s Characters ohne Main in Auth'],
        [
            '%(counter)s Character без Main в Auth',
            '%(counter)s Character без Main в Auth',
            '%(counter)s Character без Main в Auth',
        ],
        ['%(counter)s 个 Character 在 Auth 中没有 Main'],
    ),
    # a list of scopes cut after the first two: "a, b and 3 more"
    'and %(count)d more': (
        ['und %(count)d weiterer', 'und %(count)d weitere'],
        ['и ещё %(count)d', 'и ещё %(count)d', 'и ещё %(count)d'],
        ['等另外 %(count)d 个'],
    ),
}


def problems():
    """What is malformed in the entries above, as readable lines.

    tools/translate.py stops on any of these before it touches a catalogue,
    and the normal test suite runs the same check: a tuple one language short
    would otherwise end in an IndexError deep inside the fill, and a plural
    with the wrong number of forms or a lost placeholder would only show when
    a page renders it.
    """
    import re

    placeholder = re.compile(r"%\([a-z_]+\)s|\{[^}]*\}")
    found = []

    def check(msgid, text, where):
        if not isinstance(text, str) or not text:
            found.append(f"{where}: {msgid!r} has an empty or non-text translation")
        elif sorted(placeholder.findall(text)) != sorted(placeholder.findall(msgid)):
            found.append(f"{where}: {msgid!r} has other placeholders than the English")

    for msgid, values in TRANSLATIONS.items():
        if not isinstance(values, tuple) or len(values) != len(LANGUAGES):
            found.append(f"{msgid!r} needs one translation per language {LANGUAGES}")
            continue
        for language, text in zip(LANGUAGES, values):
            check(msgid, text, language)

    for msgid, values in PLURALS.items():
        if not isinstance(values, tuple) or len(values) != len(LANGUAGES):
            found.append(f"{msgid!r} needs one list of plural forms per language {LANGUAGES}")
            continue
        for language, forms in zip(LANGUAGES, values):
            wanted = int(re.search(r"nplurals=(\d+)", PLURAL_FORMS[language]).group(1))
            if not isinstance(forms, list) or len(forms) != wanted:
                found.append(f"{language}: {msgid!r} needs {wanted} plural forms")
                continue
            for text in forms:
                check(msgid, text, language)

    return found
