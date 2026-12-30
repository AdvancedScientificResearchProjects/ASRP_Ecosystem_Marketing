"""Texts of the section pages, Russian and English side by side.
{PAGE|text} is a link to docs/PAGE, {PAGE#ru~en|text} the same with an anchor, {@FILE|text} another section page, {^PATH|text} a page from the repository root."""
GH = "https://github.com/AdvancedScientificResearchProjects/"
def h(ru, en): return ("h", ru, en)
def p(ru, en): return ("p", ru, en)
def e(tile, icon, page, ru, en, stage, tru, ten): return ("e", tile, icon, page, (ru, en), stage, (tru, ten))
def s(name, dru, den, *st): return ("story", name, (dru, den), st)
P = {}

P["gms"] = dict(file="GMS_AND_GFS", col="#a78bfa", t=("Экономика сознания", "Consciousness economy"), head=(("Вы проснулись", "и помните сон."), ("You woke up", "and remember a dream.")), sub=("Что с ним можно сделать?", "What can you do with it?"),
 desc=("Ночь, над городом плывёт кит из сна. Человек проснулся и сидит в постели. Надпись: вы проснулись и помните сон, что с ним можно сделать?", "Night. A whale from a dream floats over a city, and a person who has just woken sits up in bed. The words: you woke up and remember a dream; what can you do with it?"),
 lead=("Сны, прогнозы, движение, картины: всё это рождается в сознании человека, и обычно этому негде сохраниться. ASRP строит такое место: с именем автора, с проверкой по событиям и, если автор захочет, с продажей. Первый шаг, дневник снов, работает уже сегодня.",
       "Dreams, forecasts, movement, paintings: all of it is born in a person's mind and usually has nowhere to stay. ASRP is building that place: with the author's name, a check against events and, if the author wishes, a sale. The first step, the dream diary, is running today."),
 body=[
 h("Путь одного сна", "The road of one dream"),
 ("step", "1-bot", p, ("Откройте {https://t.me/Arcanum12th_BOT|бота школы} и запишите сон в дневник. За активность бот начисляет {PRODUCT_KAPUSTA|«Капусту»}, это внутренний баланс, и им можно оплатить толкование сна или комикс по нему. Запоминать сны и управлять ими учит {SCHOOL|школа Arcanum12th}.",
   "Open the {https://t.me/Arcanum12th_BOT|school's bot} and write the dream into the diary. For activity the bot gives {PRODUCT_KAPUSTA|Kapusta}, an internal balance that pays for a dream interpretation or a comic. The {SCHOOL|Arcanum12th school} teaches people to remember and steer their dreams.")),
 ("step", "2-gms", p, ("**{PRODUCT_GMS|Global Mental System (GMS)}** задумана как сеть людей, состояний их сознания и прав на них. Запись попадёт в базу, получит категорию и номер, а аккаунт автора покажет, кому что принадлежит. Устройство сети описано в {https://doi.org/10.33140/JIBF.03.01.03|статье 2025 года}, базу ещё предстоит построить.",
   "The **{PRODUCT_GMS|Global Mental System (GMS)}** is meant to be a network of people, their states of mind and the rights to them. A record will enter the base and get a category and a number, and the author's account will show who owns what. {https://doi.org/10.33140/JIBF.03.01.03|A 2025 paper} describes the design; the base is still to be built.")),
 ("step", "3-gfs", p, ("**{PRODUCT_GFS|Global Forecasting System (GFS)}** отвечает в этой сети за прогнозы. Алгоритм выделит в тексте сна места, людей и предметы и сопоставит их с новостями, а сильное совпадение посмотрит человек. Тарифы и API-ключи построены, выдача прогнозов в разработке.",
   "The **{PRODUCT_GFS|Global Forecasting System (GFS)}** is the forecasting part of the network. An algorithm will pick places, people and objects out of the dream and match them with the news; a person looks at a strong match. Plans and API keys are built, the forecasts themselves are in development.")),
 ("step", "4-exchange", p, ("**{PRODUCT_EXCHANGE|ASRP.exchange}** станет площадкой, где покупатель описывает, что ищет, а биржа находит подходящие записи: сны, прогнозы, искусство, расклады Таро. Автор может оставить сон себе, продать его целиком или дать лицензию.",
   "**{PRODUCT_EXCHANGE|ASRP.exchange}** will be the place where a buyer describes what they are looking for and the exchange finds matching records: dreams, forecasts, art, Tarot spreads. The author can keep the dream, sell it outright or license it.")),
 ("step", "5-kapusta", p, ("**{PRODUCT_KAPUSTA|«Капуста»}** сегодня внутренний баланс: её получают и тратят в боте. По плану она станет наградой за вклад, большей за сон, который подтвердило событие, и рейтингом автора.",
   "**{PRODUCT_KAPUSTA|Kapusta}** is an internal balance today: people earn and spend it in the bot. The plan is to make it a reward for a contribution, a bigger one when an event confirms the dream, and the author's rating.")),
 h("С чем это связано", "What it is linked with"),
 p("""**Уже есть**

- **Сон → «Капуста».** Бот школы начисляет {PRODUCT_KAPUSTA|«Капусту»} за записанный сон.

**Строится или в планах**

- **Дневник → GMS.** Сон из бота сохранится в {PRODUCT_GMS|GMS} под именем автора.
- **GMS → GFS.** С разрешения автора {PRODUCT_GFS|GFS} сравнит сон с событиями.
- **GFS → биржа.** Прогнозы появятся на {PRODUCT_EXCHANGE|ASRP.exchange}, а подтверждённый прогноз поднимет рейтинг автора.
- **Картина и танец → GMS.** Работы {PRODUCT_ART|ASRP.art} и движения {PRODUCT_DANCE|ASRP.dance} войдут в сеть вместе с именем автора.

{HOW_PROJECTS_CONNECT#права-и-прогнозы~rights-and-forecasts|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Dream → Kapusta.** The school bot gives {PRODUCT_KAPUSTA|Kapusta} for a recorded dream.

**Being built or planned**

- **Diary → GMS.** A dream from the bot will be kept in {PRODUCT_GMS|GMS} under its author's name.
- **GMS → GFS.** With the author's permission {PRODUCT_GFS|GFS} will compare the dream with events.
- **GFS → exchange.** Forecasts will appear on {PRODUCT_EXCHANGE|ASRP.exchange}, and a confirmed one will raise its author's rating.
- **Painting and dance → GMS.** Works of {PRODUCT_ART|ASRP.art} and movements of {PRODUCT_DANCE|ASRP.dance} will join the network with the author's name.

{HOW_PROJECTS_CONNECT#права-и-прогнозы~rights-and-forecasts|All links of this section in a diagram}."""),
 h("Не только сны", "Not only dreams"),
 e("p-art", "art", "PRODUCT_ART", "ASRP.art", "ASRP.art", "built", "Картина, написанная по сну, тоже хранит состояние автора. Работу подают вместе с паспортом, три эксперта проверяют документы, позже её можно будет выставить на продажу.", "A painting made from a dream also keeps its author's state of mind. The work is filed with a passport, three experts check the documents, and later it can be put up for sale."),
 e("p-dance", "dance", "PRODUCT_DANCE", "ASRP.dance", "ASRP.dance", "plan", "Движение приходит так же, как сон. Человек запишет его, танцоры повторят под датчиками, а школа будет преподавать под именем автора.", "Movement comes the way a dream does. A person will record it, dancers will repeat it with sensors on, and the school will teach it under the author's name."),
 e("p-drift", "drift", "PRODUCT_DRIFT", "ASRP.drift", "ASRP.drift", "plan", "Платформа для команд, которым нужно действовать слаженно: спортивных, рабочих, исследовательских. Начало пути — снять напряжение и вести дневники снов на общую тему.", "A platform for teams that need to act in step: in sport, at work, in research. It starts with easing stress and keeping dream diaries on a shared theme."),
 e("p-food", "bfs", "PRODUCT_BODY_FOOD", "Body Food System", "Body Food System", "plan", "Личный план питания, который учитывает генетические данные человека. Он задуман как общая часть курсов о снах, экстрасенсорике и бодибилдинге.", "A personal food plan that takes a person's genetic data into account. It is meant as a shared part of the courses on dreams, extrasensory perception and bodybuilding."),
 p("Кто кому что передаёт во всей экосистеме, нарисовано на странице {HOW_PROJECTS_CONNECT|«Как связаны проекты»}.", "Who passes what to whom across the ecosystem is drawn on the page {HOW_PROJECTS_CONNECT|How the projects connect}."),
])

