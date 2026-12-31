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

<details><summary>Показать 36 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| **НЕ ПРОВЕРЕНО** · Реклама ASRP.media (CPM / CPC) и партнёрка Amazon активны | Активно по данным ASRP за II квартал. Плата за размещение отделена от сообщения о партнёрской продаже.<br>*[FUNDING](../FUNDING.ru.md)* |
| на странице нет; данных о выручке и размещениях в репозитории нет | Активно по данным ASRP за II квартал. Плата за размещение отделена от сообщения о партнёрской продаже.<br>*[FUNDING](../FUNDING.ru.md)* |
| Ни одна из них не является наградой, сертификацией, контрактом или одобрением.** Это **доступ к порталу подачи заявок DARPA BAA (учётная запись для подачи предложений на оборонные R&D-конкурсы США; ни одно предложение ASRP не профинансировано)** и **регистрация в Tesla Business Program (программа для корпоративных клиентов, не аккредитация и не партнёрство)** — плюс патентные, авторско-правовые и рецензионные сигналы ниже. | Какие регистрации проверяет инвестор. Названы доступ к подаче и отслеживанию заявок DARPA BAA и регистрация в Tesla Business Program.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| DARPA-пункт даёт аутентифицированный доступ для подачи и трекинга предложений по BAA; это не merit-based награда и не должно подаваться как она. | Какие регистрации проверяет инвестор. Названы доступ к подаче и отслеживанию заявок DARPA BAA и регистрация в Tesla Business Program.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| - **НЕ ПРОВЕРЕНО** · B2B-лицензирование: переговоры с Cortical Labs без соглашения (плазма крови) | Во II квартале 2026 года ASRP сообщала об активных переговорах. По словам владельца, на тот момент соглашения не было.<br>*[FUNDING](../FUNDING.ru.md)* |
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

## Контекст и последовательность изложения

**Почему.** При повторной вычитке уточнили, о каком проекте идёт речь, кто его участники и какие результаты уже получены. Если несколько фраз переписаны вместе, показано соответствующее место новой редакции.

<details><summary>Показать 190 строк</summary>

**Русские страницы**

