# Что изменено в исходном тексте

Сравниваем текст с основной веткой по всем каталогам, включая рынки, граф и научные публикации. Отдельно отмечаем ряд правок с 2 декабря 2026 года. Проверка ищет совпадения слов в пределах одного языка по всему репозиторию. Перенос фразы или изменение её смысла в новом контексте требуют редакторской проверки.

Страницу создаёт `tools/founder_text.py` из `docs/data/text_changes.json`; вручную её не правят.

## Общая фраза о предварительных результатах

**Почему.** Общую фразу, добавленную 19–21 декабря, убрали. Сказанное об одном конкретном опыте (дрожжи, плазма, растения, статья 003, пилот Inspira-X) осталось на месте. Утверждения об обратном нигде нет.

**Русские страницы**

| Было | Стало |
|---|---|
| Результаты предварительные, клинической валидации нет, патентные записи — заявки, а не патенты. | фраза убрана<br>*README + [AT A GLANCE](../AT_A_GLANCE.ru.md), [ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Все результаты предварительные, клинической валидации нет. | фраза убрана<br>*README + [AT A GLANCE](../AT_A_GLANCE.ru.md), [ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Результаты предварительные, клинической валидации нет. | фраза убрана<br>*README + [AT A GLANCE](../AT_A_GLANCE.ru.md), [ECOSYSTEM](../ECOSYSTEM.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Results are preliminary, there is no clinical validation, and the patent entries are applications, not patents. | the sentence is removed<br>*README + [AT A GLANCE](../AT_A_GLANCE.ru.md), [ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| All results are preliminary, and no clinical validation exists. | the sentence is removed<br>*README + [AT A GLANCE](../AT_A_GLANCE.ru.md), [ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Results are preliminary and no clinical validation exists. | the sentence is removed<br>*README + [AT A GLANCE](../AT_A_GLANCE.ru.md), [ECOSYSTEM](../ECOSYSTEM.ru.md)* |

## Устаревшие цифры, цены и даты

**Почему.** Число, цена или дата больше не верны или не подтверждаются источником.

**Русские страницы**

| Было | Стало |
|---|---|
| **Контекст рынка.** Оборот мирового арт-рынка ≈ **$600 млрд / год**. | $59,6 млрд продаж в 2025 году, по отчёту Art Basel & UBS<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Потоки:** Платные курсы ($9–499), премиум-подписки ($5–50/​мес), сертификаты ($29–99), доля выручки авторам (30–70%). | Курсы стоят от 1 480 до 9 990 долларов; 80% автору и 20% платформе — когда продаётся работа внешнего автора, собственные курсы ASRP так не делятся<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Доказательство:** ~10 курсов в пилоте, инфраструктура прямых продаж готова. | 14 курсов в продаже, 1 в разработке (29 декабря 2026)<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **НЕ ПРОВЕРЕНО** · Оборот мирового арт-рынка составляет около $600 млрд в год | $59,6 млрд продаж в 2025 году, по отчёту Art Basel & UBS<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **ЗАЯВЛЕНО** · В Arcanum12th около 10 курсов в пилоте, инфраструктура прямых продаж готова, указаны диапазоны цен | 14 курсов в продаже, 1 в разработке (29 декабря 2026)<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| arcanum12th.education вернул 200; курсы и цены не перепроверялись | 14 курсов в продаже, 1 в разработке (29 декабря 2026)<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| **Market context.** Global art market turnover ≈ **$600 B / year**. | $59.6B of sales in 2025, by the Art Basel & UBS report<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Streams:** Paid courses ($9–499), premium subs ($5–50/​mo), certificates ($29–99), author revenue-share (30–70%). | Courses cost USD 1,480 to 9,990; 80% to the author and 20% to the platform when an outside author's work is sold, ASRP's own courses are not split this way<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Proof:** ~10 courses in pilot, direct-sales infrastructure ready. | 14 courses on sale, 1 in development (29 December 2026)<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **NOT VERIFIED** · Global art market turnover is about $600 B / year | $59.6B of sales in 2025, by the Art Basel & UBS report<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **STATED** · Arcanum12th has about 10 courses in pilot, direct-sales infrastructure ready, listed price ranges | 14 courses on sale, 1 in development (29 December 2026)<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| arcanum12th.education returned 200; courses and prices not re-checked | 14 courses on sale, 1 in development (29 December 2026)<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |

## Данные учеников

**Почему.** Сегодня школа не собирает генетику, ЭЭГ и анализы. Это план, и для него нужно отдельное согласие.

**Русские страницы**

| Было | Стало |
|---|---|
| Источники: курсы Arcanum12th (экстрасенсорное и расширенное когнитивное восприятие, ТОРО, бодибилдинг; при записи студенты загружают генетику, ЭЭГ, КГР, данные ВНС и анализы; загрузка данных заявлена, не проверена) и Arcanum12th\_BOT (дневник снов, биосенсорный поток, пользователи по всему миру; работает, заявлено). | То же описание; о данных сказано: в планах, только с отдельного согласия, сегодня ничего из этого не собирают<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| **НЕ ПРОВЕРЕНО** · Курсы Arcanum12th собирают сырые биологические данные учеников (генетика, ЭЭГ, кожно-гальваническая реакция, вегетативные метрики, медобследование), которые питают публикации, прогнозы GFS и токены GMS | ЗАЯВЛЕНО: сбор данных учеников — план, нужно отдельное согласие; сегодня ничего не собирают<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| **Пользовательская воронка:** Arcanum12th_​BOT + курсы Arcanum12th собирают сны и биосенсорные данные (генетика, ЭЭГ, кожно-гальваника, вегетативная нервная система) → GFS принимает → **Kapusta как субстрат рейтингов** мотивирует, стимулирует и фильтрует: точные прогнозы поднимают статус контрибьютора и начисляют больше Kapusta, неточные понижают статус → проверенные прогнозы публикуются на **ASRP.exchange / ASRP Market** → пользователи делают ставки → при исполнении выплаты распределяются между налогами, премиями команды, акционерами и вознаграждениями контрибьюторов. | Бот собирает сны сегодня; биосенсорные данные курсов — план с отдельным согласием. Остальная строка цела<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Sources: Arcanum12th courses (extrasensory and expanded cognitive perception, TORO, bodybuilding; students upload on enrolment genetics, EEG, GSR, ANS data and a medical workup; data upload stated, not verified) and Arcanum12th\_BOT (dream journal, biosensor stream, users worldwide; live, stated). | The same description; the data are "planned, only with separate consent; none of it is collected today"<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| **NOT VERIFIED** · Arcanum12th courses collect raw biological data from students (genetic analysis, EEG, skin-galvanic response, autonomic metrics, medical workup) that feeds publications, GFS forecasts and GMS tokens | STATED: collecting student data is planned and needs separate consent; nothing is collected today<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| **User funnel:** Arcanum12th_​BOT + Arcanum12th courses collect dream and biosensor data (genetic, EEG, electrodermal, autonomic nervous-system) → GFS ingests → **Kapusta rating substrate** motivates, stimulates and filters: accurate forecasts raise contributor status + credit more Kapusta, inaccurate ones lower status → validated forecasts publish to **ASRP.exchange / ASRP Market** → users place stakes → on fulfilment, payouts split across taxes, team premiums, shareholders, and contributor rewards. | The bot collects dreams today; biosensor data from courses are planned, with separate consent. The rest of the line stands<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |

## Состав команды

**Почему.** На странице отдельно представлены руководство на 30 декабря 2026 года и состав команды по редакции 2 декабря. Соавторы указаны у своих публикаций.

**Русские страницы**

| Было | Стало |
|---|---|
| **Состав авторов статьи отличается.** У статьи GMS/​GFS семь соавторов — четверо из Leadership Team выше плюс Влада Биловоденко (CRO по препринту), Алиреза Сепехри (CPO, Иран — по препринту) и Ирина Гривцова (центр «Стратегия», Томск). | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Старший AI-инженер — анализ исследований, репозитории, AI-пайплайны | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Ведущий Front-End разработчик | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Ведущий Backend разработчик | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Семь названных руководителей занимают указанные роли (CBE, CTO, CSO, SAIE, LFED, LBED, CEO) | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Указанная страница команды существует (200); её содержание с таблицей не сверялось | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Решение владельца от 19.12.2026 (основатель); страница команды и реестр Флориды повторно не читались | Состав на 19 декабря 2026 года (основатель); страница команды и реестр Флориды повторно не читались<br>*[TEAM](../TEAM.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| **Whitepaper authorship differs.** The GMS/​GFS whitepaper credits seven co-authors — the four Leadership Team members listed here, plus Vlada Bilovodenko (CRO, per preprint credit), Alireza Sepehri (CPO, Iran, per preprint credit) and Irina Grivtsova (Stress Relief Center "Strategy", Tomsk). | Valeria Ovseannicova (Founder, CBE), Mykhailo Kapustin (co-founder, CTO) and Denis Banchenko (Founder, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Senior AI Engineer — research analysis, repositories, AI pipelines | Valeria Ovseannicova (Founder, CBE), Mykhailo Kapustin (co-founder, CTO) and Denis Banchenko (Founder, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Seven named leaders hold the listed roles (CBE, CTO, CSO, SAIE, LFED, LBED, CEO) | Valeria Ovseannicova (Founder, CBE), Mykhailo Kapustin (co-founder, CTO) and Denis Banchenko (Founder, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Cited team page exists (200); its content was not compared with this table | Valeria Ovseannicova (Founder, CBE), Mykhailo Kapustin (co-founder, CTO) and Denis Banchenko (Founder, CEO)<br>*[TEAM](../TEAM.ru.md)* |
| Owner ruling of 2026-12-19 (Founder); the team page and the Florida registry were not re-read | As of 19 December 2026 (Founder); the team page and the Florida registry were not re-read<br>*[TEAM](../TEAM.ru.md)* |

## Статусы проверки

**Почему.** Утверждение проверили заново или оно изменилось, поэтому изменилась и строка о его подтверждении.

**Русские страницы**

| Было | Стало |
|---|---|
| **НЕ ПРОВЕРЕНО** · Один аккаунт даёт доступ ко всем сервисам (медиа, журнал, школа, бот, маркетплейс) | ЗАЯВЛЕНО: один аккаунт, ASRP ID, работает в СМИ, журнале, школе, боте и на арт-площадке<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| **НЕ ПРОВЕРЕНО** · Механизм рейтинга Kapusta (точность повышает статус, неточность снижает) описан в патентной заявке GFS | ЗАЯВЛЕНО: рейтинг — концепция проекта; текст заявки прочитан, в нём описана только награда за данные и подтверждённые совпадения<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Текст заявки GFS на этой странице отсутствует и не читался; репозиторий патентной заявки GFS приведён на странице «Исследования и IP» | ЗАЯВЛЕНО: рейтинг — концепция проекта; текст заявки прочитан, в нём описана только награда за данные и подтверждённые совпадения<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Данные графа: продажа нейроинтерфейса уже реализована · ✅ реализовано | об одной продаже нейроинтерфейса владелец сообщил в 2024 году, выплата не подтверждена · ⚠ со слов владельца, не проверено — Данные графа читают без страницы-рамки; статус не должен быть сильнее, чем на страницах: продажа известна со слов владельца, выплата не подтверждена<br>*graph/README* |
| Данные графа: · ✅ реализовано (пилоты со слов основателя) | · 🟡 заказы, отгрузки не было (со слов владельца, не проверено) — На странице graph/​MONEY_​FLOW те же продажи стоят как заказы без отгрузки, со слов владельца; «реализовано» этому противоречит<br>*graph/README* |
| Данные графа: "Реализованный партнёрский / комиссионный доход через | "Партнёрский / комиссионный доход со слов владельца (выплата не подтверждена) через — Данные графа читают без страницы-рамки; статус не должен быть сильнее, чем на страницах: продажа известна со слов владельца, выплата не подтверждена<br>*graph/README* |
| Данные графа: (читатель перешёл, купил, ASRP получила комиссию) | (по сообщению владельца 2024 года, читатель перешёл и купил, ASRP получила комиссию) — Данные графа читают без страницы-рамки; статус не должен быть сильнее, чем на страницах: продажа известна со слов владельца, выплата не подтверждена<br>*graph/README* |
| Данные графа: "Реализованные прямые продажи B2C/​B2B — DAAT-кристаллы (премиум-категория) через | "Прямые продажи B2C/​B2B со слов владельца, не проверено: заказы приняты, отгрузки не было — DAAT-кристаллы (премиум-категория) через — На странице graph/​MONEY_​FLOW те же продажи стоят как заказы без отгрузки, со слов владельца; «реализовано» этому противоречит<br>*graph/README* |
| Данные графа: (со слов основателя; название учреждения и имена не раскрываются)" | (со слов основателя, не проверено; название учреждения и имена не раскрываются)" — На странице graph/​MONEY_​FLOW те же продажи стоят как заказы без отгрузки, со слов владельца; «реализовано» этому противоречит<br>*graph/README* |
| Данные графа: "th-temporal": "Первичный патогенный фактор в UAP-смежной онкологии = темпоральная десинхронизация биологических процессов (НЕ классическое мутагенное повреждение); терапия = коррекция кинетики процессов, не цитотоксическое воздействие" | "th-temporal": "Гипотеза апрельской концепции 2026 года, данных и клинической работы нет: первичный патогенный фактор в UAP-смежной онкологии = темпоральная десинхронизация биологических процессов (НЕ классическое мутагенное повреждение); гипотеза предлагает коррекцию кинетики процессов, не цитотоксическое воздействие" — Лечебного действия никто не проверял; пометка о терапии у связи убрана, гипотеза названа гипотезой<br>*graph/README* |
| Данные графа: "ev-tg-forbes": "Broadcast-пост основателя (просмотры:288 · форварды:2) · названы индивидуальные носители DAAT Crystal из списка Forbes (имена не раскрыты)" | "ev-tg-forbes": "Broadcast-пост основателя (просмотры:288 · форварды:2) · названы индивидуальные носители DAAT Crystal из списка Forbes (имена не раскрыты; не проверено, ссылки на пост нет)" — На странице TRACK_​RECORD то же утверждение помечено «не проверено»; в данных графа пометки не было<br>*graph/README* |

**Английские страницы**

| Было | Стало |
|---|---|
| ✅ Formal exam done → Substantive pending | Formal exam done (11 December 2025) → Substantive pending: its start is not documented<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| **NOT VERIFIED** · One account gives access to every service (media, journal, school, bot, marketplace layer) | STATED: one account, ASRP ID, is used in the media, the journal, the school, the bot and the art marketplace<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| **NOT VERIFIED** · The Kapusta rating mechanism (accuracy raises status, inaccuracy lowers it) is described in the GFS patent application | STATED: the rating is the project's concept; the application was read and describes only a reward for data and confirmed matches<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| The GFS application text is not on this page and was not read; the GFS patent-application repository is linked on the Research and IP page | STATED: the rating is the project's concept; the application was read and describes only a reward for data and confirmed matches<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Данные графа: neurointerface sale already realised · ✅ realised | one neurointerface sale reported by the owner in 2024, payout not verified · ⚠ owner-reported, not verified — Данные графа читают без страницы-рамки; статус не должен быть сильнее, чем на страницах: продажа известна со слов владельца, выплата не подтверждена<br>*graph/README* |
| Данные графа: · ✅ realised (founder-disclosed pilots) | · 🟡 orders, nothing shipped (owner-reported, not verified) — На странице graph/​MONEY_​FLOW те же продажи стоят как заказы без отгрузки, со слов владельца; «реализовано» этому противоречит<br>*graph/README* |
| Данные графа: C("pub-1", "pj-inspira", "validates") | C("pub-1", "pj-inspira", "describes") — Исследование кристалла закрыто без опубликованных результатов, статья описывает прибор; слово validates обещало подтверждение, которого нет<br>*graph/README* |
| Данные графа: C("pj-daat-rs", "pj-daat", "validates") | C("pj-daat-rs", "pj-daat", "studies (closed, no results published)") — Исследование кристалла закрыто без опубликованных результатов, статья описывает прибор; слово validates обещало подтверждение, которого нет<br>*graph/README* |
| Данные графа: C("pub-1", "pj-daat", "validates respiratory biosensor in DAAT stack") | C("pub-1", "pj-daat", "describes the breathing device planned for the DAAT set") — Исследование кристалла закрыто без опубликованных результатов, статья описывает прибор; слово validates обещало подтверждение, которого нет<br>*graph/README* |
| Данные графа: C("or-nci", "pj-daat", "novel therapeutic technology submitted") | C("or-nci", "pj-daat", "named in a grant application (call cancelled)") — Лечебного действия никто не проверял; пометка о терапии у связи убрана, гипотеза названа гипотезой<br>*graph/README* |
| Данные графа: C("th-temporal", "pj-daat", "underpins (cancer therapeutic)") | C("th-temporal", "pj-daat", "underpins (hypothesis only)") — Лечебного действия никто не проверял; пометка о терапии у связи убрана, гипотеза названа гипотезой<br>*graph/README* |
| Данные графа: ("fund-affiliate","Affiliate / commission", "✅ realised", "Realised affiliate / commission income via | ("fund-affiliate","Affiliate / commission", "⚠ owner-reported, not verified", "Affiliate / commission income as reported by the owner (payout not verified) via — Данные графа читают без страницы-рамки; статус не должен быть сильнее, чем на страницах: продажа известна со слов владельца, выплата не подтверждена<br>*graph/README* |
| Данные графа: (reader clicked, purchased, ASRP received commission)") | (by the owner's 2024 account a reader clicked and purchased, and ASRP received a commission)") — Данные графа читают без страницы-рамки; статус не должен быть сильнее, чем на страницах: продажа известна со слов владельца, выплата не подтверждена<br>*graph/README* |
| Данные графа: ("fund-direct", "Direct sales (DAAT crystals)", "✅ realised", "Realised direct B2C/​B2B sales — DAAT crystals (premium tier) sold via | ("fund-direct", "Direct sales (DAAT crystals)", "🟡 orders, nothing shipped", "Direct B2C/​B2B sales as reported by the owner, not verified: orders taken, nothing shipped — DAAT crystals (premium tier) offered via — На странице graph/​MONEY_​FLOW те же продажи стоят как заказы без отгрузки, со слов владельца; «реализовано» этому противоречит<br>*graph/README* |
| Данные графа: "(founder-disclosed; institution and names not disclosed)"), | "(founder-disclosed, not verified; institution and names not disclosed)"), — На странице graph/​MONEY_​FLOW те же продажи стоят как заказы без отгрузки, со слов владельца; «реализовано» этому противоречит<br>*graph/README* |
| Данные графа: "Primary pathogenic factor in UAP-adjacent oncology = temporal desynchronization " | "Hypothesis of the April 2026 concept, no data and no clinical work: primary pathogenic factor in UAP-adjacent oncology = temporal desynchronization " — Лечебного действия никто не проверял; пометка о терапии у связи убрана, гипотеза названа гипотезой<br>*graph/README* |
| Данные графа: of biological processes (NOT classical mutagenic damage); therapy = correction " | of biological processes (NOT classical mutagenic damage); the hypothesis proposes correction " — Лечебного действия никто не проверял; пометка о терапии у связи убрана, гипотеза названа гипотезой<br>*graph/README* |
| Данные графа: description="Founder broadcast post (views:288 · forwards:2) — named DAAT Crystal individual wearers from Forbes list (names not disclosed)") | description="Founder broadcast post (views:288 · forwards:2) — named DAAT Crystal individual wearers from Forbes list (names not disclosed; not verified, the post is not linked)") — На странице TRACK_​RECORD то же утверждение помечено «не проверено»; в данных графа пометки не было<br>*graph/README* |

## Страница оценки: фактические поправки

**Почему.** Методика, итоги и структура страницы не менялись. Поправлены только факты.

**Русские страницы**

| Было | Стало |
|---|---|
| **Все цифры — потенциал, не реализованная стоимость.** Выручки нет, патенты не выданы, подписанных клиентов нет, и это не публичная офферта. | Патенты не выданы, подписанных договоров на лицензии НИОКР, с покупателями продуктов или с государством в архиве нет; контрактная разработка описана отдельно<br>*[VALUATION](../VALUATION.ru.md)* |
| Рыночная (AI-калиброванная) — сколько заплатил бы участник рынка сегодня; номинал человеческой команды — сколько те же активы стоили бы команде людей без AI (штатный эквивалент иерархии агентов, $114,7 млн/​год, — третья, ещё большая справочная база). | Штатный эквивалент — $122 731 000/​год по расчёту от 27 декабря 2026 года и $114,7 млн/​год по расчёту от 1 декабря<br>*[VALUATION](../VALUATION.ru.md)* |
| Ни одна не является рыночной ценой: нет выручки, выданных патентов и подписанных клиентов.* | Выручка на этой странице не зафиксирована; контрактная разработка описана отдельно<br>*[VALUATION](../VALUATION.ru.md)* |
| Контур **работает сегодня** (медиа живое, баннеры активны, магазин частично развёрнут). | В этом контуре баннеры работают; доля СМИ от продаж в разработке<br>*[VALUATION](../VALUATION.ru.md)* |
| **подписанных нет** | Договоры на лицензии НИОКР, с покупателями продуктов и с государством пока не подписаны<br>*[VALUATION](../VALUATION.ru.md)* |
| 10 шт. уже продано (заявлено); лист ожидания неизвестен — модель | 10 договоров или предоплат, со слов владельца, отгрузка впереди<br>*[VALUATION](../VALUATION.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| **Most figures are potential, not realized.** No patent is granted yet, no signed customer exists, and this is not a public offer. | No patent is granted; no signed R&D licence, product customer contract or state contract is on file; contract engineering is described separately<br>*[VALUATION](../VALUATION.ru.md)* |
| The market basis (AI-calibrated) is what a market participant would pay today; the human-team nominal basis is what the same assets would have cost a human team without AI (the staffing equivalent of the Agents Hierarchy, $114.7M/​year, is a third, even larger reference). | The staffing equivalent is $122,731,000 a year in the run of 27 December 2026 and $114.7M in the run of 1 December<br>*[VALUATION](../VALUATION.ru.md)* |
| Neither is a market price: there is no revenue, no granted patent and no signed customer yet.* | No revenue is recorded on this page; contract engineering is described separately<br>*[VALUATION](../VALUATION.ru.md)* |
| **running today** (media is live, banners active, store partially deployed). | Banners run; the media share of sales is in development<br>*[VALUATION](../VALUATION.ru.md)* |
| 10 units already sold stated; waitlist unknown — model | 10 contracts or prepayments, owner-stated, shipment pending<br>*[VALUATION](../VALUATION.ru.md)* |

## Ссылки на репозитории патентных заявок

**Почему.** Вместо ссылок на отдельные репозитории указаны номера заявок, а за карточками заявок страницы отсылают в Патентный хаб ASRP: так решил владелец репозитория 31 декабря 2026 года. Номера и стадии заявок остались.

**Русские страницы**

| Было | Стало |
|---|---|
| 🥗 **Body Food System** — репозиторий документации | номер заявки или регистрации вместо ссылки на репозиторий<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| 💓 **Inspira-X** — репозиторий патента · asrp.tech | номер заявки или регистрации вместо ссылки на репозиторий<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| репозиторий патента | номер заявки или регистрации вместо ссылки на репозиторий<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| репозиторий документации | номер заявки или регистрации вместо ссылки на репозиторий<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Все семь адресов denisbanchenko/​Kazpatent_* вернули 200 17.11.2026 | Номера, стадии и даты заявок без адресов репозиториев<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Публичные репозитории с документацией ниже. | Карточку каждой заявки ведёт Патентный хаб ASRP: все наши ссылки на патентные материалы ведут туда.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Заявление проекта; репозитории приведены, содержимое не читалось | Заявление проекта; карточки заявок ведёт Патентный хаб ASRP, тексты заявок не читались<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| 🥗 **Body Food System** — documentation repo | the number of the application or registration instead of a repository link<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| 💓 **Inspira-X** — patent repo · asrp.tech | the number of the application or registration instead of a repository link<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| patent repo | the number of the application or registration instead of a repository link<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| documentation repo | the number of the application or registration instead of a repository link<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| All seven denisbanchenko/​Kazpatent_* URLs returned 200 on 2026-11-17 | Numbers, stages and dates of the applications without repository addresses<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Public documentation repositories are listed below. | The card of every application is kept in the ASRP Patents Hub: all our links to patent material lead there.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Project statement; repositories linked, contents not read | Project statement; the cards of the applications are kept in the ASRP Patents Hub, the texts of the applications were not read<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |

## Слова о рецензировании

**Почему.** Внешнее рецензирование в журнале не задокументировано.

**Русские страницы**

| Было | Стало |
|---|---|
| ASRP.science для статей в рецензионном стиле | ASRP.science для научных статей<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| ASRP.science for peer-style articles | ASRP.science for research articles<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Peer-review teasers | ASRP.science for research articles<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |

## Опечатки

**Почему.** В слово попали буквы другого алфавита.

**Русские страницы**

| Было | Стало |
|---|---|
| мотивация继续 → больше данных → GFS | то же предложение с исправленным словом<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| Токен Капуста: эmission, fees, staking | то же предложение с исправленным словом<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| →launch: Kapusta эмитируется → | то же предложение с исправленным словом<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |

## Описание прежней обложки

**Почему.** Обложку заменили на новую, в стиле других репозиториев ASRP. Описание относилось к старой картинке.

**Русские страницы**

| Было | Стало |
|---|---|
| Шапка «Экосистема ASRP» нарисована как здание в разрезе. | описание новой обложки: обсерватория у озера и проекты-созвездия<br>*README* |
| Над линией улицы то, что построено: 4 работающих компонента (горящие золотые окна), 12 в разработке (голубые контуры) и 3 в планах (пунктирный верхний этаж), по данным проекта в docs/​ECOSYSTEM.ru.md, «Статус компонентов», 2026-Q2. | описание новой обложки: обсерватория у озера и проекты-созвездия<br>*README* |
| Сваи, уходящие в грунт, показывают, на чём это стоит: 5 открытых исследований и 11 публикаций и отчётов (реестр ASRP Research Hub, проверено 2026-12-21), 7 патентных заявок в 6 семействах, ни одна не выдана (6 национальных заявок в Казахстане и PCT/​KZ2026/​000010, считается отозванной), и 2 юрлица (ASRP LLC, Флорида, США; | описание новой обложки: обсерватория у озера и проекты-созвездия<br>*README* |
| ТОО ПНИР, Казахстан; британское юрлицо, ликвидированное в 2019 году, не считается). | описание новой обложки: обсерватория у озера и проекты-созвездия<br>*README* |
| Четыре двери на уровне улицы — 4 способа подключиться: партнёрство, поддержка, учёба, чтение. | описание новой обложки: обсерватория у озера и проекты-созвездия<br>*README* |

**Английские страницы**

| Было | Стало |
|---|---|
| ASRP Ecosystem header drawn as a building in section. | the description of the new cover: an observatory by a lake and the projects as constellations<br>*README* |
| Above the street line is what is built: 4 live components (lit gold windows), 12 in development (sky outlines) and 3 planned (dashed top floor), as stated by the project in docs/​ECOSYSTEM.md, Component Status, 2026-Q2. | the description of the new cover: an observatory by a lake and the projects as constellations<br>*README* |
| Piles going into the ground show what it rests on: 5 public studies and 11 publications and reports (ASRP Research Hub registry, checked 2026-12-21), 7 patent applications in 6 families, none granted (6 Kazakhstan national applications and PCT/​KZ2026/​000010, deemed withdrawn), and 2 legal entities (ASRP LLC, Florida, USA; | the description of the new cover: an observatory by a lake and the projects as constellations<br>*README* |
| TOO PNIR, Kazakhstan; the UK entity, dissolved in 2019, is not counted). | the description of the new cover: an observatory by a lake and the projects as constellations<br>*README* |
| Four doors at street level are the 4 ways to join: Partner, Support, Study, Read. | the description of the new cover: an observatory by a lake and the projects as constellations<br>*README* |

## Тексты, которые собирает программа

**Почему.** Строки приходят из общей памяти ASRP_All_Memory и обновляются вместе с ней.

<details><summary>Показать 40 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| **Факты в памяти.** Каждая цифра здесь ведёт к своему факту в общей памяти ASRP_​All_​Memory, со статусом и источником: Меценаты: около $165 тыс. от 22 названных меценатов · Меценаты: публичный список даёт $164,1 тыс. · Исследования: 14 в реестре Научного хаба · Семейства исследований: 8 · Публичные исследования: 5 из 14 · Публикации: 11 работ, 10 с DOI · Патентные заявки: 7 в 6 семействах (6 KZ + 1 PCT) · PCT/​KZ2026/​000010 считается отозванной с 12.05.2026 · Ни один патент не выдан: это заявки, а не патенты · Поданы исследователями как физическими лицами; уступка прав компании не задокументирована · Авторское право США: 3 регистрации (произведения, не патенты) · Денис Банченко: основатель и генеральный директор (CEO) · Михаил Капустин: сооснователь, CTO · Валерия Овсянникова: основатель, CBE · Работают: 4 компонента (собственный список проекта) · В активной разработке: 12 компонентов (собственная метка, не готовые продукты) · В планах: 3 компонента · DAAT: 10 кристаллов по контрактам/​предоплатам, не отгружены (со слов владельца, не проверено) · Шоколад: 60 плиток × €50 (со слов владельца, не проверено) · Модель: затратная база репозиториев $1,81 млн (затраты, не рыночная стоимость) · Модель: вычисленное ядро активов $1,28 млн (P50) · Модельный сценарий: базовый $4–6 млн · Модельный сценарий: верхний $10–22 млн, условный. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Создано `python3 tools/​check_​memory_​sync.py --write` из `docs/​data/​memory_​claims.json` и `docs/​data/​memory.json` (ASRP_​All_​Memory, коммит `a21cd43`, на 2026-12-24). | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Около $165k от 22 патронов (пожертвования) - раскрыто основателем, независимо не подтверждено. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| на страницах: README.ru.md, FUNDING.ru.md | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| на страницах: README.ru.md, ECOSYSTEM.ru.md | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Исследования сгруппированы в 8 семейств. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| На странице экосистемы названо 5 публичных исследований из 14 в ASRP Research Hub; остальные 9 закрыты. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| на страницах: README.ru.md, RESEARCH_​AND_​IP.ru.md | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Заявка PCT/​KZ2026/​000010 считается отозванной с 12 мая 2026 года. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Ни по одной заявке выдача патента не задокументирована; все они - заявки, а не патенты. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 3 связанные регистрации авторского права в США - это записи о произведениях, а не патенты. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| на страницах: README.ru.md, TEAM.ru.md | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 4 сервиса ASRP работают онлайн (по собственному списку проекта). | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| на страницах: README.ru.md | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 12 компонентов в разработке по метке самого проекта (это не готовые продукты). | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 3 компонента запланированы. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| По словам владельца, 10 кристаллов DAAT оформлены по договорам или предоплате по цене $3500 (3 из них ниже полной цены или на условиях предоплаты), ещё не отгружены; независимо не проверено. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Оценка четырёх сайтов - около $141 тыс. (замер контента и аналогии). | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Модель оценивает основные программные активы примерно в $1,28 млн (медиана; диапазон $0,49-2,22 млн). | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Повышающий сценарий модели $10-22 млн возможен только при выдаче патентов и заключении контрактов; это не прогноз, не цена сделки и не независимая оценка. | Та же цифра в новой редакции общей памяти<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| **Memory facts.** Each figure here links to its fact in the shared memory ASRP_​All_​Memory, with its status and source: Patrons: about $165k from 22 named patrons · Patrons: the public list adds up to $164.1k · Studies: 14 in the Research Hub registry · Study families: 8 · Public studies: 5 of 14 · Publications: 11 works, 10 with a DOI · Patent applications: 7 in 6 families (6 KZ + 1 PCT) · PCT/​KZ2026/​000010 deemed withdrawn on 12 May 2026 · No patent granted: applications, not patents · Filed by researchers as individuals; no assignment to the company documented · US copyrights: 3 registrations (works, not patents) · Denis Banchenko: Founder & CEO · Mykhailo Kapustin: co-founder, CTO · Valeria Ovseannicova: Founder, CBE · Components live: 4 (project's own list) · Components in active development: 12 (own label, not shipped products) · Components planned: 3 · DAAT: 10 crystals on contracts/​prepayments, shipment pending (owner-stated, not verified) · Chocolate: 60 bars × €50 (owner-stated, not verified) · Model: repositories' cost basis $1.81M (cost, not market value) · Model: computed asset core $1.28M (P50) · Model scenario: base $4–6M · Model scenario: upside $10–22M, conditional. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| Generated by `python3 tools/​check_​memory_​sync.py --write` from `docs/​data/​memory_​claims.json` and `docs/​data/​memory.json` (ASRP_​All_​Memory, commit `a21cd43`, as of 2026-12-24). | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| ASRP's site lists about $165k from 22 patrons as gifts; the figure is self-reported by the company. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| on: README.md, FUNDING.md | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| on: README.md, ECOSYSTEM.md | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| The studies fall into 8 study families. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| The ecosystem page names 5 public studies out of the 14 in the ASRP Research Hub; the other 9 are private. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| on: README.md, RESEARCH_​AND_​IP.md | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| The PCT application PCT/​KZ2026/​000010 is deemed withdrawn since 12 May 2026. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| No grant is documented for any of them; all are applications, not patents. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 3 related US copyright registrations - records of works, not patents. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| on: README.md, TEAM.md | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 4 ASRP services are live online (the project's own list). | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| on: README.md | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 12 components are in development by the project's own label (not shipped products). | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| 3 components are planned. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| The owner reports 10 DAAT crystals booked on contracts or prepayment at a list price of $3,500 (3 of them below full price or on prepayment terms), not yet shipped; not independently verified. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| An estimate puts the four websites at about $141k (content measurement and analogies). | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| A model estimates the core software assets at about $1.28M (median; range $0.49M-$2.22M). | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |
| An upside model scenario of $10-22M applies only if patents are granted and contracts are won; it is not a forecast, not a transaction price and not an independent valuation. | The same figure in the newer edition of the shared memory<br>*[MEMORY FACTS](../MEMORY_FACTS.ru.md)* |

</details>

## Короткая оговорка на главной

**Почему.** На главной остались три коротких пункта. Полный текст оговорки целиком стоит на странице «Партнёрство и условия».

**Русские страницы**

| Было | Стало |
|---|---|
| Этот репозиторий — **точка входа в экосистему ASRP**, а не реестр, архив прессы или оферта: записи об исследованиях ведутся в Научном хабе ASRP, патентные записи — в ASRP Patents Hub, а эта страница даёт на них ссылки. | Полный текст оговорки на этой странице<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Исследовательские гипотезы на подробных страницах, включая биомедицинские, остаются рабочими гипотезами, и эта страница не делает регуляторных утверждений и утверждений о клинической эффективности. | Полный текст оговорки на этой странице<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Подробные страницы написаны словами самого проекта, и местами они сильнее показанных доказательств; где именно, сказано в разделе «Статус подтверждений» в конце каждой страницы. | Полный текст оговорки на этой странице<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Полный текст примечаний — в разделе Партнёрство и условия. | Полный текст оговорки на этой странице<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| This repository is the **entry point to the ASRP ecosystem**, not a registry, press archive or offer: research records live in the ASRP Research Hub, patent records in the ASRP Patents Hub, and this page links them. | The full disclaimer is on this page<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Research hypotheses described in the detail pages, including biomedical ones, are working hypotheses, and this page makes no regulatory or clinical-efficacy claim. | The full disclaimer is on this page<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| The detail pages carry the project's own wording, which in places is stronger than the evidence shown; the "Evidence status" section at the end of each page says where. | The full disclaimer is on this page<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| The full notes are in Partnerships and terms. | The full disclaimer is on this page<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |

## Подписи, оглавления и указатели

**Почему.** Главная страница стала короткой, а разделы переехали на свои страницы. Сами тексты разделов целы; изменились подписи вроде «раздел ниже» и описания страниц в списке.

<details><summary>Показать 143 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| Для кого это: инвестор, партнёр, меценат, исследователь, медиа | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Все подробные страницы (17) | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| цифры из источников по 30 рынкам и страницы за ними; точки входа — в разделе Анализ рынков ниже | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Полный список: указатель документации. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **На этой странице:** Коротко · Где что лежит · Подтверждения · Статус компонентов · Исследования и патенты · Партнёрство · Пути к деньгам · Финансирование · Подробнее · Контакты | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **Исследования и доказательная база:** Научный хаб · Патентный хаб · 5 открытых исследований (список ниже) | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **Школа:** Тексты школы · Каталог курсов | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **Пресса и медиа:** Архив прессы · Медиакаталог | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **Общие знания:** Общая память | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| точка входа · Интерактивный граф | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Подробно: что где лежит | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Репозитории проверены на GitHub 2026-12-21. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| О проекте: один аккаунт, мета-кластер GMS, стратегический тезис | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Списки компонентов (собственные списки проекта, 2026-Q2): работает, в разработке, в планах, GMS, исследовательские репозитории | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Схемы таксономии и потоков денег | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Полная страница: Карта экосистемы и статус компонентов. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| № заявки · Статус · Публичный репо | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Аккредитации, регистрации и хронология подач | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Контакты — ниже; важные примечания и лицензия — на странице Партнёрство, контакты и условия. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Схемы ниже — собственные схемы проекта; по клику открывается раздел с клиентом, оффером, доказательством и каналом. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Воронки исследований (4 схемы) | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Воронки продуктов (4 схемы) | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Потоки финансирования, как считаются деньги, стек финансирования | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Уровни меценатства, текущие меценаты и способы поддержать: Источники финансирования и меценаты. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Каждый блок ниже раскрывается на месте и ведёт на свою полную страницу. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Стратегия аутрича и журнал случаев | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Записанные случаи: | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Конвейер контент-завода, перечень каналов с охватами и темы в прессе: Медиа-стратегия и каналы дистрибуции. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Частотная лестница и контент-завод | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Пять этапов вывода продуктов и R&D: Дорожная карта. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Этапы дорожной карты | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Цифры из источников по 30 рынкам: начните с хаба анализа рынков. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Точки входа в анализ рынков | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Блок только указывает на страницы и ничего не говорит об их выводах. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **Хаб анализа рынков (начать здесь)** | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Карта папки: docs/​market/. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Денис Банченко (основатель и генеральный директор (CEO)), Валерия Овсянникова (основатель), Михаил Капустин (CTO): Команда. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Номера в реестрах — в разделе Подтверждения. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Оговорка о структуре владения, бенефициарном контроле и корпоративной принадлежности — на полной странице: Юридические лица и публичная верификация. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Данные реестров по обоим юрлицам | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Потенциал, не реализовано; продажи со слов владельца; оговорки внутри → | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Оценка экосистемы: методы, диапазоны и оговорки | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Методы, диапазоны, источники и оговорки: docs/​VALUATION.ru.md · Оговорки. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Для сопровождающих: структура репозитория и пересборка | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| │ # эта витрина на двух языках | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| Пересобрать блок экосистемы, llms.txt и JSON-LD: `python3 tools/​build_​ecosystem.py`; выдержки: `python3 tools/​build_​readme_​excerpts.py`. | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| **Последнее обновление:** 2026-12-21 · ↑ Наверх · EN · RU | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*README* |
| ← Экосистема ASRP · Указатель документации · **Хаб анализа рынков** | Подпись не нужна: раздел стоит на своей странице, путь к нему — через «Что внутри» и «Все страницы»<br>*[MARKET ANALYSIS](../MARKET_ANALYSIS.ru.md)* |
| # Карта экосистемы ASRP — Карта сайта (указатель документации) | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Подробные страницы, на которые ведёт главный README. | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Статусы и цифры приведены на 2 квартал 2026, если не указана другая дата, и даны со слов проекта. | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| О проекте, стратегический тезис, ключевые кластеры, карта экосистемы, статус компонентов, мета-кластер GMS, исследовательские репозитории | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Научные статьи, исследования и патентные заявки (7 в 6 семействах, не выданы), аккредитации и регистрации, хронология эпох | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Florida LLC, ТОО ПНИР (адрес для патентной переписки), оговорка о владении и UBO | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Реверс UAP, плазма крови и гиперболический биомед, агроисследование, GFS | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| ASRP.art, ASRP.drift, ASRP.media, Arcanum12th, паттерн кросс-промо, ASRP.dance, ASRP.fashion, DAAT-кристаллы, GMS → Banchenko-Market | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| главное: вычисленное ядро активов $1,28 млн (P50) · затратная база репозиториев $1,81 млн · общая затратная база ≈$1,95 млн (оценка затрат на воссоздание, не рыночная стоимость; репо + веб $141 тыс.; середина ИС не включена) · номинал команды $2,62 млн · модельные сценарии оценки $4–6 млн база / $10–22 млн верх (внутренние модели, не независимая оценка и не рыночная цена), карта подсистем с учётом смежных репозиториев, методики, модель потенциальной годовой выручки, тендерный конвейер, прогноз краудфандинга, лестница роста, пограничные опционы, оговорки, источники | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Кейсы и доказательства (девять кейсов) | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Стратегия аутрича, контакты (не партнёрства): NSWC IHD, Cortical Labs, лаборатория Стэнфорда; журнал аутрича к инвесторам | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Источники финансирования, стек финансирования, текущие меценаты, поддержать | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Частотная лестница, медиа-стратегия, каналы дистрибуции, упоминания в прессе | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| хаб с точками входа ниже, 30 страниц рынков; все цифры из внешних источников | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Интерактивный генератор денег · техническое задание (ТЗ) | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Указатель публикаций | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Интерактивный граф · Заметки о потоках денег | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| интерактивный граф, его данные и генератор; заметки о потоках денег | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Архивный README, 2026-11-17 | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| прежняя версия README, сохранена для истории | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| `assets/​banner/`, `assets/​infographics/` и `assets/​icons/` создаются скриптом `tools/​build_​visuals.py` и вручную не правятся. | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| Страница `VALUATION.ru.md` оставлена как была: её широкие таблицы и картинки — исходные (в README показаны телефонные варианты этих картинок). | Новое описание той же страницы в списке «Все страницы»<br>*[README](../README.ru.md)* |
| **Чего эта страница не утверждает.** Признанная выручка не публикуется (расходы, маржа и денежный поток — тоже), подписанных контрактов B2B/​B2G нет, клинических и регуляторных утверждений нет. | **Деньги и договоры сегодня.** Тот же текст слово в слово, изменён только заголовок пункта<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Who this is for: investor, partner, patron, researcher, media | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| All detail pages (17) | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| sourced figures for 30 markets and the pages behind them; entry points in Market analysis below | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Full list: documentation index. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **On this page:** At a glance · Where things are · Proof points · Component status · Research and patents · Partnerships · Paths to money · Funding · More detail · Contact | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **Research and evidence:** Research Hub · Patents Hub · 5 public studies (list below) | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **School:** School texts · Courses catalogue | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **Press and media:** Press archive · Media catalogue | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **Shared knowledge:** Shared memory | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| entry point · Interactive graph | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Details: what lives where | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Repositories checked on GitHub on 2026-12-21. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| About ASRP: one account, GMS meta-cluster, strategic thesis | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Component lists (project's own, 2026-Q2): live, in development, planned, GMS, research repositories | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Taxonomy and money-flow diagrams | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Full page: Ecosystem map and component status. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| App № · Status · Public Repo | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Accreditations, registrations and the chronology of filings | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Contacts are below; the important notes and the license are in Partnerships, contacts and terms. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| The diagrams below are the project's own; click one to open the section with client, offer, proof and channel. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Research funnels (4 diagrams) | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Product funnels (4 diagrams) | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Funding streams, how money is counted, funding stack | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Patron tiers, current patrons and ways to support: Funding sources and patrons. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Each block below opens in place and links to its full page. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Engagement strategy and logged cases | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Content-factory pipeline, channel inventory with reach figures and press topics: Media strategy and distribution channels. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Frequency ladder and content factory | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Five-phase product and R&D rollout: Roadmap. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Roadmap phases | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Sourced figures for 30 markets: start at the Market analysis hub. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Entry points of the market analysis | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| This block only points to the pages and says nothing about their conclusions. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **Market analysis hub (start here)** | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Folder map: docs/​market/. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Denis Banchenko (Founder & CEO), Valeria Ovseannicova (Founder), Mykhailo Kapustin (CTO): Team. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Registry numbers are in Proof points. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| The ownership, UBO and corporate-affiliation disclaimer is on the full page: Legal entities and registry verification. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Registry data of both entities | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Potential, not realized; owner-stated sales; caveats inside → | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Ecosystem valuation: methods, ranges and caveats | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Methods, ranges, sources and caveats: docs/​VALUATION.md · Caveats. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| For maintainers: repository structure and rebuild | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| │ # this showcase, two languages | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| Rebuild the ecosystem block, llms.txt and the JSON-LD: `python3 tools/​build_​ecosystem.py`; the excerpts: `python3 tools/​build_​readme_​excerpts.py`. | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| **Last updated:** 2026-12-21 · ↑ Back to top · EN · RU | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*README* |
| ← ASRP Ecosystem · Documentation index · **Market analysis hub** | The caption is not needed: the section has its own page, reached through "What is inside" and "All pages"<br>*[MARKET ANALYSIS](../MARKET_ANALYSIS.ru.md)* |
| # ASRP Ecosystem Map — Site map (documentation index) | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Detail pages behind the front-page README. | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Statuses and figures are as of 2026-Q2 unless a date is given, and are stated by the project. | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| About, strategic thesis, core clusters, ecosystem map, component status, GMS meta-cluster, research repositories | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Scientific whitepapers, research and patent applications (7 in 6 families, not granted), accreditations and credentials, epochs timeline | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| each figure, patent, role and money claim beside its fact in ASRP_​All_​Memory: status, source, how we word it | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Florida LLC, ТОО ПНИР (patent-correspondence address), ownership / UBO disclaimer | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| ASRP.art, ASRP.drift, ASRP.media, Arcanum12th, cross-promotion pattern, ASRP.dance, ASRP.fashion, DAAT Crystals, GMS → Banchenko-Market | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| headline: computed asset core $1.28M (P50) · repositories' cost basis $1.81M · grand cost basis ≈$1.95M (estimated reconstruction cost, not a market value; repos + web $141K; | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| IP mid not included) · human-team nominal $2.62M · modelled valuation scenarios $4–6M base / $10–22M upside (internal models, not an independent valuation or a market price), subsystem map incl. sibling repositories, methodologies, modelled annual revenue, tender pipeline, crowdfunding forecast, uplift ladder, frontier options, caveats, sources | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Track record and case studies (nine cases) | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Engagement strategy, contacts (not partnerships): NSWC IHD, Cortical Labs, a Stanford laboratory; investor outreach log | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Funding sources, funding stack, current patrons, support | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Frequency ladder, media strategy, distribution channels, press mentions | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| hub with the entry points below, 30 per-market pages; all figures from external sources | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Interactive money engine · specification (TZ) | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Partnerships and contacts, important notes, license | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Whitepaper index | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Interactive graph · Money-flow notes | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| interactive graph, its data and generator; money-flow notes | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| Archived README, 2026-11-17 | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| earlier README version, kept for the record | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| `assets/​banner/`, `assets/​infographics/` and `assets/​icons/` are generated by `tools/​build_​visuals.py` and are not edited by hand. | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| **Check.** `tools/​mobile_​audit.py` lays every page out at 390 px in a local approximation of GitHub's rendering and reports tables and code blocks that scroll sideways and pictures whose text is too small; the result is in `qa/​mobile_​audit.md`. `VALUATION.md` is kept as it was: its wide tables and its figures are the originals (the README shows the phone twins of those figures). | A new description of the same page in the list "All pages"<br>*[README](../README.ru.md)* |
| **What this page does not claim.** No recognised revenue is published (costs, margin and cash flow are not published either), no B2B/​B2G contract is signed, no clinical or regulatory claims. | **Money and contracts today.** The same sentence word for word; only the label changed<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |

</details>

## Голос команды

**Почему.** 30 декабря 2026 года владелец репозитория попросил говорить на страницах от лица команды. Во фразах вида «со слов проекта», «проект заявляет», «собственный список проекта» слово «проект» заменено на «мы» и «наши данные». Даты, источники и оговорки о том, что независимо это не проверено, остались на месте.

<details><summary>Показать 38 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| - **Что есть сегодня.** 4 публичных сервиса в сети, 12 компонентов, которые проект относит к активной разработке, 3 в планах. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*README* |
| Подробные страницы написаны словами самого проекта, на 2 квартал 2026. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*README* |
| Что такое ASRP, как её части усиливают друг друга, стратегический тезис и зачем нужна эта точка входа — словами самого проекта. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*README* |
| Списки ниже — собственные списки проекта на 2 квартал 2026. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*README* |
| Бизнес-модель и научная основа ASRP задокументированы **семьёй публикаций на ResearchGate** — большинство до принятия прошли несколько отказов журналов (обычно 4–5, по словам проекта). | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*README* |
| со слов владельца, не проверено (данные самого проекта; платёжных документов в этом репозитории нет) | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*README* |
| **ЗАЯВЛЕНО** — утверждение самого проекта с публичной ссылкой, по которой может пройти читатель, повторно не проверялось; | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Утверждения этого раздела — собственные заявления проекта. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[LEGAL ENTITIES](../LEGAL_ENTITIES.ru.md)* |
| Проект заявляет, что указанное юрлицо, зарегистрированное в Республике Казахстан, является частью международной группы компаний ASRP (далее — «Группа»), включающей также юрлица и корпоративные структуры в **США** (бывшая компания в Великобритании ликвидирована в 2019 году). | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[LEGAL ENTITIES](../LEGAL_ENTITIES.ru.md)* |
| (1) открытая научная публикация (`Hyperbolic_​Field_​BloodPlasma_​Study`; сырые данные и анализ открыты; по словам проекта, В. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Овсянниковой из команды ASRP, со слов проекта; эффект не подтверждён) всплыл в момент хайпа; пересечение с работой Cortical Labs по биологическим субстратам | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[OUTREACH](../OUTREACH.ru.md)* |
| - **Что есть сейчас:** результатов не опубликовано; исследование ASRP_​Hyperbolic_​Field_​DAAT_​Crystal_​Study (закрытый репозиторий; стадия набора со слов проекта), патентные заявки KZ 2025/​1095.1 (ФБСГП) + KZ 2026/​0347.1 (ASRP.drift), не выданы. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| По словам проекта, в течение нескольких часов после публикации замечен заход в UAP-репозиторий с федерального IP-диапазона США, который проект относит к Министерству энергетики; это вывод проекта, министерство его не подтверждало. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Открытые материалы:** Репозиторий `Hyperbolic_​Field_​BloodPlasma_​Study` — поисковый пилот; по словам проекта, В. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Канал — канонический playbook аутрича ASRP (шаблон Cortical Labs):** (1) внутренняя компетенция выстроена (Валерия обучена протоколу) → (2) попытки воспроизведения (первичные провалы; по словам проекта, после длительного обучения протокол повторён; отдельный повторный прогон в репозитории исследования не задокументирован, эффект не подтверждён) → (3) сырые данные → анализ командой → (4) публикация на GitHub → (5) прямой аутрич к цели (Cortical Labs) — **без ответа** в первый раз → (6) ожидание профильного хайп-окна цели (анонс игры Cortical Labs на нейрон-кремниевой платформе DishBrain) → (7) **публикация репозитория как LinkedIn-контента в пик хайпа** → (8) цель выходит на связь → переговоры (соглашения нет, Q2 2026). | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Применимость к биологии — собственная интерпретация проекта, она не проверена. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **ЗАЯВЛЕНО** · По словам проекта, В. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| на странице нет; применимость цитируемой статьи к биологии — собственная интерпретация проекта | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - По словам проекта, в течение нескольких часов после публикации `UAP_​Reverse_​Engineering_​Study` замечен заход с федерального IP-диапазона США, который проект относит к сегменту **Министерства энергетики США / Лос-Аламосской национальной лаборатории** (та же институциональная цепочка, которая исторически заказывала симуляции на суперкомпьютерах IBM по UAP-adjacent исследованиям). | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| По словам самого проекта, это повтор протокола участником команды ASRP; отдельный повторный прогон в репозитории исследования не описан. | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| - Тактическое применение ядерного оружия — по словам проекта, ранний флаг совпал с последующими публичными событиями (прогноз с датой не опубликован). | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Hyperbolic_​Field_​BloodPlasma_​Study вернул 200 17.11.2026, репозиторий существует; сама репродукция — утверждение проекта | Та же фраза от лица команды: вместо «проект» сказано «мы», «наши данные»<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Stated by the project and linked, not re-checked: 11 publications and reports in the Research Hub (3 under ASRP's own 10.66082 imprint), 7 patent applications in 6 families (6 national in Kazakhstan, none granted; the ASRP.art PCT application was deemed withdrawn in May 2026), 3 US copyright registrations (works, not patents), two legal entities with registry numbers, community support of ≈$165 k from 22 named patrons (owner-reported, not verified; the itemised list sums to $164.1 k; gifts, not revenue). | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*README* |
| The detail pages carry the project's own wording, dated 2026-Q2. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*README* |
| What ASRP is, how its parts reinforce each other, the strategic thesis and why this entry point exists, in the project's own words. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*README* |
| "Active development" is the project's own label for components with a working prototype, a patent application (not granted) or an active pilot; it includes a YouTube channel and research-stage programmes, and it is not the same as a shipped product. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*README* |
| **STATED** = the project's own statement with a public link a reader can follow, not re-checked; | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| The statements in this section are the project's own. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[LEGAL ENTITIES](../LEGAL_ENTITIES.ru.md)* |
| The project states that the legal entity registered in the Republic of Kazakhstan is part of the international ASRP group of companies (the "Group"), which also includes legal entities and corporate structures in the **United States** (the former United Kingdom entity was dissolved in 2019). | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[LEGAL ENTITIES](../LEGAL_ENTITIES.ru.md)* |
| Ovseannicova of the ASRP team, as stated by the project; effect not confirmed) surfaced during the hype cycle; alignment with Cortical Labs' biological-substrate work | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[OUTREACH](../OUTREACH.ru.md)* |
| The project states that within hours of publication it saw access to the UAP repository from a U.S. federal IP range, which it attributes to the Department of Energy; this is an inference, and DoE has not confirmed it. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Its applicability to biology is the project's own interpretation and is not verified. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| none on this page; the cited paper's applicability to biology is the project's own interpretation | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| The status column of whitepaper/​README.md says so; the file is the project's own, journal pages not checked | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Numbers match the ASRP Research Hub; repositories are the project's own; no Kazpatent register record is linked and none was checked | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| - The project states that within hours of publishing `UAP_​Reverse_​Engineering_​Study` it observed access from a U.S. federal IP range, which it attributes to the **Department of Energy (DoE) / Los Alamos National Laboratory** segment (the same institutional track that historically commissioned IBM-supercomputer simulations on UAP-adjacent research). | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| By the project's own account this is a repeat of the protocol by an ASRP team member; the study repository does not document a separate repeat run. | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| - Tactical nuclear weapon use — the project states an early flag matched subsequent public events (no dated forecast published). | The same sentence in the team's voice: “we”, “our own” in place of “the project”<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |

</details>

## ТЗ основателя: возвращены его слова

**Почему.** 31 декабря 2026 года владелец репозитория попросил вернуть в схемы контуров слова технического задания от 1 декабря. Точная запись о заказах кристаллов стоит в примечании к странице и на странице «Коротко о главном».

**Русские страницы**

| Было | Стало |
|---|---|
| цензором → контур замкнулся | цензором → цикл замкнулся<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| (публичный, NDA-уровень) | (публичный, NDA-тир)<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| → 10 заказано (контракты/​предоплаты, | → 10 продано (заявлено, $35,000) — как в ТЗ от 1 декабря; сегодняшнее состояние заказов сказано в примечании к странице<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| ≤$35,000; отгрузка не произведена; | → 10 продано (заявлено, $35,000) — как в ТЗ от 1 декабря; сегодняшнее состояние заказов сказано в примечании к странице<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| → контур замкнулся: каждая публикация | → цикл замкнулся: каждая публикация<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| → выручка реинвестируется в | → доход реинвестируется в<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| → 10 ordered (contracts/​prepayments, | → 10 sold (stated, $35,000), as in the specification of 1 December; today's state of the orders is given in the note on the page<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| ≤$35,000; shipment pending; | → 10 sold (stated, $35,000), as in the specification of 1 December; today's state of the orders is given in the note on the page<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |

## ТЗ основателя: что изменили между 2 и 24 декабря

**Почему.** Эти правки сделаны до нынешней работы: уточнены статусы продаж и вводная фраза, таблицы стали списками, суммы записаны по-русски. Строка «было» — текст от 2 декабря 2026 года (коммит 284ece3).

**Русские страницы**

| Было | Стало |
|---|---|
| Экосистема ASRP генерирует выручку не по одной линии, а по восьми замкнутым контурам. | Экосистема ASRP задумана так, чтобы приносить выручку не по одной линии, а по восьми замкнутым контурам (это модель; признанная выручка не публикуется)<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| Сводная таблица всех потоков денег | Сводка всех потоков денег: таблица записана списком, чтобы помещалась на экране телефона<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| CPM/​CPC + affiliate % + ASRP.shop | CPM/​CPC + партнёрский % + ASRP.shop<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| (DARPA BAA, DoD primes, VA — $5–25M коридор за программу) | (DARPA BAA, DoD primes, VA — $5–25 млн коридор за программу): суммы записаны по-русски, то же сделано со строками «$5–25M за программу», «$1–10M», «$50K–$5M» и суммами первого года в сводке<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| 1 \| Кристалл DAAT \| Гиперболическое поле \| Продажа $3,500 + курс + сертификация \| 10 продано \| $35K stated | Статус: 10 заказано, отгрузка не произведена (со слов владельца, не проверено). Год-1 EV: ≤$35 тыс. заказов, не выручка<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| 7 \| Шоколад 19-канал \| Гиперболическое поле \| Продажа €50/​плитка \| 60 продано \| $3,2K stated | Статус: 60 заявлены как проданные (со слов владельца, не проверено). Год-1 EV: $3,2 тыс., не признанная выручка<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| The ASRP ecosystem generates revenue not along one line but through eight closed loops. | The ASRP ecosystem is designed to generate revenue not along one line but through eight closed loops (a model; no recognised revenue is published)<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |
| 1 \| DAAT Crystal \| Hyperbolic field \| Sale $3,500 + course + certification \| 10 sold \| $35K stated | Status: 10 ordered, shipment pending (owner-reported, not verified). Year-1 EV: ≤$35K of orders, not revenue<br>*[MONEY ENGINE TZ](../MONEY_ENGINE_TZ.ru.md)* |

## Другие страницы: что изменили между 2 и 24 декабря

**Почему.** Правки сделаны до нынешней работы. Строка «было» — текст от 2 декабря 2026 года (коммит 284ece3). Список пока неполный: записаны только строки, которые мы уже сверили.

**Русские страницы**

| Было | Стало |
|---|---|
| 🧪 Этап 1 · 0–3 месяца · Фиксация эффекта | 🧪 Этап 1 · 0–3 месяца — Проверка эффекта<br>*[ROADMAP](../ROADMAP.ru.md)* |

## Порядок представления команды и научная работа Валерии Овсянниковой

**Почему.** Валерия Овсянникова открывает список руководителей, Денис Банченко завершает его. Роль Валерии в исследованиях плазмы и дрожжей уточнена по описаниям самих работ. Для аграрной серии указано соавторство сводного отчёта. Авторство методики и воспроизведение всех трёх протоколов — разные утверждения. Порядок авторов публикаций сохранён.

**Русские страницы**

| Было | Стало |
|---|---|
| - **Кто за этим стоит.** Основатели: Денис Банченко (основатель и генеральный директор (CEO)) и Валерия Овсянникова (основатель). | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |
| CTO: Михаил Капустин. | Михаил Капустин, сооснователь и технический директор ASRP<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |
| Источник: asrp.tech/​ru/​team · Актуальные данные — на сайте. | Команда на сайте ASRP<br>*[TEAM](../TEAM.ru.md)* |
| Должность · Имя | Имя и должность указаны рядом с портретом.<br>*[TEAM](../TEAM.ru.md)* |
| Главный биомедицинский инженер — авторство и воспроизведение протоколов (плазма/​агро/​дрожжи) | Валерия Овсянникова — главный исследователь в работах по плазме и дрожжам и соавтор сводного отчёта о плазме, дрожжах и растениях.<br>*[TEAM](../TEAM.ru.md)* |
| Основатель, стратегия | Денис Банченко, основатель и генеральный директор, отвечает за стратегию развития ASRP.<br>*[TEAM](../TEAM.ru.md)* |
| Овсянникова — автор и воспроизводила протоколы по плазме, агро и дрожжам | Валерия Овсянникова — главный исследователь в работах по плазме и дрожжам и соавтор сводного отчёта о плазме, дрожжах и растениях.<br>*[TEAM](../TEAM.ru.md)* |
| **Факты в памяти.** Каждая цифра здесь ведёт к своему факту в общей памяти ASRP_​All_​Memory, со статусом и источником: Денис Банченко: основатель и генеральный директор (CEO) · Михаил Капустин: сооснователь, CTO · Валерия Овсянникова: основатель, CBE. | Валерия Овсянникова (основатель, CBE), Михаил Капустин (сооснователь, CTO) и Денис Банченко (основатель, CEO)<br>*[TEAM](../TEAM.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| - **Who is behind it.** Founders: Denis Banchenko (Founder & CEO) and Valeria Ovseannicova (Founder). | Valeria Ovseannicova (Founder, CBE), Mykhailo Kapustin (co-founder, CTO) and Denis Banchenko (Founder, CEO)<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |
| CTO: Mykhailo Kapustin. | Mykhailo Kapustin, co-founder and CTO of ASRP<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |
| Source: asrp.tech/​ru/​team · the live site is the source of truth. | Team on the ASRP website<br>*[TEAM](../TEAM.ru.md)* |
| Role · Name | Name and role appear beside each portrait.<br>*[TEAM](../TEAM.ru.md)* |
| Chief Biomedical Engineer — plasma/​agri/​yeast protocol authorship, reproduction | Valeria Ovseannicova is principal investigator in the plasma and yeast studies and co-author of the joint report on plasma, yeast and plants.<br>*[TEAM](../TEAM.ru.md)* |
| Founder, strategic direction | Denis Banchenko, founder and CEO, leads ASRP’s strategy.<br>*[TEAM](../TEAM.ru.md)* |
| Ovseannicova authored and reproduced the plasma, agri and yeast protocols | Valeria Ovseannicova is principal investigator in the plasma and yeast studies and co-author of the joint report on plasma, yeast and plants.<br>*[TEAM](../TEAM.ru.md)* |
| **Memory facts.** Each figure here links to its fact in the shared memory ASRP_​All_​Memory, with its status and source: Denis Banchenko: Founder & CEO · Mykhailo Kapustin: co-founder, CTO · Valeria Ovseannicova: Founder, CBE. | Valeria Ovseannicova (Founder, CBE), Mykhailo Kapustin (co-founder, CTO) and Denis Banchenko (Founder, CEO)<br>*[TEAM](../TEAM.ru.md)* |

## Карта денежных потоков и каталог публикаций

**Почему.** Мы отделили планы II квартала от действующих условий, уточнили стадии работ, роли участников и авторство оценок.

**Русские страницы**

| Было | Стало |
|---|---|
| Кампания Kickstarter-уровня под Inspira-X; донат-линк уже работает на `asrp.tech/​ru/​donate/​asrp` | В плане запусков указаны DAAT и Inspira-X с датами.<br>*graph/MONEY_FLOW* |
| Переговоры, соглашения нет: Cortical Labs (плазма крови) Q2 2026, со слов владельца; long-tail — производители нейроинтерфейсов, премиум-fashion-бренды, агрохолдинги | Последние сведения о переговорах относятся ко II кварталу. Соглашения нет.<br>*graph/MONEY_FLOW* |
| - 🎨 **ASRP.art** — художники → галереи → коллекционеры → аукционные дома платят за SPR-оценку; bottom-up к аукционным домам высшего эшелона (Phase-4, имена не раскрываются до контакта) · 🟡 active-dev | Платная SPR-оценка сохранена как план II квартала. Отдельно описана комиссия платформы 20% за продажу работы. Продажи не подтверждены.<br>*graph/MONEY_FLOW* |
| - 📰 **ASRP.media** — рекламодатели + Amazon-партнёрки платят через CPM/​CPC-баннеры и deep-link; одна партнёрская продажа нейроинтерфейса (со слов владельца) · ✅ активно (заявлено) | О партнёрской продаже сообщил владелец. Сведений об оплате рекламы нет.<br>*graph/MONEY_FLOW* |
| - 🎓 **Arcanum12th** — B2C-ученики платят $9–499 за курсы + $5–50/​мес подписки + $29–99 сертификаты; | Указаны нынешние цены 14 собственных курсов. Цены II квартала сохранены как план.<br>*graph/MONEY_FLOW* |
| 30–70% rev-share с авторами · 🟡 active-dev | 30–70% в плане II квартала. В новой модели внешнему автору полагается 80% после открытия продаж.<br>*graph/MONEY_FLOW* |
| - 💎 **DAAT Crystals** — премиум B2C + корпоративный wellness платят за стек кристалл+Inspira-X+нейроинтерфейс+ASRP.drift через asrp.tech / ASRPshop / сообщество Arcanum12th · 🟡 заказы/​предоплаты, отгрузка не произведена (со слов владельца, не проверено) | Указаны заказы без отгрузки и план исследования.<br>*graph/MONEY_FLOW* |
| - 🧘 **Global Mental System / Banchenko-Market** — конечные пользователи + контент-платформы + корпорации с GMS-программами платят комиссии транзакций Kapusta.money + комиссии биржи + сертификации Arcanum12th + премиум-подписки · 🟡 active-dev | Комиссии «Капусты» описаны как долгосрочный замысел.<br>*graph/MONEY_FLOW* |
| - 🔁 **ASRP.exchange / ASRP Market** — ставочники + держатели Ментальных Объектов + государства платят за прогнозы/​ставки + листинг/​сертификацию + B2G-подписки; расчёты в Kapusta.money · 🟡 active-dev | Расчёты через «Капусту» в планах.<br>*graph/MONEY_FLOW* |
| Tx-комиссии Kapusta + комиссии биржи + сертификации | Статус расчётов и комиссий уточнён.<br>*graph/MONEY_FLOW* |
| Запуск кампании Inspira-X на Kickstarter | Даты относятся к плану запусков.<br>*graph/MONEY_FLOW* |
| Руководящая команда (Ovseannicova, Kapustin, Bilovodenko, Savelev, Sepehri, Grivtsova, Banchenko) | В графе разделены действующее руководство, соавторы и участники прежнего состава.<br>*graph/README* |
| Большинство канонических работ до принятия прошли несколько отказов журналов (обычно 4–5, по словам проекта); все опубликованы в журналах, кроме статьи об Inspira-X, **опубликованной под собственным импринтом ASRP (ASRP Science)**, и **технического отчёта по BCI / нейроинтерфейсам**, выпущенного как отчёт (журнальная статья готовится). | Число отказов журналов приведено по нашему опыту.<br>*whitepaper/README* |
| Квантово-устойчивый расчётный слой; привязывает SPR-оценённые работы к торгуемой крипто-единице. | Уточнено, что это концепция. Токен не выпущен.<br>*whitepaper/README* |
| **Релевантность для ASRP (собственная интерпретация проекта, не проверено):** ASRP берёт формализм 3D-времени как математическую аналогию для своей **гипотезы темпоральной десинхронизации** в UAP-adjacent онкологии и для нотации кинетик T₊ / T₋ / Δt (каналы ускорения / замедления; см. раздел гипотезы в основном README). | «Наша собственная интерпретация» с оговоркой об отсутствии проверки.<br>*whitepaper/README* |

**Английские страницы**

| Было | Стало |
|---|---|
| Kickstarter-class campaign on Inspira-X; donate link live at `asrp.tech/​ru/​donate/​asrp` | The campaign plan dates both DAAT and Inspira-X.<br>*graph/MONEY_FLOW* |
| Talks, no agreement: Cortical Labs (blood plasma) Q2 2026, owner-reported; long-tail to neurointerface vendors, premium fashion brands, agri-holdings | Talks were last reported in Q2. No agreement.<br>*graph/MONEY_FLOW* |
| - 🎨 **ASRP.art** — artists → galleries → collectors → auction houses pay for SPR scoring; bottom-up to top-tier auction houses (Phase-4 targets, names withheld pre-contact) · 🟡 active-dev | Paid SPR scoring remains a Q2 proposal. The model separately allocates a 20% commission on sales. No sales are documented.<br>*graph/MONEY_FLOW* |
| - 📰 **ASRP.media** — advertisers + Amazon affiliates pay via CPM/​CPC banners + deep-links; one neurointerface affiliate sale (owner-reported) · ✅ active (stated) | One owner-reported affiliate sale. No record of payments by advertisers.<br>*graph/MONEY_FLOW* |
| - 🎓 **Arcanum12th** — B2C learners pay $9–499 courses + $5–50/​mo subs + $29–99 certs; | Current prices for 14 in-house courses. Q2 prices retained as plans.<br>*graph/MONEY_FLOW* |
| 30–70% rev-share with authors · 🟡 active-dev | The Q2 plan specified 30–70%. The new model allocates 80% to external authors once sales open.<br>*graph/MONEY_FLOW* |
| - 💎 **DAAT Crystals** — premium B2C + B2B corporate-wellness pay for crystal+Inspira-X+neurointerface+ASRP.drift stack via asrp.tech / ASRPshop / Arcanum12th community · 🟡 orders/​prepayments, shipment pending (owner-reported, not verified) | Orders, no shipment. The proposed study is identified as such.<br>*graph/MONEY_FLOW* |
| - 🧘 **Global Mental System / Banchenko-Market** — end-users + content platforms + GMS-program enterprises pay tx fees on Kapusta.money + exchange commissions + Arcanum12th cert fees + premium subs · 🟡 active-dev | Kapusta transaction fees remain a long-term proposal.<br>*graph/MONEY_FLOW* |
| - 🔁 **ASRP.exchange / ASRP Market** — bettors + Mental-Object holders + governments pay forecast/​stake fees + listing/​cert + B2G subscriptions; settled in Kapusta.money · 🟡 active-dev | Settlement in Kapusta is a long-term proposal.<br>*graph/MONEY_FLOW* |
| Tx fees on Kapusta + exchange commissions + cert fees | The status of settlement and transaction fees is qualified.<br>*graph/MONEY_FLOW* |
| Inspira-X Kickstarter campaign launch | The dates refer to planned launches.<br>*graph/MONEY_FLOW* |
| Leadership team (Ovseannicova, Kapustin, Bilovodenko, Savelev, Sepehri, Grivtsova, Banchenko) | Current leaders, co-authors and past team members are distinguished in the graph.<br>*graph/README* |
| Licences: the published articles in rows 3, 4, 5, 6 and 8 are under **CC BY**; for the others the project states **CC BY-NC-ND 4.0**, not checked against the publisher. | “We state” identifies ASRP as the source of the licence statement.<br>*whitepaper/README* |
| Quantum-resistant settlement layer; pegs SPR-valued works to a tradeable crypto unit. | Identified as a concept. No token has been issued.<br>*whitepaper/README* |
| **Relevance to ASRP (the project's own interpretation, not verified):** ASRP uses the 3D-time formalism as a mathematical analogy for its **temporal-desynchronization hypothesis** in UAP-adjacent oncology and for the T₊ / T₋ / Δt kinetics notation (acceleration / deceleration channels; see Primary pathogenic-factor hypothesis in the main README). | “Our own interpretation” with the verification caveat.<br>*whitepaper/README* |

## Навигация в анализе рынков

**Почему.** Ссылка на раздел для партнёров заменила общий указатель в пути к обзору. Заголовки и маршруты можно сверить постранично.

<details><summary>Показать 84 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **За пределами размера рынка** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **За пределами размера рынка**<br>*docs/market/BEYOND_MARKET_SIZE* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Проверка утверждений и сценарии** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Проверка утверждений и сценарии**<br>*docs/market/CLAIM_CHECKS_AND_SCENARIOS* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Дебаты по направлениям** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Дебаты по направлениям**<br>*docs/market/DIRECTION_DEBATES* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Направления экосистемы** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Направления экосистемы**<br>*docs/market/ECOSYSTEM_DIRECTIONS* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Шестнадцать выводов** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Шестнадцать выводов**<br>*docs/market/FINDINGS* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Методология** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Методология**<br>*docs/market/MARKET_METHODOLOGY* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Сегменты продуктов** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Сегменты продуктов**<br>*docs/market/PRODUCT_SEGMENTS* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Карта папки** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Карта папки**<br>*docs/market/README* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Оценка стоимости и реестры** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Оценка стоимости и реестры**<br>*docs/market/VALUATION_RECONCILIATION* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Целевые вертикали** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Целевые вертикали**<br>*docs/market/VERTICALS* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · **Реестры данных** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → **Реестры данных**<br>*docs/market/data/README* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Карта папки · **Страницы рынков** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Карта папки → **Страницы рынков**<br>*docs/market/markets/README* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Агрохолдинги: семена, защита растений, биостимуляторы** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Агрохолдинги: семена, защита растений, биостимуляторы**<br>*docs/market/markets/agri_inputs* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Искусственный интеллект** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Искусственный интеллект**<br>*docs/market/markets/ai* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Аквакультура и икра** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Аквакультура и икра**<br>*docs/market/markets/aquaculture_caviar* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Арт-рынок** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Арт-рынок**<br>*docs/market/markets/art_market* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Биоматериалы и мода** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Биоматериалы и мода**<br>*docs/market/markets/biomaterials_fashion* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Препараты плазмы крови и гемостаз** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Препараты плазмы крови и гемостаз**<br>*docs/market/markets/blood_plasma_biomed* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Велнес-носимые устройства и кристаллы** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Велнес-носимые устройства и кристаллы**<br>*docs/market/markets/cognitive_wearables_crystals* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Культивируемое мясо и клеточное питание** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Культивируемое мясо и клеточное питание**<br>*docs/market/markets/cultured_meat* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Оборонные НИОКР** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Оборонные НИОКР**<br>*docs/market/markets/defense_rd* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **БАД и нутриентные ингредиенты** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **БАД и нутриентные ингредиенты**<br>*docs/market/markets/dietary_supplements* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Цифровые медиа и реклама** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Цифровые медиа и реклама**<br>*docs/market/markets/digital_media_ads* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Электронная коммерция и краудфандинг** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Электронная коммерция и краудфандинг**<br>*docs/market/markets/ecommerce_crowdfunding* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Онлайн-образование** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Онлайн-образование**<br>*docs/market/markets/education_online* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Дрожжи и промышленная ферментация** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Дрожжи и промышленная ферментация**<br>*docs/market/markets/fermentation_yeast* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Прогнозирование и рынки предсказаний** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Прогнозирование и рынки предсказаний**<br>*docs/market/markets/forecasting_prediction* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Функциональные напитки для ЖКТ** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Функциональные напитки для ЖКТ**<br>*docs/market/markets/gut_health_beverages* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Биореакторы: спирулина, хлорелла, микроводоросли** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Биореакторы: спирулина, хлорелла, микроводоросли**<br>*docs/market/markets/microalgae* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Грибы и микопротеин** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Грибы и микопротеин**<br>*docs/market/markets/mushrooms_mycoprotein* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Нейротехнологии, нейроинтерфейсы и биогибридные вычисления** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Нейротехнологии, нейроинтерфейсы и биогибридные вычисления**<br>*docs/market/markets/neurotech_bci* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Персонализированное питание** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Персонализированное питание**<br>*docs/market/markets/personalized_nutrition* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Фарма и биопроизводство** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Фарма и биопроизводство**<br>*docs/market/markets/pharma* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Премиальный шоколад и какао** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Премиальный шоколад и какао**<br>*docs/market/markets/premium_chocolate* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Пробиотики** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Пробиотики**<br>*docs/market/markets/probiotics* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Научное издательство** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Научное издательство**<br>*docs/market/markets/scholarly_publishing* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Экономика сна и осознанные сновидения** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Экономика сна и осознанные сновидения**<br>*docs/market/markets/sleep_dream_economy* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Спортивное питание** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Спортивное питание**<br>*docs/market/markets/sports_nutrition* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **NFT, токенизированные активы и выпуск токенов** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **NFT, токенизированные активы и выпуск токенов**<br>*docs/market/markets/tokens_nft_crypto* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Вертикальные фермы** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Вертикальные фермы**<br>*docs/market/markets/vertical_farming* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Направления экосистемы · **Экономика велнеса, корпоративный велнес, нейрообратная связь** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Направления экосистемы → **Экономика велнеса, корпоративный велнес, нейрообратная связь**<br>*docs/market/markets/wellness_corporate* |
| ← Экосистема ASRP · Указатель документации · Хаб анализа рынков · Целевые вертикали · **Заживление ран (военное и гражданское)** | Экосистема ASRP → Партнёрам и меценатам → Хаб анализа рынков → Целевые вертикали → **Заживление ран (военное и гражданское)**<br>*docs/market/markets/wound_care* |

**Английские страницы**

| Было | Стало |
|---|---|
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Beyond market size** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Beyond market size**<br>*docs/market/BEYOND_MARKET_SIZE* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Claim checks and scenarios** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Claim checks and scenarios**<br>*docs/market/CLAIM_CHECKS_AND_SCENARIOS* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Direction debates** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Direction debates**<br>*docs/market/DIRECTION_DEBATES* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Ecosystem directions** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Ecosystem directions**<br>*docs/market/ECOSYSTEM_DIRECTIONS* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Sixteen findings** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Sixteen findings**<br>*docs/market/FINDINGS* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Methodology** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Methodology**<br>*docs/market/MARKET_METHODOLOGY* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Product segments** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Product segments**<br>*docs/market/PRODUCT_SEGMENTS* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Folder map** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Folder map**<br>*docs/market/README* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Valuation reconciliation** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Valuation reconciliation**<br>*docs/market/VALUATION_RECONCILIATION* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Target verticals** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Target verticals**<br>*docs/market/VERTICALS* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · **Data registers** | ASRP ecosystem → For partners and patrons → Market analysis hub → **Data registers**<br>*docs/market/data/README* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Folder map · **Market pages** | ASRP ecosystem → For partners and patrons → Market analysis hub → Folder map → **Market pages**<br>*docs/market/markets/README* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Agri-holdings: seeds, crop protection, biostimulants** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Agri-holdings: seeds, crop protection, biostimulants**<br>*docs/market/markets/agri_inputs* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Artificial intelligence** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Artificial intelligence**<br>*docs/market/markets/ai* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Aquaculture and caviar** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Aquaculture and caviar**<br>*docs/market/markets/aquaculture_caviar* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Art market** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Art market**<br>*docs/market/markets/art_market* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Bio-based materials and fashion** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Bio-based materials and fashion**<br>*docs/market/markets/biomaterials_fashion* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Blood plasma products and haemostasis** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Blood plasma products and haemostasis**<br>*docs/market/markets/blood_plasma_biomed* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Wellness wearables and crystals** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Wellness wearables and crystals**<br>*docs/market/markets/cognitive_wearables_crystals* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Cultured meat and cell-based nutrition** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Cultured meat and cell-based nutrition**<br>*docs/market/markets/cultured_meat* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Defense R&D funding** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Defense R&D funding**<br>*docs/market/markets/defense_rd* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Dietary supplements and nutrition ingredients** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Dietary supplements and nutrition ingredients**<br>*docs/market/markets/dietary_supplements* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Digital media and advertising** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Digital media and advertising**<br>*docs/market/markets/digital_media_ads* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **E-commerce and crowdfunding** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **E-commerce and crowdfunding**<br>*docs/market/markets/ecommerce_crowdfunding* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Online education** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Online education**<br>*docs/market/markets/education_online* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Yeast and industrial fermentation** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Yeast and industrial fermentation**<br>*docs/market/markets/fermentation_yeast* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Forecasting and prediction markets** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Forecasting and prediction markets**<br>*docs/market/markets/forecasting_prediction* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Gut-health functional beverages** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Gut-health functional beverages**<br>*docs/market/markets/gut_health_beverages* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Bioreactors: spirulina, chlorella, microalgae** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Bioreactors: spirulina, chlorella, microalgae**<br>*docs/market/markets/microalgae* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Mushrooms and mycoprotein** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Mushrooms and mycoprotein**<br>*docs/market/markets/mushrooms_mycoprotein* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Neurotechnology, BCI and biohybrid compute** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Neurotechnology, BCI and biohybrid compute**<br>*docs/market/markets/neurotech_bci* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Personalised nutrition** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Personalised nutrition**<br>*docs/market/markets/personalized_nutrition* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Pharma and bioprocess** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Pharma and bioprocess**<br>*docs/market/markets/pharma* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Premium chocolate and cocoa** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Premium chocolate and cocoa**<br>*docs/market/markets/premium_chocolate* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Probiotics** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Probiotics**<br>*docs/market/markets/probiotics* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Scholarly publishing** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Scholarly publishing**<br>*docs/market/markets/scholarly_publishing* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Sleep economy and lucid dreaming** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Sleep economy and lucid dreaming**<br>*docs/market/markets/sleep_dream_economy* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Sports nutrition** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Sports nutrition**<br>*docs/market/markets/sports_nutrition* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **NFTs, tokenised assets and token issuance** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **NFTs, tokenised assets and token issuance**<br>*docs/market/markets/tokens_nft_crypto* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Vertical farming** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Vertical farming**<br>*docs/market/markets/vertical_farming* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Ecosystem directions · **Wellness economy, workplace wellness, neurofeedback** | ASRP ecosystem → For partners and patrons → Market analysis hub → Ecosystem directions → **Wellness economy, workplace wellness, neurofeedback**<br>*docs/market/markets/wellness_corporate* |
| ← ASRP Ecosystem · Documentation index · Market analysis hub · Target verticals · **Wound care (military and civilian)** | ASRP ecosystem → For partners and patrons → Market analysis hub → Target verticals → **Wound care (military and civilian)**<br>*docs/market/markets/wound_care* |

</details>

## Условия участия в пилотных проектах

**Почему.** В редакции от 2 декабря 2026 года ASRP искала финансирование, помощь с внедрением и масштабированием. В основной ветке остались два последних пункта. Вернули финансирование пилотных проектов и ссылку на условия сотрудничества без передачи долей.

**Русские страницы**

| Было | Стало |
|---|---|
| Партнёров по внедрению, масштаб | Финансирование пилотных проектов и партнёров для внедрения и масштабирования технологий.<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Implementation partners, scale | Funding for pilot projects and partners to deploy and scale the technologies.<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |

## Условия первых заказов DAAT

**Почему.** По сообщению владельца, для трёх из десяти кристаллов указана цена ниже полной или условия предоплаты. Число скидок из этой записи установить нельзя. Источник — факт C19 в общем реестре.

**Русские страницы**

| Было | Стало |
|---|---|
| Коммерческая проверка спроса — со слов владельца, не проверено: 10 кристаллов DAAT заказаны по прейскурантной цене $3,5 тыс. (3 из 10 ниже полной цены) по контрактам/​предоплатам, отгрузка не произведена, и 60 плиток шоколада, облучённого 19-каналом, × €50 заявлены как проданные — см. | 3 из 10 ниже полной цены или на условиях предоплаты<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |
| DAAT Crystal: 10 шт. по прейскурантной цене $3 500 по контрактам/​предоплатам, отгрузка не произведена — не более $35 000, так как 3 из 10 ниже полной цены; шоколад, облучённый 19-каналом: 60 плиток × €50 (€3 000 ≈ $3 240), заявлены как проданные; о повторных покупках не сообщается | 3 из 10 ниже полной цены или на условиях предоплаты<br>*[FUNDING](../FUNDING.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Commercial validation is owner-reported, not verified: 10 DAAT crystals ordered at the $3,500 list price (3 of 10 below full price) under contracts/​prepayments, shipment pending, and 60 bars of 19-channel irradiated chocolate × €50 reported sold — see Valuation → Stated product sales and how money is counted. | 3 of 10 below full price or on prepayment terms<br>*[AT A GLANCE](../AT_A_GLANCE.ru.md)* |

## Сверка с исходной моделью и историей проектов

**Почему.** Восстановили намерения и наблюдения команды по редакциям апреля и 2 декабря 2026 года (284ece3). Сведения о переговорах и продажах привязаны к дате сообщения. Для исследования семян отделили наблюдение пилота от количественного испытания.

<details><summary>Показать 40 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| **НЕ ПРОВЕРЕНО** · Реклама ASRP.media (CPM / CPC) и партнёрка Amazon активны | Активно по данным ASRP за II квартал. Плата за размещение отделена от сообщения о партнёрской продаже.<br>*[FUNDING](../FUNDING.ru.md)* |
| на странице нет; данных о выручке и размещениях в репозитории нет | Активно по данным ASRP за II квартал. Плата за размещение отделена от сообщения о партнёрской продаже.<br>*[FUNDING](../FUNDING.ru.md)* |
| Ни одна из них не является наградой, сертификацией, контрактом или одобрением.** Это **доступ к порталу подачи заявок DARPA BAA (учётная запись для подачи предложений на оборонные R&D-конкурсы США; ни одно предложение ASRP не профинансировано)** и **регистрация в Tesla Business Program (программа для корпоративных клиентов, не аккредитация и не партнёрство)** — плюс патентные, авторско-правовые и рецензионные сигналы ниже. | Какие регистрации проверяет инвестор. Названы доступ к подаче и отслеживанию заявок DARPA BAA и регистрация в Tesla Business Program.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| DARPA-пункт даёт аутентифицированный доступ для подачи и трекинга предложений по BAA; это не merit-based награда и не должно подаваться как она. | Какие регистрации проверяет инвестор. Названы доступ к подаче и отслеживанию заявок DARPA BAA и регистрация в Tesla Business Program.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| - **НЕ ПРОВЕРЕНО** · B2B-лицензирование: переговоры с Cortical Labs без соглашения (плазма крови) | Во II квартале 2026 года ASRP сообщала об активных переговорах. По словам владельца, на тот момент соглашения не было.<br>*[FUNDING](../FUNDING.ru.md)* |
| Внешние реакции на публикации ASRP и воронка аутрича за ними (публично никем не подтверждены). | Путь от публикации до переговоров. Открытое исследование UAP служит примером работы по обратному проектированию.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| **Одна и та же воронка работает на каждый контакт:** исследования по реверс-инжинирингу (заявлено, не подтверждено) → открытый научный репозиторий → препринт/​журнальная публикация → волна LinkedIn-контента в момент профильного хайпа цели → комментарий или прямой аутрич → входящий отклик → двусторонняя переписка → переговоры. | Путь от публикации до переговоров. Открытое исследование UAP служит примером работы по обратному проектированию.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| **5 этапов — от научного доказательства к фарме и оборонке.** Это планы, а не обязательства: компании, названные в этапах 2–5, — цели; ни одна не соглашалась на пилот, партнёрство или совместные исследования. | Пять этапов. Компании из плана — предполагаемые участники, сотрудничество требует согласования.<br>*[ROADMAP](../ROADMAP.ru.md)* |
| - **ЗАЯВЛЕНО** · Модели сотрудничества с инвесторами без долей описаны (только информация) | ASRP открыта к сотрудничеству без передачи долей. Сохранена оговорка об отсутствии оферты.<br>*[FUNDING](../FUNDING.ru.md)* |
| **Доказательство механизма (со слов владельца, не проверено):** В ASRP.media размещён баннер на нейроинтерфейс; читатель перешёл по ссылке и купил; | В 2024 году владелец сообщил о покупке нейроинтерфейса через баннер и комиссии ASRP. Условия регулярных выплат отдельно.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| ASRP получила партнёрскую комиссию (сумма не опубликована). | В 2024 году владелец сообщил о покупке нейроинтерфейса через баннер и комиссии ASRP. Условия регулярных выплат отдельно.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| Это рабочий пример кросс-промо: одна непроверенная продажа иллюстрирует механизм, но не доказывает его в масштабе. | В 2024 году владелец сообщил о покупке нейроинтерфейса через баннер и комиссии ASRP. Условия регулярных выплат отдельно.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Доказательство:** `Hyperbolic_​Field_​Agricultural_​Study` (испытание спланировано; пилотные фотоотчёты предварительны и эффекта не доказывают). | Добавлена ссылка на наблюдение пилота. Сохранено ограничение фотоотчётов.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Cortical Labs** (corticallabs.com) — контакт, переговоры, соглашения нет (со слов владельца; | Активные переговоры во II квартале 2026 года, на тот момент без соглашения.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| Возможный вход через конкурсы DARPA BAA (у ASRP есть учётная запись на портале заявок; ни одна заявка не профинансирована) и смежный трек VA Gulf War Syndrome. | ASRP получила доступ к подаче заявок через портал DARPA BAA.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| **Это рабочий пример** в основе паттерна кросс-промо: одна продажа со слов владельца, не проверена, поэтому механизм проиллюстрирован, но не доказан. | Случай из сообщения владельца за 2024 год показывает механизм перекрёстного продвижения.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Cortical Labs Q2 2026 — переговоры, соглашения нет | Активные переговоры во II квартале 2026 года, на тот момент без соглашения.<br>*graph/MONEY_FLOW* |
| События, о которых сообщает проект. | Девять задокументированных случаев с оценкой источников по состоянию на 30 декабря 2026 года.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Большинство — со слов владельца и независимо не проверены; см. статус подтверждений ниже. | Девять задокументированных случаев с оценкой источников по состоянию на 30 декабря 2026 года.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| - **ЗАЯВЛЕНО** · Агроисследование: испытание спланировано, количественных результатов нет; пилотные фотоотчёты предварительны | В пилоте команда описала различия на четвёртый день. Количественное испытание спланировано.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| **NOT VERIFIED** · ASRP.media ads (CPM / CPC) and Amazon affiliate are active | Active as reported by ASRP in Q2. Advertising fees are distinct from the reported referral sale.<br>*[FUNDING](../FUNDING.ru.md)* |
| none on this page; no revenue or placement data in this repository | Active as reported by ASRP in Q2. Advertising fees are distinct from the reported referral sale.<br>*[FUNDING](../FUNDING.ru.md)* |
| None is an award, certification, contract or endorsement.** They are **DARPA BAA proposal-portal access (an account to submit proposals to U.S. defense R&D solicitations; no ASRP proposal has been funded)** and a **Tesla Business Program registration (a business-customer programme, not an accreditation or partnership)** — plus patent-office, copyright and peer-review signals below. | Prospective partners can check DARPA BAA access to submit and track proposals and Tesla Business Program registration.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| The DARPA item grants authenticated access to submit and track Broad Agency Announcement proposals; it is not a merit-based award and should not be presented as one. | Prospective partners can check DARPA BAA access to submit and track proposals and Tesla Business Program registration.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| - **NOT VERIFIED** · B2B licensing: talks with Cortical Labs, no agreement (blood plasma) | In Q2 2026 ASRP reported active licensing talks. The owner reported no agreement at that point.<br>*[FUNDING](../FUNDING.ru.md)* |
| External reactions to ASRP publications and the engagement funnel behind them (none confirmed publicly). | Publication, outreach and talks. The open UAP study illustrates the reverse-engineering work.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| **The same funnel drives every contact — reverse-engineering research (stated, not validated) → open scientific repository → preprint / journal publication → LinkedIn content wave timed to the target's own hype window → comment or direct outreach → inbound response → bilateral messaging → negotiation.** The three cases logged below (NSWC IHD, Cortical Labs, a Stanford University laboratory) are instances of this pipeline at different stages. | Publication, outreach and talks. The open UAP study illustrates the reverse-engineering work.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| **5 phases — from research proof-of-concept to pharma and defense-grade deployments.** Plans, not commitments: companies named in phases 2–5 are targets, and none has agreed to a pilot, partnership or joint research. | Five phases. Participation of the companies listed in the plan requires separate agreement.<br>*[ROADMAP](../ROADMAP.ru.md)* |
| - **STATED** · Non-equity investor co-operation models are described (information only) | ASRP is open to non-equity collaboration. The information is not an offer.<br>*[FUNDING](../FUNDING.ru.md)* |
| **Proof-of-mechanism (owner-reported, not verified):** ASRP.media ran a banner ad for a neurointerface device; a reader clicked through and completed a purchase; | In 2024 the owner reported a banner referral sale of a neural interface and commission for ASRP. Recurring income requires separate records.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| ASRP received the affiliate commission (amount not published). | In 2024 the owner reported a banner referral sale of a neural interface and commission for ASRP. Recurring income requires separate records.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| This is the worked example of the cross-promotion model: one unverified sale illustrates the mechanism; it does not prove it at scale. | In 2024 the owner reported a banner referral sale of a neural interface and commission for ASRP. Recurring income requires separate records.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Proof:** `Hyperbolic_​Field_​Agricultural_​Study` (trial designed; pilot photo reports are preliminary and do not prove an effect). | Added a link to the pilot observation while retaining the limits of photographic reports.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Cortical Labs** (corticallabs.com) — contact, talks, no agreement (owner-reported; | Active talks in Q2 2026, no agreement at that point.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| Possible entry through DARPA BAA solicitations (ASRP has a proposal-portal account; no proposal funded), VA Gulf War Syndrome adjacency. | ASRP has access to submit through the DARPA BAA portal.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| **This is the worked example** underpinning the Cross-Promotion Pattern: one owner-reported sale, not verified, so the mechanism is illustrated, not proven. | The owner’s 2024 account illustrates cross-promotion.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Cortical Labs Q2 2026 talks, no agreement | Active talks in Q2 2026, no agreement at that point.<br>*graph/MONEY_FLOW* |
| Events reported by the project. | Nine documented cases and ASRP’s assessment of external confirmation as of 30 December 2026.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Most are owner-reported and not independently verified; see the evidence status below. | Nine documented cases and ASRP’s assessment of external confirmation as of 30 December 2026.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| - **STATED** · Agricultural study: trial designed, no quantitative results; pilot photo reports are preliminary | The team reported a day-four observation in the pilot. A separate quantitative trial is planned.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |

</details>

## Устаревшее предупреждение о расхождениях переводов

**Почему.** Общее предупреждение ссылалось на три отметки прежней вёрстки. В двух версиях абзаца о назначении хаба смысл совпадает. Формулировки «без длинной переписки» и «without a 10-thread chat» сохранены.

**Русские страницы**

| Было | Стало |
|---|---|
| - **НЕ ПРОВЕРЕНО** · Три фрагмента (каждый помечен ⚠️ на этой странице) помечены как расходящиеся в английском и русском исходниках | Снята ссылка на три устаревшие отметки на странице.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Языковые версии различаются; см. отчёт по ссылке в пометках; расходящиеся формулировки не устранены | Снята ссылка на три устаревшие отметки на странице.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| - **NOT VERIFIED** · Three passages (each marked ⚠️ on this page) are marked as differing between the English and Russian source texts | Removed the reference to three obsolete flags on this page.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| The two language versions differ; see the report linked in the page notes; the differing wording was not resolved | Removed the reference to three obsolete flags on this page.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