P["partners"] = dict(file="PARTNERS_AND_PATRONS", col="#fb923c", t=("Партнёрам и меценатам", "For partners and patrons"), head=(("Мост строят", "с двух сторон."), ("A bridge is built", "from both sides.")), sub=("С чего начнёте вы?", "Where will you start?"),
 desc=("Река между двумя берегами: на одном обсерватория ASRP, на другом город. С обеих сторон навстречу строят мост, в середине остался пролёт, над ним звезда, и двое людей тянутся к ней.", "A river between two shores: ASRP's observatory on one, a city on the other. A bridge is being built from both sides; a gap remains in the middle with a star above it, and two people reach for it."),
 lead=("В ASRP приходят по-разному: кто-то с проектом, кто-то с поддержкой, кто-то с вопросами о деньгах и рынках. Для каждого здесь свой первый шаг. Сотрудничество строится без передачи долей; написать можно на `info@asrp.tech`.",
       "People come to ASRP in different ways: with a project, with a gift, with questions about money and markets. Each has a first step here. Co-operation works without a transfer of shares; write to `info@asrp.tech`."),
 body=[
 s("partners", "Три пути: партнёр начинает с пилота, меценат с поддержки, инвестор с вопросов", "Three ways: a partner starts with a pilot, a patron with a gift, an investor with questions",
   ("rings", ("Партнёр", "начинает с пилота"), ("A partner", "starts with a pilot"), None), ("heart", ("Меценат", "поддерживает науку"), ("A patron", "supports research"), None), ("chart", ("Инвестор", "задаёт вопросы"), ("An investor", "asks questions"), None)),
 h("Партнёр: сделать что-то вместе", "A partner: do something together"),
 p("Эксперт приносит знание, а ASRP даёт курсу платформу и продвижение. Лаборатория берётся проверить гипотезу, и отрицательный ответ здесь тоже нужен. Компания начинает с пилота или {CONTRACT_ENGINEERING|заказывает разработку}. Редакция предлагает общую тему.",
   "An expert brings knowledge, and ASRP gives the course a platform and promotion. A laboratory takes on a hypothesis, and a negative answer is welcome too. A company starts with a pilot or {CONTRACT_ENGINEERING|orders software}. A newsroom suggests a shared topic."),
 e("terms", "~rings", "PARTNERSHIPS_AND_TERMS", "Партнёрство и условия", "Partnerships and terms", None, "Что ASRP предлагает и кого ищет: авторов курсов, учёных, бизнес, медиа, государственные организации. Там же контакты и лицензия.", "What ASRP offers and whom it is looking for: course authors, scientists, business, media, public bodies. Contacts and the licence are there too."),
 e("track", "~flag", "TRACK_RECORD", "Примеры работ", "Track record", None, "Девять случаев из практики, и удачные, и нет. Например, заявка на государственный грант, подготовку которой остановила отмена всего конкурса.", "Nine cases from practice, both good and bad. One is a public grant application that stopped when the whole competition was cancelled."),
 h("Меценат: поддержать исследования", "A patron: support the research"),
 p("Меценатство оплачивает лаборатории, открытые инструменты и эти страницы. Можно выбрать один из семи {https://asrp.tech/ru/patrons~https://asrp.tech/en/patrons|уровней меценатства~patron tiers} или {https://asrp.tech/ru/donate/asrp~https://asrp.tech/en/donate/asrp|помочь один раз~give once}. Меценатство не даёт доли и не считается доходом компании.",
   "Gifts pay for laboratories, open tools and these pages. You can choose one of seven {https://asrp.tech/ru/patrons~https://asrp.tech/en/patrons|уровней меценатства~patron tiers} or {https://asrp.tech/ru/donate/asrp~https://asrp.tech/en/donate/asrp|помочь один раз~give once}. A gift buys no share and is not counted as the company's income."),
 e("funding", "~heart", "FUNDING", "Финансирование и меценаты", "Funding and patrons", None, "Семь источников, из которых складывается финансирование, и имена тех, кто уже помог. Меценаты внесли около 165 тысяч долларов (со слов владельца, не проверено).", "The seven sources that make up the funding, and the names of those who have already helped. Patrons have given about 165 thousand dollars (the owner's figure, not verified)."),
 h("Инвестор: разобраться в картине", "An investor: understand the picture"),
 p("Эти страницы не предложение вложить деньги. Они показывают, какие рынки изучает ASRP, с кем она хочет говорить и как считает свою стоимость.",
   "These pages are not an offer to invest. They show which markets ASRP studies, whom it wants to talk to and how it estimates its own value."),
 e("market", "~chart", "MARKET_ANALYSIS", "Анализ рынков", "Market analysis", None, "Тридцать рынков в цифрах, и у каждой есть источник, дата и цитата. Доводы против стоят рядом с доводами за.", "Thirty markets in figures, each with a source, a date and a quotation. The arguments against stand beside the arguments for."),
 e("targets", "~globe", "TARGET_MARKETS", "Целевые рынки", "Target markets", None, "Компании, к которым ASRP намерена обратиться, по отраслям: от клеточного мяса до семян и микроводорослей. Это цели, а не партнёры.", "Companies ASRP intends to approach, by industry: from cultured meat to seeds and microalgae. They are targets, not partners."),
 e("outreach", "~chat", "OUTREACH", "Внешние контакты", "Outreach", None, "Как открытое исследование превращается в разговор: публикация, пост, отклик, переписка. И журнал откликов, которые уже были.", "How open research turns into a conversation: a publication, a post, a reply, a correspondence. And the log of replies so far."),
 e("valuation", "~coin", "VALUATION_SUMMARY", "Оценка коротко", "Valuation in short", None, "Внутренняя модель в пяти строках: во что обошлось построенное и сколько оно могло бы стоить. Это расчёт, а не рыночная цена.", "An internal model in five lines: what the work so far cost and what it could be worth. It is a calculation, not a market price."),
 p("Вся модель с методами и сценариями — страница другого автора: {VALUATION|«Потенциальная капитализация и прогноз сбора средств»}.", "The whole model with its methods and scenarios is another author's page: {VALUATION|Potential valuation and funding forecast}."),
])