| Было | Стало |
|---|---|
| Интерактивный граф: 147 сущностей · 246 связей, в браузере (EN/​RU): кликни для изучения связей, фильтр по типу, поиск, экспорт в PNG; исходники — `graph/`. | Интерактивный граф — 147 сущностей · 246 связей.<br>*[WHERE THINGS ARE](../WHERE_THINGS_ARE.ru.md)* |
| - 🔬 **Наука** — Самоиздаваемый журнал (рецензирование не задокументировано), исследовательские репозитории, патентные заявки исследователей ASRP (7 в 6 семействах, ни одна не выдана) и 3 регистрации авторского права в США. | 🔬 Наука — Самоиздаваемый журнал, исследовательские репозитории, патентные заявки исследователей ASRP (7 в 6 семействах, ни одна не выдана) и 3 регистрации авторского права в США.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Самоиздаваемый научный журнал (рецензирование не задокументировано) | Самоиздаваемый научный журнал<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Это журнальные статьи, кроме **статьи об Inspira-X, опубликованной под собственным импринтом ASRP (ASRP Science)**, и **технического отчёта по BCI / нейроинтерфейсам**, выпущенного как отчёт (журнальная статья готовится). | Отдельно поясним статус статьи об Inspira-X, опубликованной под собственным импринтом ASRP (ASRP Science), и технического отчёта по BCI / нейроинтерфейсам.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Три флагманских работы — ниже; список ResearchGate (8 канонических работ с учётом разных версий — подмножество ResearchGate из 11 публикаций и отчётов Научного хаба ASRP, 10 с DOI) — в `whitepaper/​README.ru.md → Полный список публикаций`. | Список ResearchGate (8 канонических работ с учётом разных версий) — подмножество из 11 публикаций и отчётов Научного хаба ASRP, 10 с DOI.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| **Семь патентных заявок в шести семействах: шесть национальных заявок в Казпатент (Республика Казахстан) и одна заявка PCT (PCT/​KZ2026/​000010, считается отозванной с 12.05.2026); ни одна не выдана.** Заявители — сами изобретатели; уступка прав компании ASRP не задокументирована, «ТОО ПНИР» — адрес для патентной переписки. | Семь патентных заявок в шести семействах: шесть национальных заявок в Казпатент (Республика Казахстан) и одна заявка PCT (PCT/​KZ2026/​000010, считается отозванной с 12.05.2026); ни один патент не выдан. Заявители — сами изобретатели; уступка прав компании ASRP не задокументирована, «ТОО ПНИР» — адрес для патентной переписки.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Полный список публикаций: whitepaper/​README.ru.md. | Указатель ведёт на whitepaper/​README.ru.md и разделяет подборку ResearchGate и полный каталог хаба.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| ссылка с страница asrp.drift на asrp.tech | ссылка со страницы ASRP.drift на asrp.tech<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Самоиздаваемый журнал (рецензирование не задокументировано), регистрация DOI под собственным префиксом Crossref (это не индексация) | ASRP выпускает собственный журнал. Сведения о рецензировании рукописи 002 приведены на странице журнала отдельно.<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| У каждого направления своя воронка от исследования к выручке. | У четырёх исследовательских направлений разные заказчики, условия заключения договора и требования к результату.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| **ASRP — мультиюрисдикционная группа.** В текущий периметр входят два юрлица: операционный US LLC **ASRP LLC** (Флорида, с 2017) и **ТОО ПНИР** в Казахстане (Байконур, 2024) — адрес для патентной переписки. | ASRP — мультиюрисдикционная группа. В текущий периметр входят два юрлица.<br>*[LEGAL ENTITIES](../LEGAL_ENTITIES.ru.md)* |
| - **ЗАЯВЛЕНО** · ASRP.science — самоиздаваемый научный журнал (рецензирование не задокументировано) | ASRP выпускает собственный журнал. Сведения о рецензировании рукописи 002 приведены на странице журнала отдельно.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Ссылка asrp.science вернула 200; процесс рецензирования, выпуски и редколлегия на странице не показаны | ASRP выпускает собственный журнал. Сведения о рецензировании рукописи 002 приведены на странице журнала отдельно.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Все меценаты ниже дали согласие на публичное упоминание на `asrp.tech/​ru/​patrons`; список отражает публичный реестр. | 31 декабря владелец подтвердил согласие на публикацию имён и сумм на GitHub.<br>*[FUNDING](../FUNDING.ru.md)* |
| - **НЕ ПРОВЕРЕНО** · Все перечисленные меценаты согласились на публичное указание имени | 31 декабря владелец подтвердил согласие на публикацию имён и сумм на GitHub.<br>*[FUNDING](../FUNDING.ru.md)* |
| на странице нет; записи о согласии в репозитории нет | 31 декабря владелец подтвердил согласие на публикацию имён и сумм на GitHub.<br>*[FUNDING](../FUNDING.ru.md)* |
| **Не один канал — одна система.** Медиа-поверхность ASRP — это не набор независимых аккаунтов, а **кросс-платформенный контент-завод**, в котором у каждого проекта (ASRP.art, ASRP.science, ASRP.fashion, ASRP.drift, ASRP.media, Arcanum12th, GMS, Inspira-X, Kapusta.money, BFS) своё присутствие на каждой доступной платформе, а каналы оркестрированы под общую воронку открытия и монетизации. | Как связаны каналы ASRP. По плану редакции у каждого проекта (ASRP.art, ASRP.science, ASRP.fashion, ASRP.drift, ASRP.media, Arcanum12th, GMS, Inspira-X, Kapusta.money, BFS) будет свой канал на каждой доступной площадке.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| **Цель фан-аута:** Архитектура спроектирована так, чтобы фан-аутить каждый исходный ассет (1 исследовательское событие или 1 съёмка) в **≈11 автоматических единиц контента на ≈10 платформах** — 7 видеоединиц + 4 текстовых — через инструменты, не ручной постинг. | План выпуска материалов. Из одной съёмки или новости об исследовании мы планируем автоматически готовить около 11 материалов для примерно 10 площадок.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Long-form видео (YouTube, VK Video) и LinkedIn long-form посты идут отдельными, human-curated треками параллельно автоматическому фан-ауту. | Длинные видео для YouTube и VK Video и развёрнутые публикации для LinkedIn редакция будет готовить отдельно.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Конвейер намеренно tool-agnostic — нужны три класса инструментов; конкретный вендор в каждом слоте можно менять без перестройки архитектуры. | Для этой работы нужны три вида инструментов.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Ограничения платформ вынуждают использовать разные формы handle для одного и того же проекта — TikTok допускает `@asrp.tech` (точка разрешена), YouTube `@ASRPtech` (точка в handle запрещена), Facebook — путь `/asrp.tech/`, Telegram — `@ASRPtech`. | Например, основной аккаунт ASRP в TikTok называется @asrp.tech, в YouTube и Telegram — @ASRPtech.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Идентичность проекта — это **концепт**, а не handle: один и тот же ASRP.drift появляется как `asrp-drift` на одних площадках, `asrpdrift` на других, `asrp.drift` там, где это допустимо. | В зависимости от правил площадки имя ASRP.drift может выглядеть как asrp-drift, asrpdrift или asrp.drift.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Связь между handle поддерживается вручную в био каналов и в списке ниже. | Ссылки на связанные аккаунты мы обновляем вручную в описаниях каналов и в списке ниже.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| LinkedIn — **самый результативный отдельный канал** в стеке ASRP по трём причинам: (1) аудитория сама себя идентифицирует по роли и организации, что делает таргетинг prime-подрядчик/​академия/​инвестор прямолинейным; (2) каждый опубликованный кейс по умолчанию попадает к ЛПР — именно так открылись контакты с Cortical Labs, NSWC IHD и Stanford (контакты, не партнёрства) (см. раздел Динамика аутрича); (3) платформа поощряет экспертный long-form контент, что совпадает с исследовательским профилем ASRP. | Оценка результативности LinkedIn отнесена к команде ASRP и проиллюстрирована примером.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| ASRP держит **две компании на LinkedIn** плюс **группы по проектам** (`ASRP.art`, `ASRP.science`, и т.д.) — каждая работает как отдельная discovery-поверхность для своего сегмента. | На LinkedIn мы ведём две страницы компаний и группы отдельных проектов, в том числе ASRP.art и ASRP.science.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| **Матрица соцмедиа по подпроектам — у каждого направления есть (или будет) свой голос.** | Где читать и смотреть материалы ASRP<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Этот список — **инвентарь**; стратегия, оркестрирующая эти каналы, описана выше в разделе «Медиа-стратегия — единый контент-завод». | Реестр каналов и план публикаций описаны отдельно.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Cortical Labs — известная компания в биокомпьютерном секторе (не no-name; детали — в открытых источниках) | Cortical Labs — компания в области биовычислений, известная работами на стыке биологии и искусственного интеллекта.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Публикация `Hyperbolic_​Field_​BloodPlasma_​Study` на GitHub → LinkedIn-дистрибуция в момент профильного хайпа вокруг Cortical Labs | Публикация Hyperbolic_​Field_​BloodPlasma_​Study на GitHub → публикации в LinkedIn во время обсуждения нового проекта Cortical Labs<br>*[OUTREACH](../OUTREACH.ru.md)* |
| *Стратегия входа:* | Как команда ASRP начала общение с Cortical Labs<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Овсянникова повторила протокол, эффект не подтверждён) → (2) волна LinkedIn-контента в момент профильного хайпа Cortical Labs → (3) комментарий / прямой аутрич → (4) входящий отклик → (5) переговоры (соглашения нет). | Овсянникова повторила протокол, эффект не подтверждён) → (2) публикации в LinkedIn во время обсуждения проекта Cortical Labs → (3) комментарий или прямое обращение → (4) входящий отклик → (5) переговоры (соглашения нет).<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Датасет ASRP с фотографиями плазмы крови (протокол повторён В. | Отдельно описаны набор фотографий плазмы и попытка команды повторить исследование.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| *Вход ASRP:* | Действия ASRP<br>*[OUTREACH](../OUTREACH.ru.md)* |
| волна LinkedIn-контента + прямой аутрич | Действия ASRP. Мы опубликовали материалы в LinkedIn и обратились в компанию напрямую.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Двустороннее взаимодействие начато — двусторонняя переписка идёт | По сведениям ASRP, на момент отчёта стороны вели переписку.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| **Методика.** Каждая запись фиксирует публично наблюдаемый сигнал (комментарий, реакция, взаимодействие, входящее сообщение). | Что попадает в журнал. Мы фиксируем отклики на наши материалы, включая публичные комментарии, реакции и входящие сообщения.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Активные конвейеры аутрича (MJFF, компании клеточного мяса и т.д.) без пока публичной реакции — трекаются внутри и переносятся сюда при появлении публичного сигнала. | Другие обращения, в том числе в MJFF и компании по производству культивируемого мяса, учитываем внутри команды до появления публичного отклика.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| - **НЕ ПРОВЕРЕНО** · ASRP может предложить самоиздаваемый журнал (рецензирование не задокументировано) с регистрацией DOI под собственным префиксом Crossref (это не индексация), технологии из патентных заявок (патенты не выданы), пилотные проекты, реверс-инжиниринг, прогнозирование и биомедицину | ASRP выпускает собственный журнал. Сведения о рецензировании рукописи 002 приведены на странице журнала отдельно.<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Исследовательские пути (реверс-инжиниринг UAP, плазма крови / гиперболическая биомедицина, сельскохозяйственное исследование, GFS) — на странице Пути к деньгам: исследовательские треки. | Варианты финансирования исследований (обратное проектирование UAP, плазма крови / биомедицинские гипотезы, сельскохозяйственное исследование, GFS) — на странице Пути к деньгам: исследовательские направления.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| ASRP.art вводит новый измеримый слой — *Sensing Platform of Reactions* (SPR) — производящий объективные, воспроизводимые метрики реакции на произведения. | В первоначальной модели ASRP.art предлагалось ввести новый измеримый слой — Sensing Platform of Reactions (SPR) — производящий объективные, воспроизводимые метрики реакции на произведения.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| Отпечаток ментального состояния становится квантифицируемым атрибутом, дополняющим provenance. | По замыслу авторов, измеримый «отпечаток» состояния зрителя дополнил бы сведения о происхождении работы.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Оффер:** Объективная оценка через измерение отпечатка состояния сознания; позиционируется как **дополнительный слой оценки** (не как disruption-нарратив) — «как provenance, но для состояния». | Вместе с историей происхождения работы предполагалось показывать измеримый «отпечаток» состояния зрителя.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Канал:** Давление снизу (художники → галереи → публичные кейсы) → private-introductions через кураторов и advisory boards → пилотная интеграция 5–10 работ в аукционном потоке. | Начать с художников и галерей, опубликовать результаты, затем через кураторов и консультативные советы предложить аукционному дому провести пилот на 5–10 работах.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Таймлайн выкатки:** | Этапы запуска SPR по плану 2 квартала 2026 года<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Порядок атаки клиентов:** | В какой последовательности планируется обращаться к клиентам<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Как зайти в аукционный дом высшего эшелона за 4 шага:** | Как предложить крупному аукционному дому пилотный проект за 4 шага<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Давление снизу** — художники используют SPR → галереи продают с SPR → накапливаются публичные кейсы. | Провести пилот. Сопоставить продажи 5–10 работ с оценкой SPR и обычные продажи.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Публичные кейсы** — истории вида «работа выросла в цене после SPR» / «SPR объяснил ценность». | Опубликовать результаты. Проверить, выросла ли цена работы после применения SPR и помогли ли данные объяснить её ценность.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Private-подход** — через кураторов, директоров по продажам, advisory boards. | Обсудить предложение лично с кураторами, директорами по продажам и членами консультативных советов.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Пилот** — 5–10 работ с SPR-оценкой, в сравнении с обычными продажами. | Провести пилот. Сопоставить продажи 5–10 работ с оценкой SPR и обычные продажи.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| Если +X% к цене → мы внутри. | В пилоте предполагается проверить, вырастет ли цена продажи на X %.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Каждая единица контента — статья, интервью, видео, курс — несёт таргетированный баннер. | В исходной модели для каждой статьи, интервью, видеозаписи и курса предусмотрен тематический баннер.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| Этот паттерн применяется единообразно ко всем контентным каналам ASRP: каждый канал превращается в воронку либо прямых продаж, либо комиссионного дохода. | Баннеры в каналах ASRP могут вести к прямым продажам или к комиссионному вознаграждению за рекомендацию.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| Каналы: **ASRP.science, ASRP.media, YouTube, Arcanum12th, ASRP.art**. | Для ASRP.science, ASRP.media, YouTube, Arcanum12th и ASRP.art предложен один принцип.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Позиционирование.** Кристаллы DAAT — **не** оптический или эстетический продукт, это фокусирующий элемент стека когнитивного усиления (кристалл + нейродыхание Inspira-X + нейроинтерфейс + AI ASRP.drift). | Исследовательский замысел. В первоначальном плане авторы рассматривали кристалл DAAT в роли фокусирующего элемента системы когнитивного усиления, выходя за рамки оптического и эстетического применения (кристалл + нейродыхание Inspira-X + нейроинтерфейс + AI ASRP.drift).<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Доказательство:** Все 5 компонентов работают или в активной разработке; научная основа — в научных статьях; зонтичная страница на asrp.tech. | Все 5 компонентов работают или в активной разработке; научная основа — в научных статьях; обзор проекта на asrp.tech.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **У каждого направления есть конкретная воронка монетизации — не теория, а задокументированный путь от исследования к выручке.** | У четырёх исследовательских направлений разные заказчики, условия заключения договора и требования к результату.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Канал:** LinkedIn + прямые контакты + научные публикации + публичные репозитории, синхронизированные с хайп-окнами отрасли. | Мы открываем материалы исследований, публикуем статьи и обращаемся к специалистам напрямую и через LinkedIn, когда они обсуждают близкую тему.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Этот же алгоритм применяется для каждого оборонного/​биотех-трека — см. диаграмму воронки аутрича. | Так же мы обращаемся к специалистам в оборонной промышленности и биотехнологиях — см. диаграмму воронки аутрича.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Оффер:** Высокосигнальные прогнозы на основе распределённых биосенсоров (поток данных из Arcanum12th_​BOT **не является опциональным** — без бота GFS не работает) и открытых данных окружающей среды. | Получать прогнозы с высоким отношением сигнала к шуму на основе распределённых биосенсоров (поток данных из Arcanum12th_​BOT не является опциональным — без бота GFS не работает) и открытых данных окружающей среды.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| На больших данных механизм даёт (а) точные прогнозы, (б) высокоточные биологические датчики, (в) надёжность системы — всё описано в патентной заявке GFS (патент не выдан). | По замыслу авторов, на больших объёмах данных механизм должен обеспечить (а) точные прогнозы, (б) высокоточные биологические датчики, (в) надёжность системы — всё описано в патентной заявке GFS (патент не выдан).<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Доказательство:** Исторические прогнозы с ранними флагами по геополитическим событиям — **два нетривиальных прогноза сейчас на траектории исполнения: (a) риск применения тактического ядерного оружия, (b) сигнал контакта с внеземной цивилизацией**. | По сообщению команды, два ранее записанных прогноза о риске применения тактического ядерного оружия и о сигнале контакта с внеземной цивилизацией поначалу сочли фантастическими.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Оба изначально расценивались как фантазия; текущий геополитический контекст показывает постепенную сходимость к обоим (см. раздел Кейсы). | По сообщению команды, оба прогноза поначалу сочли фантастическими.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| У каждой страницы есть английская пара (`*.md`). | У каждой страницы есть английская версия (.md), меню раздела вверху и ссылки на соседние страницы внизу.<br>*[README](../README.ru.md)* |
| **Что это за страница.** Результат рейда иерархии агентов по всем репозиториям экосистемы (17 локальных клонов измерены 2026-12-01, см. | Для оценки по репозиториям они изучили 17 локальных клонов по состоянию на 2026-12-01.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Оценка → Карта репо): аналитические корпуса прошли каждый репозиторий и подготовили рекомендации — что чинить, что строить и как каждая правка влияет на оценку. | Ниже перечислены предложенные исправления и доработки, а также их возможное влияние на оценку стоимости.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Приоритеты: 🔴 высокий (блокирует стоимость), 🟡 средний (повышает стоимость), 🟢 низкий (гигиена). | 🔴 Высокий приоритет означает, что проблема мешает реализовать стоимость проекта. 🟡 Средний приоритет получили улучшения, способные повысить оценку. 🟢 Низкий приоритет означает обычное обслуживание репозитория.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Принятое направление теперь является графом доказательств, а не отклонённым плоским постером: | Для «Генератора денег» команда выбрала интерактивную схему вместо статичного плаката.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Рейд выполнен иерархией агентов ASRP: по-репозиторные аналитические корпуса прошли локальные клоны (размеры, git-история, структура, классы контента), оценочный корпус оценил влияние каждой находки, ревизионный корпус утвердил список. | Разбор репозиториев и оценка их вклада в экосистему описаны отдельно.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Измерения за каждым числом живут в docs/​valuation/​data/. | Ссылка на перечень исходных измерений ведёт к docs/​valuation/​data/​manifest.json.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| **Цели аутрича по ядру платформы гиперболической полевой модуляции. | Это цели аутрича, а не партнёры и не клиенты».<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| Названные компании — цели, к которым ASRP может обратиться: ни одна не является партнёром, клиентом или участником переговоров, если в строке не сказано иное, и ни одна названная компания не одобряет ASRP** (коммерческая рамка: *модуляция биологического отклика / кинетика* — треки ускорения / замедления / заживления тканей). | Если в записи не указано иное, компания не является партнёром или клиентом ASRP и переговоров с ней нет.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| - 🇨🇿 **Чешский партнёр по пицца-мясу** — контакт есть (вход через существующие отношения) | 🇨🇿 Чешский партнёр по производству мясной начинки для пиццы — мы уже знакомы и можем обсудить новое направление сотрудничества.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| Позиционирование: **не** «прирост мышечной массы напрямую», а **улучшение усвоения белка, ускоренное восстановление, оптимизация метаболизма**. | Можно ли улучшить усвоение белка, ускорить восстановление и оптимизировать обмен веществ?<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| BFS объединяет генетику + микробиом + модуляцию биологического отклика в адаптивный персональный слой питания. | В проекте Body Food System (BFS) мы предлагаем учитывать генетические данные, состав микробиома и индивидуальный биологический отклик, чтобы адаптировать рекомендации по питанию к потребностям человека.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| - Когда Cortical Labs анонсировала свою нейрон-игру и вокруг неё поднялся хайп, ASRP разместила плазменное исследование как контент в LinkedIn. | Когда Cortical Labs анонсировала игру на основе нейронных вычислений, мы опубликовали в LinkedIn ссылку на исследование плазмы крови.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Cortical Labs вышла на связь; переговоры, соглашения нет (со слов владельца; последний апдейт: Cortical Labs рассматривает исследование). | По словам владельца, Cortical Labs откликнулась и на момент последнего сообщения изучала материалы.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| - В ASRP.media размещён баннер на нейроинтерфейс внутри смежного редакционного контента; читатель перешёл по баннеру и завершил покупку; | В 2024 году владелец сообщил, что читатель ASRP.media перешёл по баннеру в статье на близкую тему и купил нейроинтерфейс.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| ASRP получила партнёрскую комиссию (со слов владельца; сумма и запись не опубликованы). | О получении комиссии сообщил владелец. Сумма и запись о выплате не опубликованы.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Экосистема ASRP и её модель монетизации базируются на **семье публикаций на ResearchGate**, подготовленных ядром команды ASRP. | В публикациях на ResearchGate основная команда ASRP описывает научную программу и модель её финансирования.<br>*whitepaper/README* |
| Ниже — три флагманских саммари, затем полный список публикаций и карта соответствия разделов статей разделам маркетингового README. | Начнём с трёх публикаций об устройстве GMS и GFS, финансировании исследований и сновидениях.<br>*whitepaper/README* |
| Все канонические публикации ASRP на ResearchGate, дедуплицированные по версиям (препринт / расширенная / журнальная), — это **подмножество ResearchGate** (8 работ). | Таблица охватывает 8 работ на ResearchGate.<br>*whitepaper/README* |
| Всего Научный хаб ASRP перечисляет **11 публикаций и отчётов** (10 с DOI; | В нём 11 публикаций и отчётов, у 10 есть DOI, в том числе у 3 с префиксом ASRP 10.66082.<br>*whitepaper/README* |
| Отсортированы по дате (новые первые). | Работы приведены от новых к более ранним.<br>*whitepaper/README* |
| Все опубликованы, **кроме технического отчёта по BCI / нейроинтерфейсам** — сейчас выпущен как отчёт (журнальная статья готовится); статья по Inspira-X издана самим ASRP Science (DOI 10.66082/​asrp-2026-001). | Отдельно указан статус технического отчёта о BCI и статьи об Inspira-X в собственном журнале.<br>*whitepaper/README* |
| Канонический topic | Работа · Авторы · Версии · Статус<br>*whitepaper/README* |
| Порядок и роли — по препринту октября 2024. | Их роли указаны по препринту.<br>*whitepaper/README* |
| На живом сайте (asrp.tech/​ru/​team) операционная команда указана иначе; расхождение не разобрано. | Состав команды на сайте ASRP отличается, причины расхождения мы не уточняли.<br>*whitepaper/README* |
| Упорядочено **Валерия Овсянникова первая, Денис Банченко последний** по указанию CEO для всех таблиц репо (21.04.2026). | По принятому 21.04.2026 решению генерального директора в таблицах этого репозитория первой указана Валерия Овсянникова, последним — Денис Банченко.<br>*whitepaper/README* |
| Исходный порядок авторства в препринте сохранён в записи ResearchGate. | Порядок авторов в самой работе приведён на ResearchGate.<br>*whitepaper/README* |
| Эта секция намеренно вынесена **за пределы коммерческих документов** (README, инвестор-колода, питчи галереям / аукционам / партнёрам). | Мы сознательно оставили его за пределами коммерческих материалов, включая README и презентации для инвесторов, галерей, аукционных домов и партнёров.<br>*whitepaper/README* |
| Она здесь, потому что принадлежит научно-философской дуге статьи. | Далее мы рассматриваем философский вопрос, возникший при обсуждении статьи.<br>*whitepaper/README* |
| Внешняя литература, которую ASRP цитирует рядом со своими гипотезами о гиперболическом поле и темпоральной десинхронизации; её применимость к ним — собственная интерпретация ASRP, она не проверена. | Мы рассматриваем их в связи с собственными гипотезами о гиперболическом поле и временной десинхронизации.<br>*whitepaper/README* |
| **Не авторства ASRP** — внешняя литература, релевантная направлениям, которые ASRP развивает. | Ниже приведены работы о материалах с гиперболической дисперсией и математической модели времени.<br>*whitepaper/README* |
| На этой странице собрано то, что реестры содержат по этому рынку: цифры из источников со статусом, ключевые игроки, противоположные точки зрения, зафиксированные пробелы в данных и, где они написаны, выводы для ASRP, помеченные как суждение, а не данные. | Для каждого рынка указана его связь с проектом ASRP, объяснены коды реестра и дата анализа исходных утверждений.<br>*docs/market/markets/agri_inputs* |
| Страница для тех, кому нужны данные по одному рынку в одном месте; у каждой цифры есть идентификатор строки реестра. | Для каждого рынка указана его связь с проектом ASRP, объяснены коды реестра и дата анализа исходных утверждений.<br>*docs/market/markets/agri_inputs* |
| Конкретные события, доказывающие, что экосистема не на бумаге. | Общую оценку заменили хронологией и описанием отдельных случаев с датами и источниками.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |

**Английские страницы**

| Было | Стало |
|---|---|
| Interactive graph: 147 entities · 246 connections, in the browser (EN/​RU): click to explore relationships, filter by type, search, export PNG; source `graph/`. | In the browser (EN/​RU), click to explore relationships, filter by type, search or export PNG.<br>*[WHERE THINGS ARE](../WHERE_THINGS_ARE.ru.md)* |
| - 🔬 **Science** — self-published journal (peer review not documented), research repositories, patent applications by ASRP researchers (7 in 6 families, none granted) and 3 US copyright registrations. | 🔬 Science — self-published journal, research repositories, patent applications by ASRP researchers (7 in 6 families, none granted) and 3 US copyright registrations.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Self-published scientific journal (peer review not documented) | Self-published scientific journal<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| They are journal articles except the **Inspira-X article, self-published under ASRP's own imprint (ASRP Science)**, and the **BCI / Neural-Interfaces Technical Report**, issued as a report (a journal article is in preparation). | Two works followed a different route — the Inspira-X article, self-published under ASRP's own imprint (ASRP Science), and the BCI / Neural-Interfaces Technical Report, issued as a report.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Three flagship works are summarised below; the ResearchGate list (8 canonical works, including multiple versions — the ResearchGate subset of the ASRP Research Hub's 11 publications and reports, 10 with a DOI) lives in `whitepaper/​README.md → Complete publication list`. | The ResearchGate list (8 canonical works, including multiple versions) is a subset of the ASRP Research Hub's 11 publications and reports, 10 with a DOI.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Complete publication list: whitepaper/​README.md. | The publication index links to whitepaper/​README.md and distinguishes the ResearchGate list from the hub catalogue.<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Linked from asrp.drift page on asrp.tech | Linked from the ASRP.drift page on asrp.tech<br>*[RESEARCH AND IP](../RESEARCH_AND_IP.ru.md)* |
| Self-published journal (peer review not documented), DOI registration under our own Crossref prefix (not indexing) | ASRP publishes its own journal. The journal page gives the evidence for review of manuscript 002 separately.<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Each direction has its own funnel from research to revenue. | Four potential contracts are described separately, with the evidence each prospective customer would need.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| **ASRP operates as a multi-jurisdiction group.** The two legal entities currently in scope are: the U.S. operational **ASRP LLC** (Florida, active since 2017), and **ТОО ПНИР** in Kazakhstan (Baikonur, 2024), which serves as the address for patent correspondence. | ASRP operates as a multi-jurisdiction group. The two legal entities currently in scope are the U.S. operational company ASRP LLC (Florida, registered in 2017) and ТОО ПНИР in Kazakhstan (Baikonur, 2024), which serves as the address for patent correspondence.<br>*[LEGAL ENTITIES](../LEGAL_ENTITIES.ru.md)* |
| - **STATED** · ASRP.science is a self-published scientific journal (peer review not documented) | ASRP publishes its own journal. The journal page gives the evidence for review of manuscript 002 separately.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| Link asrp.science returned 200; no review process, issues or editorial board shown on this page | ASRP publishes its own journal. The journal page gives the evidence for review of manuscript 002 separately.<br>*[ECOSYSTEM](../ECOSYSTEM.ru.md)* |
| All patrons listed below have consented to public attribution on `asrp.tech/​ru/​patrons`; this list mirrors that public registry. | On 31 December the owner confirmed consent to publishing names and amounts on GitHub.<br>*[FUNDING](../FUNDING.ru.md)* |
| - **NOT VERIFIED** · All listed patrons consented to public attribution | On 31 December the owner confirmed consent to publishing names and amounts on GitHub.<br>*[FUNDING](../FUNDING.ru.md)* |
| none on this page; no consent record in this repository | On 31 December the owner confirmed consent to publishing names and amounts on GitHub.<br>*[FUNDING](../FUNDING.ru.md)* |
| **Not one channel — one system.** ASRP's media surface is not a collection of independent accounts; it is a **cross-platform content factory** in which every project (ASRP.art, ASRP.science, ASRP.fashion, ASRP.drift, ASRP.media, Arcanum12th, GMS, Inspira-X, Kapusta.money, BFS) has its own presence on every available channel, and the channels are orchestrated to feed a single discovery-and-monetisation funnel. | How ASRP’s channels fit together. Under the editorial plan, every project (ASRP.art, ASRP.science, ASRP.fashion, ASRP.drift, ASRP.media, Arcanum12th, GMS, Inspira-X, Kapusta.money, BFS) will have a presence on every available platform.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| **Fan-out target:** the architecture is designed to fan out every raw asset (1 research event or 1 shoot) into **≈11 automated content units across ≈10 platforms** — 7 video-class + 4 text-class — via tooling, not manual posting. | Publishing plan. We plan to automate the production of about 11 pieces for roughly 10 platforms from one recording or research update.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Long-form video (YouTube, VK Video) and LinkedIn long-form posts are produced on separate, human-curated tracks alongside the automated fan-out. | Editors will produce longer videos for YouTube and VK Video and in-depth LinkedIn posts separately.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| The pipeline is intentionally tool-agnostic — three tooling classes are required; the specific vendor in each slot can change without breaking the architecture. | We can switch suppliers in any category without changing the rest of the process.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Platform restrictions force different handle forms for the same project — TikTok accepts `@asrp.tech` (dot allowed), YouTube uses `@ASRPtech` (no dot allowed in handle), Facebook group paths use `/asrp.tech/`, Telegram uses `@ASRPtech`. | ASRP uses @asrp.tech on TikTok, @ASRPtech on YouTube and Telegram, and the path /asrp.tech/ on Facebook.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| A project's identity is the **concept**, not the handle — the same ASRP.drift appears as `asrp-drift` on some platforms, `asrpdrift` on others, `asrp.drift` on platforms that permit it. | Depending on the platform, ASRP.drift might appear as asrp-drift, asrpdrift or asrp.drift.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Linking between handles is maintained manually in channel bios and in this list to provide canonical cross-references. | We update the cross-links in channel profiles and the list below by hand.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| LinkedIn is the **highest-yield single channel** in the ASRP stack for three reasons: (1) the audience self-identifies by role and organisation, making prime-contractor/​academic/​investor targeting straightforward; (2) every published case lands in front of decision-makers by default — this is how the Cortical Labs, NSWC IHD and Stanford contacts all opened (contacts, not partnerships) (see Outreach Dynamics); (3) the platform rewards expert long-form content, which matches ASRP's research-heavy material. | The team identifies LinkedIn as its most effective individual channel and gives an example.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| ASRP maintains **two LinkedIn company pages** plus **per-project groups** (`ASRP.art`, `ASRP.science`, etc.) — each acts as an independent discovery surface for a different segment. | We maintain two LinkedIn company pages and project groups, including ASRP.art and ASRP.science, where we discuss our work with specialist audiences.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| **Per-subproject social media matrix — each line of work has (or will have) its own voice.** | Where to read and watch ASRP’s work<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| This list is the **inventory** — the strategy that orchestrates these channels is described above in Media Strategy — Unified Content Factory. | The channel inventory and the publication plan are described separately.<br>*[MEDIA AND CHANNELS](../MEDIA_AND_CHANNELS.ru.md)* |
| Cortical Labs — established biocomputing company (well-known in the biological-AI sector; not a no-name actor — details publicly discoverable) | Cortical Labs, a biocomputing company known for its work at the intersection of biology and AI.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| GitHub publication of `Hyperbolic_​Field_​BloodPlasma_​Study` → LinkedIn content distribution aligned with Cortical Labs' own sector hype window | GitHub publication of Hyperbolic_​Field_​BloodPlasma_​Study → LinkedIn posts during public discussion of a Cortical Labs project<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Ovseannicova repeated the protocol, effect not confirmed) → (2) LinkedIn content wave during Cortical Labs' own hype window → (3) comment / direct outreach → (4) inbound response → (5) talks (no agreement). | Ovseannicova repeated the protocol, effect not confirmed) → (2) LinkedIn posts during discussion of the Cortical Labs project → (3) comment / direct outreach → (4) inbound response → (5) talks (no agreement).<br>*[OUTREACH](../OUTREACH.ru.md)* |
| ASRP blood-plasma photograph dataset (protocol repeated by V. | A dataset of plasma photographs and the team’s replication attempt are described separately.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| *ASRP entry:* | ASRP’s approach<br>*[OUTREACH](../OUTREACH.ru.md)* |
| LinkedIn content wave + direct outreach | ASRP’s approach. We posted the material on LinkedIn and contacted the company directly.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Two-way engagement initiated — bilateral messaging active | According to ASRP, correspondence was ongoing at the time of the report.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| **Methodology.** Each entry captures an observable public signal (a comment, like, engagement, or documented inbound). | What the log covers. We record responses to our work, including public comments, reactions and incoming messages.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| Active outreach pipelines (MJFF, cultured-meat companies, etc.) with no public reaction yet are tracked internally and promoted here when a public signal appears. | Other approaches, including those to MJFF and cultured meat companies, are tracked internally until there is a public response.<br>*[OUTREACH](../OUTREACH.ru.md)* |
| - **NOT VERIFIED** · ASRP can offer a self-published journal (peer review not documented) with DOI registration under our own Crossref prefix (not indexing), technology from patent applications (not granted), pilot projects, reverse engineering, forecasting and biomedical work | ASRP publishes its own journal. The journal page gives the evidence for review of manuscript 002 separately.<br>*[PARTNERSHIPS AND TERMS](../PARTNERSHIPS_AND_TERMS.ru.md)* |
| Research-driven paths (UAP reverse engineering, blood plasma / hyperbolic biomed, agricultural study, GFS) are in Paths to Money: Research Tracks. | Funding options for research (UAP reverse engineering, blood plasma / biomedical hypotheses, agricultural study, GFS) are in Paths to Money: Research Tracks.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| ASRP.art introduces a new measurable layer — *Sensing Platform of Reactions* (SPR) — producing objective, reproducible reaction metrics for artworks. | The original ASRP.art plan proposed a new measurable layer — Sensing Platform of Reactions (SPR) — producing objective, reproducible reaction metrics for artworks.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| Mental-state imprinting becomes a quantifiable attribute, complementing provenance. | Mental-state imprinting would become a quantifiable attribute, complementing provenance.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Offer:** Objective scoring via consciousness-state imprinting measurement; positioned as **an additional valuation layer** (not a market-disruption narrative) — "like provenance, but for state". | planned; it describes viewers' reactions and is not a valuation.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Channel:** Bottom-up pressure (artists → galleries → public cases) → private introductions via curators / advisory boards → pilot integration with 5-10 works in auction flow. | Start with artists and galleries, publish the results, then ask curators and advisory boards for introductions to auction houses for a pilot involving 5-10 works.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Go-to-Market rollout:** | Proposed rollout of SPR in the Q2 2026 plan<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Target-customer order:** | Proposed order of contact with prospective customers<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Top-tier auction house — 4-step entry:** | A 4-step proposal for a pilot with a major auction house<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Bottom-up pressure** — artists use SPR → galleries sell with SPR → public cases accumulate. | Start with artists and galleries. Invite artists to use SPR and galleries to present the works to buyers and document sales.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Public cases** — stories like «work rose in value after SPR» / «SPR explained the value». | Publish the findings. Check whether the sale price rose after the use of SPR and whether the data helped explain the work’s value.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Private outreach** — via curators, sales directors, advisory boards. | Discuss the proposal privately with curators, sales directors and advisory board members.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Pilot** — 5–10 works, SPR-scored, compared to normal sales. | Run a pilot. Compare sales of 5–10 works assessed with SPR against regular sales.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| If +X% price → we are in. | The proposed pilot tests whether the selling price increases by X%.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Every piece of content — article, interview, video, course — carries a targeted banner. | The original plan calls for a relevant banner in every article, interview, video and course.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| This pattern applies consistently across **ASRP.science, ASRP.media, YouTube, Arcanum12th, ASRP.art** — every content channel becomes a funnel for either own-product sales or commission income. | The same principle applies across ASRP.science, ASRP.media, YouTube, Arcanum12th and ASRP.art.<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Positioning.** DAAT crystals are **not** an optical or aesthetic product — they are the focusing element of a cognitive-enhancement stack (crystal + Inspira-X neurobreath + neurointerface + ASRP.drift AI). | Research proposal. Beyond optical and aesthetic uses, the original plan considered the DAAT crystal as a focusing element in a proposed cognitive enhancement system (crystal + Inspira-X neurobreath + neurointerface + ASRP.drift AI).<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| - **Proof:** All 5 components live or in active development; scientific foundation in the whitepapers; | All 5 components live or in active development; scientific foundation in the whitepapers;<br>*[PATHS TO MONEY PRODUCTS](../PATHS_TO_MONEY_PRODUCTS.ru.md)* |
| **Each direction has a concrete monetization funnel — not theory, but a documented route from research to revenue.** | Four potential contracts are described separately, with the evidence each prospective customer would need.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Channel:** LinkedIn + direct intros + scientific publications + public repositories timed to industry hype windows. | We share public research repositories and papers with specialists directly and through LinkedIn when they are discussing a related topic.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Channel — canonical ASRP engagement playbook (Cortical Labs template):** (1) internal capability built (Valeria trained on the protocol) → (2) reproduction attempts (initial failures; by the project's account the protocol was later repeated after extended training; the study repository documents no separate repeat run, and no effect is confirmed) → (3) raw data → analysis by team → (4) public GitHub repository published → (5) direct outreach to target (Cortical Labs) — **no response** initially → (6) wait for target's own hype-window (Cortical Labs' DishBrain neuron-silicon game announcement) → (7) **post repository as LinkedIn content during the hype peak** → (8) target engages → talks (no agreement, Q2 2026). | (1) internal capability built (Valeria trained on the protocol) → (2) reproduction attempts (initial failures; by the project's account the protocol was later repeated after extended training; the study repository documents no separate repeat run, and no effect is confirmed) → (3) raw data → analysis by team → (4) public GitHub repository published → (5) direct outreach to target (Cortical Labs) — no response initially → (6) a reason to follow up (Cortical Labs' DishBrain neuron-silicon game announcement) → (7) share the repository on LinkedIn during discussion of the game → (8) Cortical Labs responds → talks (no agreement, Q2 2026).<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Offer:** High-signal forecasts based on distributed human bio-sensors (Arcanum12th_​BOT data stream is **non-optional** — GFS cannot function without the bot's dream/​biosensor input) + open environmental data. | Produce high-signal forecasts based on distributed human bio-sensors (Arcanum12th_​BOT data stream is non-optional — GFS cannot function without the bot's dream/​biosensor input) + open environmental data.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Over large data the mechanism yields (a) accurate forecasts, (b) high-precision biological sensors, (c) system reliability — all described in the GFS patent application (not granted). | With enough data, the authors expect the mechanism to yield (a) accurate forecasts, (b) high-precision biological sensors, (c) system reliability — all described in the GFS patent application (not granted).<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| - **Proof:** Historical forecast track with early flags on geopolitical events — **two non-trivial forecasts are currently on trajectory: (a) tactical-nuclear weapon employment risk, (b) extraterrestrial-contact signal**. | The team reported that two earlier forecasts concerning the risk of tactical nuclear weapon use and a signal of extraterrestrial contact were initially dismissed as fantasy.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Both were dismissed as fantasy when originally logged; current geopolitical context shows gradual convergence toward both (see Case Studies). | According to ASRP, both predictions were initially dismissed as implausible.<br>*[PATHS TO MONEY RESEARCH](../PATHS_TO_MONEY_RESEARCH.ru.md)* |
| Every page has a Russian twin (`*.ru.md`). | Each page has a Russian version (.ru.md), a section menu at the top and links to neighbouring pages at the bottom.<br>*[README](../README.ru.md)* |
| **What this page is.** The result of an agents-hierarchy sweep across every repository of the ecosystem (17 local clones measured on 2026-12-01, see Valuation → Repo map): analysis corps walked each repository and produced improvement recommendations — what to fix, what to build, and how each fix affects the valuation. | They examined 17 local clones as of 2026-12-01 for the repository-by-repository valuation.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Priorities: 🔴 high (blocks value), 🟡 medium (raises value), 🟢 low (hygiene). | 🔴 High priority marks issues that prevent a project from realising its value. 🟡 Medium priority marks improvements that could raise the valuation. 🟢 Low priority covers routine repository maintenance.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| The accepted direction is now an evidence-linked graph rather than the rejected flat poster: | The team chose an interactive graph for the Money Engine in place of a static poster.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| Sweep produced by the ASRP agents hierarchy: per-repository analysis corps walked the local clones (sizes, git history, structure, content classes), the valuation corps priced each finding's impact, and the review corps approved the list. | Review of individual repositories and separate assessment of their contribution to the ecosystem.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| The measurements behind every number live in docs/​valuation/​data/. | The measurement data index links to docs/​valuation/​data/​manifest.json.<br>*[RECOMMENDATIONS](../RECOMMENDATIONS.ru.md)* |
| **Outreach targets for the core hyperbolic-field modulation platform. | These are outreach targets, not partners or clients.”<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| Named companies are targets ASRP may approach: none is a partner, client or in talks unless a line says so, and no named company endorses ASRP** (commercial framing: *biological response modulation / kinetics* — acceleration / deceleration / tissue-healing tracks). | Unless an entry says otherwise, the company is neither a partner nor a client and no talks are under way.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| Positioning: **not** «direct muscle-mass boost» — framed as **improved protein absorption, accelerated recovery, optimized metabolism**. | Could the proposed approach improve protein absorption, speed recovery and optimise metabolism?<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| BFS stacks genetics + microbiome + biological-response modulation into an adaptive, personalized nutrition layer. | The proposed Body Food System (BFS) would adapt dietary recommendations to each person using genetic data, microbiome composition and individual biological responses.<br>*[TARGET MARKETS](../TARGET_MARKETS.ru.md)* |
| - When Cortical Labs announced their neuron-computing game and hype spiked, ASRP posted the plasma study as content on LinkedIn. | When Cortical Labs announced its neuron-based computing game, we shared our plasma study on LinkedIn.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| Cortical Labs engaged; talks, no agreement (owner-reported; last update: Cortical Labs is reviewing the study). | According to the owner, Cortical Labs responded and was reviewing the study at the time of the last report.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| - ASRP.media ran a banner ad for a neurointerface device embedded in related editorial content; a reader converted through the banner and completed a purchase; | In 2024, the owner reported that an ASRP.media reader followed a banner in a related article and bought a neurointerface device.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| ASRP received the affiliate commission (owner-reported; amount and record not published). | The owner reported a commission. The payment amount and record are unpublished.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |
| The ASRP ecosystem and its monetisation model are grounded in a **family of published works on ResearchGate** authored by the core ASRP team. | We then list our works on ResearchGate, introduce the authors and explain how their ideas relate to ASRP projects.<br>*whitepaper/README* |
| Most canonical papers went through several journal rejections (typically 4–5, the project's account) before acceptance; all are published in journals except the Inspira-X article, **self-published under ASRP's own imprint (ASRP Science)**, and the **BCI / Neural-Interfaces Technical Report**, issued as a report (a journal article is in preparation). | We published the Inspira-X article in our own journal, ASRP Science.<br>*whitepaper/README* |
| This file contains three flagship summaries followed by the complete publication list and a map between the papers' sections and the marketing README. | We begin with three papers on the design of GMS and GFS, research funding and dreams.<br>*whitepaper/README* |
| Every canonical ASRP publication on ResearchGate, deduplicated across preprint / extended / journal-published versions — the **ResearchGate subset** (8 works). | We count the preprint, extended version and journal article as one work.<br>*whitepaper/README* |
| The ASRP Research Hub lists **11 publications and reports** in total (10 with a DOI; | The ASRP Research Hub lists 11 publications and reports in total.<br>*whitepaper/README* |
| Sorted by publication date (newest first). | The newest works appear first.<br>*whitepaper/README* |
| All published **except the BCI / Neural-Interfaces Technical Report**, which is currently issued as a report (a journal article is in preparation); the Inspira-X article is self-published by ASRP Science (DOI 10.66082/​asrp-2026-001). | The BCI report and the self-published Inspira-X paper are described separately.<br>*whitepaper/README* |
| Canonical topic | Work · Authors · Versions (RG) · Status<br>*whitepaper/README* |
| Order and roles as in the October 2024 preprint. | This table introduces the authors of the October 2024 GMS and GFS preprint and gives their roles at the time.<br>*whitepaper/README* |
| On the live website (asrp.tech/​ru/​team) the operational team listing differs; the difference is not resolved. | The ASRP website lists a different operating team.<br>*whitepaper/README* |
| Listed with **Valeria Ovseannicova first and Denis Banchenko last** per CEO directive for all repo tables (2026-04-21). | Under the CEO’s decision of 2026-04-21, tables in this repository list Valeria Ovseannicova first and Denis Banchenko last.<br>*whitepaper/README* |
| The original preprint credit order is preserved in the ResearchGate record. | ResearchGate preserves the author order used in the preprint.<br>*whitepaper/README* |
| This section is deliberately kept **out of commercial-facing documents** (README, investor decks, pitches to galleries / auction houses / partners). | We deliberately keep it separate from commercial materials, including the README and presentations for investors, galleries, auction houses and partners.<br>*whitepaper/README* |
| It belongs here because it is part of the scientific and philosophical arc of the whitepaper. | The following thought experiment explores a philosophical question raised by the paper.<br>*whitepaper/README* |
| External literature that ASRP cites next to its hyperbolic-field and temporal-desynchronization hypotheses; its applicability to them is ASRP's own interpretation and is not verified. | We discuss them alongside our hypotheses on hyperbolic fields and temporal desynchronisation.<br>*whitepaper/README* |
| These are **not** ASRP-authored — they are external literature relevant to the directions ASRP develops. | Other researchers conducted both studies.<br>*whitepaper/README* |
| This page collects what the registers hold for this market: sourced figures with their status, key players, opposing views, recorded data gaps and, where written, implications for ASRP marked as judgement, not data. | Each introduction links a market to a specific project, explains the register identifiers and dates the review of prior claims.<br>*docs/market/markets/agri_inputs* |
| It is for readers who want the evidence on one market in one place; every figure carries its register id. | Each introduction links a market to a specific project, explains the register identifiers and dates the review of prior claims.<br>*docs/market/markets/agri_inputs* |
| Concrete events that prove the ecosystem is not paper. | A timeline and individual cases with dates and sources replace the general assertion.<br>*[TRACK RECORD](../TRACK_RECORD.ru.md)* |

</details>