P["repos"] = dict(file="REPOSITORIES", col="#2dd4bf", t=("Память и хабы", "Memory and hubs"), head=(("Библиотека, где", "читают люди и ИИ."), ("A library read by", "people and by AI.")), sub=("Девять открытых хабов", "Nine open hubs"),
 desc=("Полка с девятью светящимися книгами, по одной на каждый открытый хаб. Слева человек читает книгу, справа ИИ-ассистент отвечает на вопрос «Что за ASRP?».", "A shelf with nine glowing books, one for each open hub. On the left a person reads a book; on the right an AI assistant answers the question 'What is ASRP?'"),
 lead=("ASRP хранит знания о себе открыто, и на это две причины. Человек может дойти от любого утверждения до его источника. А ИИ-ассистент, которого спросят об ASRP, может опереться на те же записи и ответить связно.",
       "ASRP keeps its knowledge about itself in the open, for two reasons. A person can walk from any statement to its source. And an AI assistant asked about ASRP can lean on the same records and give a coherent answer."),
 body=[
 h("Что происходит с одной цифрой", "What happens to one number"),
 s("repos", "Утверждение получает источник, затем статус, затем попадает в ответ человеку или ИИ", "A statement gets a source, then a status, then goes into an answer to a person or an AI",
   ("page", ("Утверждение", "«заявок семь»"), ("A statement", "“seven applications”"), None), ("link", ("Источник", "документ и дата"), ("A source", "a document and a date"), None), ("seal", ("Статус", "один из четырёх"), ("A status", "one of four"), None), ("chat", ("Ответ", "человеку и ИИ"), ("An answer", "for people and AI"), None)),
 p("В памяти ASRP каждое утверждение записано один раз. Рядом стоят источник, дата и статус: задокументировано, заявлено, открыто или опровергнуто. Если цифра изменилась, её исправляют в одном месте. Те же записи читают ИИ-ассистенты, для них есть короткая карта {^llms.txt|`llms.txt`}. Такая подготовка знаний для ответов ИИ называется GEO.",
   "In ASRP's memory every statement is written once. Beside it stand a source, a date and a status: documented, stated, open or refuted. When a number changes, it is corrected in one place. AI assistants read the same records and have a short map of their own, {^llms.txt|`llms.txt`}. Preparing knowledge for AI answers in this way is called GEO."),
 e("layer", "~bulb", "KNOWLEDGE_LAYER", "Слой знаний и GEO", "The knowledge layer and GEO", "works", "Зачем построены хабы, как хранится факт и что из этого читают машины. С этой страницы удобно начать.", "Why the hubs were built, how a fact is kept and what machines read. A good page to start with."),
 e("facts", "~check", "MEMORY_FACTS", "Факты в памяти", "Memory facts", None, "Цифры, патентные заявки, роли и суммы с этих страниц, и рядом с каждой её запись в памяти: статус, источник и формулировка.", "The figures, patent applications, roles and sums from these pages, each beside its record in the memory: status, source and wording."),
 h("Девять хабов", "The nine hubs"),
 p(f"**Чтобы проверить.** [ASRP_All_Memory]({GH}ASRP_All_Memory) — память компании: кто, что, когда и откуда это известно. [ASRP_Research_Hub]({GH}ASRP_Research_Hub) показывает, какие исследования идут и на какой они стадии. [ASRP_Patents_Hub]({GH}ASRP_Patents_Hub) хранит номера и даты патентных заявок, патентов пока не выдано.",
   f"**To check.** [ASRP_All_Memory]({GH}ASRP_All_Memory) is the company's memory: who, what, when and how it is known. [ASRP_Research_Hub]({GH}ASRP_Research_Hub) shows which studies are under way and at what stage. [ASRP_Patents_Hub]({GH}ASRP_Patents_Hub) keeps the numbers and dates of the patent applications; no patent has been granted yet."),
 p(f"**Чтобы читать.** В [ASRP_ASRP.science_Documents]({GH}ASRP_ASRP.science_Documents) лежат статьи журнала, в [ASRP_ASRP.media_Documents]({GH}ASRP_ASRP.media_Documents) интервью и статьи СМИ. [ASRP_ASRP.press_Documents]({GH}ASRP_ASRP.press_Documents) собрал то, что об ASRP писала пресса, а [ASRP_Arcanum12th_Documents]({GH}ASRP_Arcanum12th_Documents) — 68 бесплатных текстов школы.",
   f"**To read.** [ASRP_ASRP.science_Documents]({GH}ASRP_ASRP.science_Documents) holds the journal's papers, [ASRP_ASRP.media_Documents]({GH}ASRP_ASRP.media_Documents) the media outlet's interviews and articles. [ASRP_ASRP.press_Documents]({GH}ASRP_ASRP.press_Documents) collects what the press wrote about ASRP, and [ASRP_Arcanum12th_Documents]({GH}ASRP_Arcanum12th_Documents) offers 68 free texts of the school."),
 p(f"**Чтобы выбрать.** [ASRP_Courses_Catalog]({GH}ASRP_Courses_Catalog) рассказывает, чему учит каждый курс и кому он подойдёт. [asrp-portfolio-public]({GH}asrp-portfolio-public) показывает две программы, сделанные для внешних клиентов.",
   f"**To choose.** [ASRP_Courses_Catalog]({GH}ASRP_Courses_Catalog) says what each course teaches and whom it suits. [asrp-portfolio-public]({GH}asrp-portfolio-public) shows two software projects built for outside clients."),
 e("where", "~shelf", "WHERE_THINGS_ARE", "Где что лежит", "Where things are", None, "Все открытые репозитории ASRP, включая пять с кодом и данными исследований: что внутри и зачем туда идти.", "Every open ASRP repository, including five with research code and data: what is inside and why go there."),
 e("graph", "~graph", "^graph/README", "Интерактивный граф", "Interactive graph", "works", "Карта ASRP на второй квартал 2026 года: 147 узлов и 246 связей, которые можно двигать и искать. {https://asrp-graph.surge.sh/preview.html|Открыть граф в браузере~Open the graph in a browser}.", "A map of ASRP as of the second quarter of 2026: 147 nodes and 246 links you can drag and search. {https://asrp-graph.surge.sh/preview.html|Открыть граф в браузере~Open the graph in a browser}."),
 h("Как мы ведём этот архив", "How this archive is kept"),
 p("Пришли по старой ссылке? Страница {OLD_README_LINKS|«Куда переехали старые разделы»} подскажет новый адрес. {RECOMMENDATIONS|Проверка репозиториев агентами} показывает, что в 17 репозиториях стоит починить и в каком порядке. А если хотите пересобрать этот репозиторий сами, откройте {MAINTAINERS|«Для сопровождающих»}.",
   "Came by an old link? The page {OLD_README_LINKS|Where the old sections went} gives the new address. The {RECOMMENDATIONS|agents' review of the repositories} shows what needs fixing in 17 of them and in what order. And to rebuild this repository yourself, open {MAINTAINERS|For maintainers}."),
])

P["research"] = dict(file="RESEARCH", col="#34d399", t=("Исследования и патенты", "Research and patents"), head=(("Всё начинается", "с вопроса."), ("It all starts", "with a question.")), sub=("Куда он приводит?", "Where does it lead?"),
 desc=("Ночная лаборатория: микроскоп светит на образец, рядом чашка с культурой. Над столом из звёзд сложился вопросительный знак.", "A laboratory at night: a microscope lights a sample, a culture dish stands beside it. Above the table stars form a question mark."),
 lead=("Исследования стоят в центре ASRP. Отсюда берут начало статьи, курсы и приборы, и сюда по плану должна возвращаться часть дохода. Темы разные: сны, гиперболическое поле, неопознанные явления, свет живой ткани, состояние природы.",
       "Research stands at the centre of ASRP. Papers, courses and devices begin here, and part of the income is meant to come back here (planned). The subjects differ: dreams, the hyperbolic field, unidentified phenomena, the light of living tissue, the state of nature."),
 body=[
 h("От вопроса до курса", "From a question to a course"),
 s("research", "Вопрос, опыт, статья, курс: так прошла путь тема осознанных снов", "A question, an experiment, a paper, a course: the road of the lucid-dream topic",
   ("question", ("Вопрос", "можно ли научиться?"), ("A question", "can it be learnt?"), None), ("flask", ("Опыт", "небольшая группа"), ("An experiment", "a small group"), None), ("page", ("Статья", "2023 год"), ("A paper", "2023"), None), ("cap", ("Курс", "в продаже"), ("A course", "on sale"), None)),
 p("Одна тема уже прошла эту дорогу целиком. Можно ли научиться видеть осознанные сны? В 2023 году вышла {https://doi.org/10.15761/JBN.1000134|статья} с ежедневным методом, который проверили на небольшой группе. Потом о снах написало ASRP.media, а сегодня в {SCHOOL|школе} продаётся курс «Осознанные сновидения».",
   "One topic has already travelled the whole road. Can people learn to have lucid dreams? {https://doi.org/10.15761/JBN.1000134|A 2023 paper} described a daily method tested with a small group. Then ASRP.media wrote about dreams, and today the {SCHOOL|school} sells the course Lucid Dreaming."),
 p("Другие темы стоят ближе к началу. ASRP публикует и {RESEARCH_AND_IP#asrp-публикует-и-то-что-не-подтвердилось~asrp-publishes-what-did-not-work|то, что не подтвердилось~what did not work}: так видно, где вопрос ещё открыт.",
   "Other topics are nearer the start. ASRP also publishes {RESEARCH_AND_IP#asrp-публикует-и-то-что-не-подтвердилось~asrp-publishes-what-did-not-work|то, что не подтвердилось~what did not work}, so you can see which questions are still open."),
 h("Над чем работают сейчас", "What is being studied now"),
 e("fbhfs", "fbhfs", "PRODUCT_FBHFS", "FBHFS, система гиперболических полей", "FBHFS, the hyperbolic field system", "plan", "Может ли устройство с необычной геометрией создать поле, которое влияет на живое? Прошли первые пробы на дрожжах и плазме крови, эффект не установлен. На странице описан опыт, который дал бы ответ.", "Can a device with an unusual geometry create a field that affects living matter? The first pilots used yeast and blood plasma; no effect is established. The page describes the test that would give an answer."),
 e("biophotonic", "biophotonic", "PRODUCT_BIOPHOTONIC", "Биофотонная система", "The biophotonic system", "plan", "Живая ткань едва заметно светится. Есть ли в свете из области глаза след ритмов мозга? Пока это проект из патентной заявки: измерений ещё не было, первый опыт предложен.", "Living tissue glows, very faintly. Does light from the eye carry a trace of brain rhythms? So far this is a design in a patent application: nothing has been measured, and a first experiment is proposed."),
 e("uap", "uap", "PRODUCT_UAP_STUDY", "Открытое исследование UAP", "The open UAP study", "works", "Одиннадцать направлений о неопознанных аномальных явлениях, открытых каждому. Любое утверждение здесь считается гипотезой, происхождение объекта не установлено. Из исследования растёт инженерный курс.", "Eleven tracks on unidentified anomalous phenomena, open to everyone. Every claim here is treated as a hypothesis, and the object's origin is not established. An engineering course is growing out of the study."),
 e("eco", "eco", "PRODUCT_ECOMONITOR", "ASRP EcoMonitor", "ASRP EcoMonitor", "dev", "Дым над лесом, замер прибора, снимок со спутника и сообщение жителя окажутся на одной карте, и у каждой записи будет виден источник. Демоверсия уже открывается в браузере.", "Smoke over a forest, an instrument reading, a satellite image and a resident's report will share one map, each with its source shown. A demo already runs in the browser."),
 h("Где об этом прочитать", "Where to read about it"),
 e("science", "science", "PRODUCT_JOURNAL", "ASRP.science", "ASRP.science", "works", "Здесь ведут исследования и публикуют их. В собственном журнале вышли три статьи с DOI ({https://doi.org/10.66082/asrp-2026-001|001}, {https://doi.org/10.66082/asrp-2026-002|002}, {https://doi.org/10.66082/asrp-2026-003|003}), на каждую можно сослаться.", "Research is carried out and published here. The journal of its own has released three papers with a DOI ({https://doi.org/10.66082/asrp-2026-001|001}, {https://doi.org/10.66082/asrp-2026-002|002}, {https://doi.org/10.66082/asrp-2026-003|003}), and each can be cited."),
 e("papers", "~page", "^whitepaper/README", "Научные статьи", "Whitepapers", None, f"Все публикации с авторами и аннотациями: сны, прогнозирование, GMS и GFS, дыхание. Стадию каждого исследования показывает [Научный хаб]({GH}ASRP_Research_Hub).", f"All publications with authors and abstracts: dreams, forecasting, GMS and GFS, breathing. The [Research Hub]({GH}ASRP_Research_Hub) shows the stage of each study."),
 h("С чем это связано", "What it is linked with"),
 p("""**Уже есть**

- **Опыт → курс.** Метод из статьи 2023 года преподают на курсе {SCHOOL|«Осознанные сновидения»}.
- **Опыт → статья.** Пилоты с дыханием и с полем опубликованы в {PRODUCT_JOURNAL|ASRP.science}.
- **Исследование → рассказ.** О снах {PRODUCT_MEDIA|ASRP.media} выпустило 20 материалов.

**Строится или в планах**

- **Сны → прогнозы и команды.** На исследованиях снов строятся {PRODUCT_GFS|GFS} и {PRODUCT_DRIFT|ASRP.drift}.
- **Природа → проверка.** {PRODUCT_ECOMONITOR|EcoMonitor} даст записи для проверки прогнозов и наблюдений UAP.
- **Доход → новые исследования.** Сюда должна возвращаться {MONEY_WHEEL|часть дохода}.

{HOW_PROJECTS_CONNECT#исследования~research|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Experiment → course.** The method from the 2023 paper is taught in the course {SCHOOL|Lucid Dreaming}.
- **Experiment → paper.** The breathing and field pilots are published in {PRODUCT_JOURNAL|ASRP.science}.
- **Study → story.** {PRODUCT_MEDIA|ASRP.media} published 20 stories about dreams.

**Being built or planned**

- **Dreams → forecasts and teams.** {PRODUCT_GFS|GFS} and {PRODUCT_DRIFT|ASRP.drift} are built on the dream studies.
- **Nature → checking.** {PRODUCT_ECOMONITOR|EcoMonitor} will give records for checking forecasts and UAP reports.
- **Income → new studies.** {MONEY_WHEEL|Part of the income} is meant to return here.

{HOW_PROJECTS_CONNECT#исследования~research|All links of this section in a diagram}."""),
 h("Патентные заявки", "Patent applications"),
 p("Исследователи ASRP подали семь заявок в шести семействах: шесть в Казахстане и одну международную, она считается отозванной. Они описывают **GFS**, **ASRP.drift**, **ASRP.art**, **Inspira-X**, **биофотонную систему** и **FBHFS**. Патентов пока нет: заявки проходят экспертизу.", "ASRP researchers have filed seven applications in six families: six in Kazakhstan and one international, which is considered withdrawn. They describe **GFS**, **ASRP.drift**, **ASRP.art**, **Inspira-X**, the **biophotonic system** and **FBHFS**. No patent has been granted yet: the applications are being examined."),
 e("rip", "~seal", "RESEARCH_AND_IP#исследования-и-патентные-заявки~research-and-patent-applications", "Номера и стадии заявок", "Numbers and stages", None, f"Каждая заявка с номером, стадией и датой, авторские права в США и путь исследования к товару и курсу. Отдельный реестр ведёт [Патентный хаб]({GH}ASRP_Patents_Hub).", f"Every application with its number, stage and date, the US copyrights, and the road from a study to a product and a course. The [Patents Hub]({GH}ASRP_Patents_Hub) keeps the registry."),
])

P["school"] = dict(file="SCHOOL", col="#fbbf24", t=("Школа", "School"), head=(("Первая ступень —", "первый курс."), ("The first step is", "the first course.")), sub=("А что наверху?", "And what is at the top?"),
 desc=("Лестница из четырёх ступеней. Человек стоит на первой. На следующих светятся двери: автор, эксперт, инженер.", "A staircase of four steps. A person stands on the first one. Doors glow on the next ones: author, expert, engineer."),
 lead=("Arcanum12th — онлайн-школа ASRP. В продаже 14 курсов: микроэлектроника, робототехника, осознанные сновидения, Таро, дыхание. Сюда приходят за знанием, а диплом открывает путь к роли: автора, эксперта, инженера.",
       "Arcanum12th is ASRP's online school. Fourteen courses are on sale: microelectronics, robotics, lucid dreaming, Tarot, breathing. People come for knowledge, and the diploma opens the way to a role: author, expert, engineer."),
 body=[
 h("Как проходит путь ученика", "A student's road"),
 s("school", "Курс, домашние задания, диплом, роль", "A course, homework, a diploma, a role",
   ("door", ("Курс", "группа учится вместе"), ("A course", "a group learns together"), "works"), ("pencil", ("Задания", "проверяют кураторы"), ("Homework", "with curators"), "works"), ("medal", ("Диплом", "и аккредитация"), ("A diploma", "and accreditation"), "works"), ("key", ("Роль", "большинство впереди"), ("A role", "most are still ahead"), "plan")),
 p("Инженерные курсы идут лестницей: микроэлектроника, встроенные системы, протоколы связи, робототехника, и каждая ступень опирается на предыдущую. Таро, экстрасенсорику и осознанные сновидения школа преподаёт как практику и традицию. Отдельно стоят курсы для тела: дыхание и бодибилдинг для женщин.",
   "The engineering courses form a ladder: microelectronics, embedded systems, communication protocols, robotics, each step resting on the one before. Tarot, extrasensory perception and lucid dreaming are taught as practice and tradition. The courses for the body stand apart: breathing, and bodybuilding for women."),
 p("Группу ведут кураторы, учиться можно и в Telegram. После курса ASRP аккредитует ученика и выдаёт диплом.",
   "Curators guide the group, and Telegram works for study too. After the course ASRP accredits the student and issues a diploma."),
 e("school", "education", "SCHOOL", "Все курсы и цены", "All courses and prices", "works", f"Курсы стоят от 1 480 до 9 990 долларов. Чему учит каждый курс, рассказывает [открытый каталог]({GH}ASRP_Courses_Catalog), а записаться можно на {{https://arcanum12th.education|сайте школы}}.", f"Courses cost from 1,480 to 9,990 dollars. The [open catalogue]({GH}ASRP_Courses_Catalog) says what each course teaches, and you can enrol on the {{https://arcanum12th.education|school's site}}."),
 h("Кем можно стать", "What you can become"),
 p("""Одни роли доступны сегодня, другие ещё открываются. Диплом школы приближает к роли, а дальше у каждой свои правила.

**Уже сегодня**

- **Сновидец.** Записывает сны в дневник в боте. Позже, по плану, за сон, который подтвердило событие, появится награда. Так школа связана с {@GMS_AND_GFS|экономикой сознания}.
- **Автор.** Публикует статьи, картины или собственный курс и получает 80 % с каждой продажи. Публикации уже выходят, приём новых авторов в разработке.

**Скоро**

- **Эксперт ASRP.art.** Трое экспертов независимо друг от друга решают, выйдет ли работа на продажу. Роль построена, приём заявок в разработке.

**В планах**

- **Сертифицированный оператор.** Проверяет кристаллы DAAT перед продажей и получает долю от неё.
- **Инженер UAP.** Работает в исследовательских проектах.""",
   """Some roles are open today, others are still opening. The school's diploma brings you closer to a role, and from there each role has its own rules.

**Today**

- **Dream contributor.** Keeps a dream diary in the bot. Later, as planned, a dream confirmed by an event will earn a reward. This is how the school meets the {@GMS_AND_GFS|consciousness economy}.
- **Author.** Publishes papers, paintings or a course of their own and receives 80% of every sale. Publications already come out; intake of new authors is in development.

**Soon**

- **ASRP.art expert.** Three experts decide independently of one another whether a work goes on sale. The role is built; intake of applications is in development.

**Planned**

- **Certified operator.** Checks DAAT crystals before sale and receives a share of it.
- **UAP engineer.** Works in research projects."""),
 e("roles", "~person", "ROLES", "Найти свою роль", "Find your role", None, "Ученик, автор, преподаватель, покупатель, меценат, партнёр, журналист. Для каждого сказано, что он получает, что даёт взамен и с чего начать.", "Student, author, teacher, buyer, patron, partner, journalist. For each one the page says what they get, what they give and where to start."),
 h("С чем это связано", "What it is linked with"),
 p("""**Уже есть**

- **Бот → курс.** Бот ведёт дневник снов, которого просит курс «Осознанные сновидения», и приводит людей в школу.
- **Медиа → школа.** Статьи {PRODUCT_MEDIA|ASRP.media} зовут читателя учиться.
- **Школа → компании.** Курс можно заказать {CONTRACT_ENGINEERING|для команды} от трёх человек.

**Строится или в планах**

- **Выпускник → искусство.** Он сможет готовиться в эксперты {PRODUCT_ART|ASRP.art}.
- **Выпускник → кристалл.** Оператор будет проверять {PRODUCT_DAAT_CRYSTAL|кристаллы DAAT}.
- **Инженер → приборы.** Выпускники инженерных курсов будут работать над {PRODUCT_INSPIRA_X|Inspira-X} и нейроинтерфейсом.

{HOW_PROJECTS_CONNECT#школа~school|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Bot → course.** The bot keeps the dream diary the course Lucid Dreaming asks for, and brings people to the school.
- **Media → school.** Stories in {PRODUCT_MEDIA|ASRP.media} invite readers to study.
- **School → companies.** A course can be ordered {CONTRACT_ENGINEERING|for a team} of three or more.

**Being built or planned**

- **Graduate → art.** They will be able to train as an {PRODUCT_ART|ASRP.art} expert.
- **Graduate → crystal.** An operator will check {PRODUCT_DAAT_CRYSTAL|DAAT crystals}.
- **Engineer → devices.** Graduates of the engineering courses are to work on {PRODUCT_INSPIRA_X|Inspira-X} and the neural interface.

{HOW_PROJECTS_CONNECT#школа~school|All links of this section in a diagram}."""),
 h("Попробовать бесплатно", "Try it for free"),
 p(f"Прочитайте любой из [68 открытых текстов школы]({GH}ASRP_Arcanum12th_Documents) или откройте {{https://t.me/Arcanum12th_BOT|бота}} и запишите сегодняшний сон.",
   f"Read any of the school's [68 open texts]({GH}ASRP_Arcanum12th_Documents), or open the {{https://t.me/Arcanum12th_BOT|bot}} and write down last night's dream."),
])

P["art"] = dict(file="ART_AND_GOODS", col="#f472b6", t=("Искусство, приборы, вещи", "Art, devices, objects"), head=(("Идея, которую", "можно взять в руки."), ("An idea you can", "hold in your hands.")), sub=("Что на этой полке?", "What is on this shelf?"),
 desc=("Полка в мастерской. Наверху картина с китом из сна и синий кристалл, внизу дыхательный тренажёр с поясами, карта Таро, плитка шоколада и книги.", "A workshop shelf. At the top a painting of the dream whale and a blue crystal; below, a breathing trainer with belts, a Tarot card, a chocolate bar and books."),
 lead=("Здесь то, что у ASRP можно будет взять в руки, надеть или повесить на стену: дыхательный тренажёр Inspira-X, кристалл DAAT, картины авторов на ASRP.art, одежда, карты Таро и шоколад. Магазин ещё строится, поэтому купить их там пока нельзя. Первый запуск, кристалл, намечен на 12 января 2027 года.",
       "Here is what you will be able to hold, wear or hang on a wall: the Inspira-X breathing trainer, the DAAT crystal, authors' paintings on ASRP.art, clothes, Tarot cards and chocolate. The shop is still being built, so you cannot buy them there yet. The first launch, the crystal, is planned for 12 January 2027."),
 body=[
 h("Как идея доходит до покупателя", "How an idea reaches a buyer"),
 s("art", "Inspira-X: исследование, образец, краудфандинг, магазин", "Inspira-X: a study, a sample, crowdfunding, a shop",
   ("flask", ("Исследование", "77 человек"), ("A study", "77 people"), None), ("wrench", ("Образец", "уже собран"), ("A sample", "already built"), "dev"), ("rocket", ("Краудфандинг", "апрель 2027"), ("Crowdfunding", "April 2027"), "plan"), ("cart", ("Магазин", "вход по ASRP ID"), ("The shop", "with an ASRP ID"), "dev")),
 p("Посмотрите на **{PRODUCT_INSPIRA_X|Inspira-X}**. ASRP изучала дыхание: 77 человек занимались четыре недели, о работе вышла {https://doi.org/10.66082/asrp-2026-001|статья}. Теперь есть рабочий образец тренажёра: два пояса следят за дыханием, датчик ЭКГ за сердцем, а программа ведёт по 22 методикам. Краудфандинг намечен на 13 апреля 2027 года и должен оплатить первую партию. Это не медицинское изделие.",
   "Look at **{PRODUCT_INSPIRA_X|Inspira-X}**. ASRP studied breathing: 77 people practised for four weeks, and {https://doi.org/10.66082/asrp-2026-001|a paper} came out. Now there is a working sample of the trainer: two belts follow the breath, an ECG sensor follows the heart, and a program guides you through 22 methods. Crowdfunding is planned for 13 April 2027 and should pay for the first batch. It is not a medical device."),
 h("Что стоит на полке", "What is on the shelf"),
 e("inspira", "inspira", "PRODUCT_INSPIRA_X", "Inspira-X", "Inspira-X", "dev", "Для тех, кто сам занимается дыханием, и для учеников школы. По плану станет прибором курса дыхательных практик.", "For people who practise breathing on their own and for the school's students. It is planned as the device of the breathing course."),
 e("daat", "daat", "PRODUCT_DAAT_CRYSTAL", "Кристалл DAAT", "DAAT crystal", "dev", "Диск из медного купороса, выращенный как предмет искусства. В серии 32 номера, цена 3 500 долларов, кампания намечена на 12 января 2027 года.", "A disc of copper sulphate grown as an object of art. The series has 32 numbers, the price is 3,500 dollars, and the campaign is planned for 12 January 2027."),
 e("art", "art", "PRODUCT_ART", "ASRP.art", "ASRP.art", "built", "Площадка, где работу позже можно будет купить вместе с паспортом. Документы независимо проверяют три эксперта, автор получит 80 % цены.", "A marketplace where a work can later be bought together with its passport. Three experts check the documents independently, and the author will receive 80% of the price."),
 e("fashion", "fashion", "PRODUCT_FASHION", "ASRP.fashion", "ASRP.fashion", "plan", "Одежда из живых тканей, выращенных из растений, бактерий и грибов. Задуманы три линии: для танца, для ночи и на каждый день.", "Clothes from living textiles grown from plants, bacteria and fungi. Three lines are planned: for dance, for the night and for every day."),
 e("goods", "~box", "GOODS_AND_CROWDFUNDING", "Товары и запуски 2027 года", "Goods and launches of 2027", "dev", "Учебные карты Таро, дневник снов «Тридцать утр», шоколад «Канал 19», набор электроники, книги. У каждой вещи указана готовность и дата, если она назначена.", "Tarot study cards, the dream diary Thirty Mornings, Channel 19 chocolate, an electronics kit, books. Each has its readiness and a date, if one is set."),
 h("С чем это связано", "What it is linked with"),
 p("""**Уже есть**

- **Исследование → прибор.** Пилот {PRODUCT_INSPIRA_X|Inspira-X} опубликован в {PRODUCT_JOURNAL|журнале ASRP.science}.

**Строится или в планах**

- **Сон → картина.** Художник записывает сон, и с этой записи начинается работа для {PRODUCT_ART|ASRP.art}.
- **Картина → биржа.** Проверенную работу покажут на {PRODUCT_EXCHANGE|ASRP.exchange}. Автор сам решит, оставить права, продать их или дать лицензию.
- **Курс → прибор.** Inspira-X станет прибором курса {SCHOOL|«Дыхательные практики»}.
- **Школа → кристалл.** Выпускник-оператор проверит {PRODUCT_DAAT_CRYSTAL|кристалл DAAT} перед продажей.
- **Курс Таро → карты.** Учебная колода намечена на июнь 2027 года.

{HOW_PROJECTS_CONNECT#искусство-и-движение~art-and-movement|Все связи искусства}, {HOW_PROJECTS_CONNECT#товары-и-питание~goods-and-nutrition|товаров} и {HOW_PROJECTS_CONNECT#приборы-команды-и-природа~devices-teams-and-nature|приборов} со схемами.""",
   """**Exists today**

- **Study → device.** The {PRODUCT_INSPIRA_X|Inspira-X} pilot is published in the {PRODUCT_JOURNAL|ASRP.science journal}.

**Being built or planned**

- **Dream → painting.** An artist records a dream, and a work for {PRODUCT_ART|ASRP.art} begins with that record.
- **Painting → exchange.** A reviewed work will be shown on {PRODUCT_EXCHANGE|ASRP.exchange}. The author decides whether to keep the rights, sell them or give a licence.
- **Course → device.** Inspira-X will be the device of the {SCHOOL|breathing course}.
- **School → crystal.** A graduate operator will check the {PRODUCT_DAAT_CRYSTAL|DAAT crystal} before sale.
- **Tarot course → cards.** The study deck is planned for June 2027.

{HOW_PROJECTS_CONNECT#искусство-и-движение~art-and-movement|All links of art}, {HOW_PROJECTS_CONNECT#товары-и-питание~goods-and-nutrition|goods} and {HOW_PROJECTS_CONNECT#приборы-команды-и-природа~devices-teams-and-nature|devices}, with diagrams."""),
 h("Что можно купить уже сейчас", "What you can buy right now"),
 e("sells", "~cart", "WHAT_ASRP_SELLS", "Всё, что продаёт ASRP", "Everything ASRP sells", None, "Сегодня в продаже курсы школы, а обучение команды и разработку делают по заявке. Остальное стоит в том же списке со стадией и планом.", "The school's courses are on sale today; team training and software are done on request. Everything else is in the same list with its stage and plan."),
])

P["media"] = dict(file="MEDIA_AND_JOURNAL", col="#38bdf8", t=("Медиа", "Media"), head=(("Одно открытие,", "разные голоса."), ("One discovery,", "many voices.")), sub=("Какой слышнее вам?", "Which one reaches you?"),
 desc=("Ночное море и маяк. В его луче плывут три знака: научная статья, материал СМИ и видео.", "A sea at night and a lighthouse. Three signs float in its beam: a scientific paper, a news story and a video."),
 lead=("Исследование мало провести, о нём нужно рассказать, и каждому на его языке. Журнал говорит со специалистом, ASRP.media с широким читателем, а видео и посты с тем, у кого есть одна минута.",
       "Doing the research is not enough; it has to be told, to each reader in their own language. The journal speaks to specialists, ASRP.media to the general reader, videos and posts to someone with a minute to spare."),
 body=[
 h("Как одна тема находит читателя", "How one topic finds its reader"),
 s("media", "Научная статья, материалы СМИ, бот школы, курс", "A scientific paper, media stories, the school's bot, a course",
   ("page", ("Статья", "для специалистов"), ("A paper", "for specialists"), None), ("doc2", ("20 материалов", "для всех"), ("20 stories", "for everyone"), None), ("chat", ("Бот", "с дневником снов"), ("The bot", "with a dream diary"), "works"), ("cap", ("Курс", "для тех, кто хочет сам"), ("A course", "to try it yourself"), "works")),
 p("Так было с осознанными снами. В 2023 году {https://doi.org/10.15761/JBN.1000134|научная статья} описала метод, и в том же году ASRP.media выпустило о снах 20 материалов. Часть из них зовёт читателя в бот школы, а оттуда путь ведёт к курсу. Сколько человек прошло его целиком, пока не записано; сами шаги разобраны на странице {CHAINS|«Что уже работает вместе»}.",
   "This is what happened with lucid dreams. In 2023 {https://doi.org/10.15761/JBN.1000134|a scientific paper} described the method, and the same year ASRP.media published 20 stories about dreams. Some of them invite the reader into the school's bot, and from there the road leads to the course. How many people went all the way is not recorded yet; the steps are set out on the page {CHAINS|What already works together}."),
 h("Где читать и смотреть", "Where to read and watch"),
 e("media", "media", "PRODUCT_MEDIA", "ASRP.media", "ASRP.media", "works", "Собственное СМИ ASRP с казахстанской лицензией: интервью и статьи о снах, технологиях, здоровье и науке. Черновики помогают готовить ИИ-агенты, публикуют люди. Читать можно на {https://asrp.media|asrp.media}.", "ASRP's own media outlet, licensed in Kazakhstan: interviews and stories on dreams, technology, health and science. AI agents help with drafts, people publish. Read it at {https://asrp.media|asrp.media}."),
 e("journal", "science", "PRODUCT_JOURNAL", "Журнал ASRP.science", "The ASRP.science journal", "works", "Журнал, который ASRP издаёт сама. Вышли три статьи с DOI: о {https://doi.org/10.66082/asrp-2026-001|дыхательной системе Inspira-X}, о {https://doi.org/10.66082/asrp-2026-002|реинкарнации как предмете изучения} и о {https://doi.org/10.66082/asrp-2026-003|гиперболическом поле}. Интерфейс {https://asrp.science|сайта~the site} есть на 15 языках.", "A journal ASRP publishes itself. Three papers with a DOI are out: on the {https://doi.org/10.66082/asrp-2026-001|Inspira-X breathing system}, on {https://doi.org/10.66082/asrp-2026-002|reincarnation as a subject of study} and on the {https://doi.org/10.66082/asrp-2026-003|hyperbolic field}. {https://asrp.science|сайта~The site} has an interface in 15 languages."),
 e("channels", "~play", "MEDIA_AND_CHANNELS", "Каналы и темы", "Channels and topics", None, "YouTube, Telegram, короткие видео, LinkedIn: где ASRP ведёт каналы и как одно исследование превращается в лекцию, пост и ролик. Журналист найдёт здесь темы для разговора.", "YouTube, Telegram, short video, LinkedIn: where ASRP has channels and how one study becomes a lecture, a post and a clip. A journalist will find topics to discuss here."),
 p("О том, как всё это связано и как зарабатывает ASRP, готовится {VIDEO|новый фильм}.", "A {VIDEO|new film} on how it all fits together and how ASRP earns is being made."),
 h("Что пишут другие", "What others write"),
 p(f"[Архив прессы]({GH}ASRP_ASRP.press_Documents) хранит 61 публикацию с 29 сайтов за 2021–2026 годы. Больше половины, 36, написали другие издания.",
   f"The [press archive]({GH}ASRP_ASRP.press_Documents) keeps 61 publications from 29 sites, 2021–2026. More than half of them, 36, come from other outlets."),
 h("С чем это связано", "What it is linked with"),
 p("""**Уже есть**

- **Статья → школа.** Материалы ASRP.media приводят читателей в {SCHOOL|школу} и в бот с дневником снов.
- **Агенты → редакция.** {AION_AND_AGENTS|ИИ-агенты} готовят черновики, публикуют люди.
- **Исследования → журнал.** ASRP публикует свои {RESEARCH_AND_IP|исследования} в ASRP.science.

**Строится или в планах**

- **Журнал → медиа.** ASRP.media будет пересказывать статьи журнала простыми словами.
- **Баннер → магазин.** Баннеры в статьях поведут к {GOODS_AND_CROWDFUNDING|товарам}.

{HOW_PROJECTS_CONNECT#медиа-и-журнал~media-and-journal|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Story → school.** ASRP.media stories bring readers to the {SCHOOL|school} and to the dream diary bot.
- **Agents → newsroom.** {AION_AND_AGENTS|AI agents} prepare drafts, people publish.
- **Research → journal.** ASRP publishes its {RESEARCH_AND_IP|studies} in ASRP.science.

**Being built or planned**

- **Journal → media.** ASRP.media will retell the journal's papers in plain words.
- **Banner → shop.** Banners in stories will lead to the {GOODS_AND_CROWDFUNDING|goods}.

{HOW_PROJECTS_CONNECT#медиа-и-журнал~media-and-journal|All links of this section in a diagram}."""),
 h("Если вы хотите писать сами", "If you want to write"),
 p("Автору нужна одна аккредитация на asrp.tech, и её признают журнал, СМИ, школа и арт-площадка. С платной публикации 80 % получает автор. Подробнее о роли автора: {ROLES#автор~author|«Ваша роль в экосистеме»~Your role in the ecosystem}.",
   "An author needs one accreditation on asrp.tech, and the journal, the media outlet, the school and the art marketplace all accept it. The author receives 80% of a paid publication. More on the author's role: {ROLES#автор~author|«Ваша роль в экосистеме»~Your role in the ecosystem}."),
])

P["tech"] = dict(file="TECHNOLOGY_AND_AI", col="#22d3ee", t=("Технологии и ИИ", "Technology and AI"), head=(("Готовят агенты,", "решает человек."), ("Agents prepare,", "a person decides.")), sub=("Как это устроено?", "How does it work?"),
 desc=("Слева облако из десятков связанных точек, это ИИ-агенты. От них к человеку идёт готовый черновик, и человек ставит на нём зелёную отметку.", "On the left a cloud of dozens of linked dots, the AI agents. A finished draft goes from them to a person, who puts a green mark on it."),
 lead=("Небольшая команда ведёт много проектов сразу. Ей помогают две вещи: общая основа, где у всех один аккаунт и одна оплата, и ИИ-агенты, которые берут на себя черновую работу. Последнее слово остаётся за людьми.",
       "A small team runs many projects at once. Two things help: a shared base with one account and one payment for all, and AI agents that take on the rough work. People keep the last word."),
 body=[
 h("Один вход для всех проектов", "One entrance for every project"),
 s("tech", "Один аккаунт, покупка, общая оплата, доступ", "One account, a purchase, a shared payment, access",
   ("person", ("Вход", "один ASRP ID"), ("Sign in", "one ASRP ID"), "works"), ("cart", ("Выбор", "например, курс"), ("Choose", "say, a course"), "works"), ("coin", ("Оплата", "общая для всех"), ("Pay", "shared by all"), "built"), ("key", ("Доступ", "открывается сам"), ("Access", "opens by itself"), "built")),
 p("Читатель регистрируется один раз и входит в школу, журнал, СМИ и на арт-площадку под одним именем. За этим стоит общая служба asrp.tech. Проектам не нужно строить собственные аккаунты и кассы, поэтому новый может начать продажи быстрее.",
   "A reader signs up once and enters the school, the journal, the media outlet and the art marketplace under one name. A shared service, asrp.tech, stands behind this. Projects need no accounts or tills of their own, so a new one can start selling sooner."),
 e("backbone", "asrp", "TECH_BACKBONE", "asrp.tech, хребет экосистемы", "asrp.tech, the backbone", "works", "Кто вошёл, аккредитован ли автор, что оплачено: на эти вопросы отвечает asrp.tech. Что человеку можно делать дальше, решает сам продукт.", "Who has signed in, whether the author is accredited, what is paid for: asrp.tech answers these. What a person may do next is up to each product."),
 h("Как работают ИИ-агенты", "How the AI agents work"),
 p("В иерархии ASRP 915 ИИ-агентов, и у каждого письменно описана своя роль. В редакции ASRP.media, например, 30 агентов готовят черновики, но каждая публикация проходит через двух разных людей. Опубликовать что-нибудь сам агент не может.",
   "ASRP's hierarchy has 915 AI agents, each with a role described in writing. In the ASRP.media newsroom, for example, 30 agents prepare drafts, but every publication passes through two different people. No agent can publish anything on its own."),
 e("aion", "~gear", "AION_AND_AGENTS", "AION и иерархия агентов", "AION and the agents hierarchy", "dev", "AION строят для особенно сложной техники: собрать документы и снимки, сравнить гипотезы, рассчитать проект, отдать на проверку. Сегодня это внутренний прототип, полный цикл пока только описан.", "AION is being built for especially complex technology: gather documents and images, compare hypotheses, calculate a design, have it checked. Today it is an internal prototype; the full cycle is only described so far."),
 h("С чем это связано", "What it is linked with"),
 p("""**Уже есть**

- **Один аккаунт.** С ним работают {SCHOOL|школа}, {PRODUCT_MEDIA|ASRP.media}, {PRODUCT_JOURNAL|ASRP.science} и {PRODUCT_ART|ASRP.art}.
- **AION → школа.** Пакет {AION_AND_AGENTS|AION} сверяет курс с его версией на сайте.
- **Агенты → медиа.** Они готовят черновики, решают люди.

**Строится или в планах**

- **AION → агенты.** AION будет выбирать под каждую задачу подходящего агента.
- **Заказы → исследования.** Часть дохода от {CONTRACT_ENGINEERING|разработки на заказ} ASRP хочет направлять на исследования.

{HOW_PROJECTS_CONNECT#общая-основа~shared-base|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **One account.** The {SCHOOL|school}, {PRODUCT_MEDIA|ASRP.media}, {PRODUCT_JOURNAL|ASRP.science} and {PRODUCT_ART|ASRP.art} all use it.
- **AION → school.** An {AION_AND_AGENTS|AION} package compares a course with its version on the site.
- **Agents → media.** They prepare drafts, people decide.

**Being built or planned**

- **AION → agents.** AION will choose the right agent for each task.
- **Orders → research.** ASRP wants part of the income from {CONTRACT_ENGINEERING|contract engineering} to go to research.

{HOW_PROJECTS_CONNECT#общая-основа~shared-base|All links of this section in a diagram}."""),
 h("Разработка для других", "Software for others"),
 e("contract", "~wrench", "CONTRACT_ENGINEERING", "Разработка по договору", "Contract engineering", "works", f"Инженеры ASRP пишут программы и для внешних клиентов: телефонию, голосовой ИИ, платформы для офисной работы. Два примера без имён клиентов лежат в [открытом портфолио]({GH}asrp-portfolio-public).", f"ASRP's engineers also write software for outside clients: telephony, voice AI, platforms for office work. Two examples, clients not named, are in the [open portfolio]({GH}asrp-portfolio-public)."),
 p("Откуда ИИ-ассистенты узнают об ASRP, рассказывает раздел {@REPOSITORIES|«Память и хабы»~Memory and hubs}.", "How AI assistants learn about ASRP is told in the section {@REPOSITORIES|«Память и хабы»~Memory and hubs}."),
])

P["earn"] = dict(file="HOW_ASRP_EARNS", col="#facc15", t=("Как мы зарабатываем", "How ASRP earns"), head=(("Что крутит", "это колесо?"), ("What turns", "this wheel?")), sub=("Читатели, курсы и вещи", "Readers, courses and objects"),
 desc=("Водяная мельница ночью. Вода по жёлобу несёт монеты, они крутят колесо, и по реке часть монет течёт дальше.", "A water mill at night. Water carries coins along a flume, they turn the wheel, and some of the coins flow on down the river."),
 lead=("У ASRP покупают, через ASRP покупают, ASRP заказывают, а позже будут платить за доступ. Курс можно купить, а разработку заказать уже сегодня. Часть дохода предназначена для новых исследований; это план.",
       "People buy from ASRP, buy through ASRP, order from ASRP and later will pay for access. A course can be bought and software ordered today. Part of the income is meant for new research; that is the plan."),
 body=[
 h("Один оборот колеса", "One turn of the wheel"),
 s("earn", "Статья, аккаунт, покупка, оплата, исследования", "A story, an account, a purchase, a payment, research",
   ("page", ("Статья", "привлекла"), ("A story", "draws you in"), "works"), ("person", ("Аккаунт", "один на всё"), ("An account", "one for all"), "works"), ("cart", ("Покупка", "например, курс"), ("A purchase", "say, a course"), "works"), ("coin", ("Оплата", "80 % автору"), ("Payment", "80% to author"), "built"), ("flask", ("Наука", "новый вопрос"), ("Research", "a new question"), "plan")),
 p("Человек прочитал статью, завёл аккаунт и купил курс. Если курс авторский и стоит 3 740 долларов, автор получает 2 992, а ASRP 748. Собственные курсы ASRP так не делятся. Доля ASRP по плану идёт на исследования, они дают новую статью, и колесо делает следующий оборот. Меценатство и гранты стоят отдельно: это поддержка, а не доход.",
   "A person read a story, opened an account and bought a course. If an outside author made the course and it costs 3,740 dollars, the author receives 2,992 and ASRP 748. ASRP's own courses are not split this way. ASRP's share is meant for research, research gives a new paper, and the wheel turns again. Gifts and grants stand apart: they are support, not income."),
 e("wheel", "~wheel", "MONEY_WHEEL", "Как зарабатывает ASRP: подробно", "How ASRP earns, in detail", None, "Четыре способа зарабатывать и каждый шаг продажи. У любой суммы сказано, откуда она известна, а в конце — чего колесу ещё не хватает.", "The four ways to earn and every step of a sale. Each sum says how it is known, and the end lists what the wheel still lacks."),
 e("list", "~cart", "WHAT_ASRP_SELLS", "Что продаётся и за сколько", "What is sold and for how much", None, "Один список: курсы, обучение команд, разработка, искусство и вещи, у каждой строки стадия и цена, если она назначена.", "One list: courses, team training, software, art and objects, each with its stage and a price if one is set."),
 h("Восемь кругов и дорога одного человека", "Eight circles and one person's road"),
 e("lines", "~map", "PRODUCT_LINES", "От курса до товара и роли", "From a course to a product and a role", None, "Основатель ASRP описал восемь кругов, по которым могут идти деньги: кристалл, журнал, сны, UAP, шоколад и другие. Рядом шесть дорог, которые может пройти один человек.", "ASRP's founder described eight circles that money can follow: the crystal, the journal, dreams, UAP, chocolate and others. Beside them are six roads one person can take."),
 e("chains", "~link", "CHAINS", "Что уже работает вместе", "What already works together", None, "Семь цепочек, где одно действительно привело к другому. Видно, какие шаги записаны и какого звена не хватает.", "Seven chains where one thing really led to another. You can see which steps are recorded and which link is missing."),
 e("engine", "~play", "MONEY_ENGINE_TZ", "Генератор денег: замысел основателя", "The money engine: the founder's design", None, "Техническое задание Дениса Банченко от 1 декабря 2026 года. По нему сделана {https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/|интерактивная модель~interactive model}: откройте её и проследите путь денег сами.", "Denis Banchenko's specification of 1 December 2026. An {https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/|интерактивная модель~interactive model} was made from it: open it and follow the money yourself."),
 h("Что может появиться дальше", "What may come next"),
 p("Какие направления способны приносить деньги, разобрано в двух обзорах. {PATHS_TO_MONEY_PRODUCTS|Пути к деньгам: продукты} — об искусстве, медиа, школе, танце, одежде и кристаллах. {PATHS_TO_MONEY_RESEARCH|Пути к деньгам: исследования} — об изучении UAP, плазме крови, растениях и прогнозах GFS.",
   "Two reviews look at which directions could bring money. {PATHS_TO_MONEY_PRODUCTS|Paths to money: products} covers art, media, the school, dance, clothing and crystals. {PATHS_TO_MONEY_RESEARCH|Paths to money: research} covers the UAP study, blood plasma, plants and GFS forecasts."),
])

P["company"] = dict(file="COMPANY", col="#a5b4ce", t=("Компания", "Company"), head=(("Идея, колба", "и строка кода."), ("An idea, a flask", "and a line of code.")), sub=("Кто стоит за ASRP?", "Who stands behind ASRP?"),
 desc=("Денис Банченко, Валерия Овсянникова и Михаил Капустин подняли знаки своей работы: лампочку, колбу и строку кода.", "Denis Banchenko, Valeria Ovseannicova and Mykhailo Kapustin hold up the signs of their work: a light bulb, a flask and a line of code."),
 lead=("ASRP — частная исследовательская группа на ранней стадии. Сейчас в команде Денис Банченко, Валерия Овсянникова и Михаил Капустин. Здесь можно узнать, кто за что отвечает, проверить документы двух юридических лиц и увидеть, что построено.",
       "ASRP is an early-stage private research group. The team today is Denis Banchenko, Valeria Ovseannicova and Mykhailo Kapustin. Here you can see who is responsible for what, check the papers of the two legal entities and find out what is built."),
 body=[
 h("Начните с пяти минут", "Start with five minutes"),
 e("five", "~clock", "ASRP_IN_FIVE_MINUTES", "ASRP за пять минут", "ASRP in five minutes", None, "Для тех, кто слышит об ASRP впервые: главная мысль, школа, деньги и планы простыми словами.", "For those hearing about ASRP for the first time: the main idea, the school, the money and the plans in plain words."),
 e("glance", "~eye", "AT_A_GLANCE", "Коротко и с подтверждениями", "At a glance, with proof", None, "Для тех, кто любит проверять: что есть сегодня и чем подтверждено каждое утверждение.", "For those who like to check: what exists today and what backs each statement."),
 h("Люди и документы", "People and papers"),
 e("team", "~person", "TEAM", "Команда", "Team", None, "Денис Банченко, основатель и генеральный директор. Валерия Овсянникова, основатель и главный биомедицинский инженер. Михаил Капустин, сооснователь и технический директор.", "Denis Banchenko, founder and CEO. Valeria Ovseannicova, founder and chief biomedical engineer. Mykhailo Kapustin, co-founder and CTO."),
 e("legal", "~seal", "LEGAL_ENTITIES", "Юридические лица", "Legal entities", None, "Компания ASRP LLC во Флориде и ТОО «Перспективные Научно-Исследовательские Разработки» в Казахстане: номера, даты и ссылки на государственные реестры.", "ASRP LLC in Florida and a limited partnership in Kazakhstan: numbers, dates and links to the state registers."),
 h("Откуда и куда", "Where from and where to"),
 s("company", "2017 компания, 2020 школа, 2023 статья, 2026 журнал", "2017 the company, 2020 the school, 2023 a paper, 2026 the journal",
   ("flag", ("2017", "компания во Флориде"), ("2017", "a company in Florida"), None), ("cap", ("2020", "первые лекции"), ("2020", "the first lectures"), None), ("page", ("2023", "статья о снах"), ("2023", "a paper on dreams"), None), ("globe", ("2026", "свой журнал"), ("2026", "a journal of its own"), None)),
 p("Компания появилась во Флориде в 2017 году. В 2020 году начались лекции, из которых выросла школа, в 2023-м вышла {https://doi.org/10.15761/JBN.1000134|статья об осознанных снах}, а к 2026-му у ASRP уже свой журнал и семь патентных заявок её исследователей.",
   "The company was registered in Florida in 2017. In 2020 came the lectures that grew into the school, in 2023 {https://doi.org/10.15761/JBN.1000134|the paper on lucid dreams}, and by 2026 ASRP had a journal of its own and seven patent applications by its researchers."),
 e("status", "~check", "STATUS_TODAY", "Что построено сегодня", "What is built today", None, "Все проекты на одной карте и четыре стадии: работает, построено, в разработке, в планах.", "Every project on one map and four stages: running, built, in development, planned."),
 e("roadmap", "~map", "ROADMAP", "Дорожная карта", "Roadmap", "plan", "Пять этапов, от проверки гипотез до сложных рынков. Это план, записанный во втором квартале 2026 года.", "Five phases, from testing hypotheses to demanding markets. This is the plan as written in the second quarter of 2026."),
 p("Кто кому что даёт, видно на странице {HOW_PROJECTS_CONNECT|«Как связаны проекты»}: восемь схем и 92 связи, из них 20 уже есть.", "The page {HOW_PROJECTS_CONNECT|How the projects connect} shows who gives what to whom: eight diagrams and 92 links, 20 of which exist today."),
 e("ecosystem", "~graph", "ECOSYSTEM", "Экосистема подробно", "The ecosystem in detail", None, "Самая полная страница: стратегический тезис, все части ASRP, потоки данных и денег между ними.", "The fullest page: the strategic thesis, every part of ASRP and the flows of data and money between them."),
 e("history", "~shelf", "HISTORY_2026Q2", "Как всё выглядело весной 2026 года", "How it looked in spring 2026", None, "Девять рисунков второго квартала сохранены без изменений, и под каждым сказано, что стало иначе.", "Nine figures from the second quarter are kept unchanged, and under each one it says what is different now."),
])
