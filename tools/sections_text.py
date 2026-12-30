"""Texts of the section pages, Russian and English side by side.
{PAGE|text} is a link to docs/PAGE, {PAGE#ru~en|text} the same with an anchor, {@FILE|text} another section page, {^PATH|text} a page from the repository root."""
GH = "https://github.com/AdvancedScientificResearchProjects/"
RG = "https://www.researchgate.net/publication/"
def h(ru, en): return ("h", ru, en)
def p(ru, en): return ("p", ru, en)
def e(tile, icon, page, ru, en, stage, tru, ten): return ("e", tile, icon, page, (ru, en), stage, (tru, ten))
def fan(name, dru, den, *st): return ("fan", name, (dru, den), st)
def road(name, dru, den, ins, hub, outs): return ("road", name, (dru, den), (ins, hub, outs))
def s(name, dru, den, *st): return ("story", name, (dru, den), st)
def links(name, dru, den, hub, ins, outs): return ("links", name, (dru, den), (ins, hub, outs))
P = {}

P["gms"] = dict(file="GMS_AND_GFS", col="#a78bfa", t=("Экономика сознания", "Consciousness economy"), head=(('У сна и у идеи', 'будут автор и цена.'), ('An author and a price', 'for a dream or an idea.')), sub=('Так задумана экономика сознания', 'The consciousness economy as planned'),
 desc=("Ночь, над городом плывёт кит из сна, человек сидит в постели. Вокруг него светятся знаки: кисть, волна, график, лампочка и звезда. Это картины, движения, прогнозы, идеи и расклады Таро.", "Night. A whale from a dream floats over a city, a person sits up in bed. Signs glow around them: a brush, a wave, a chart, a light bulb and a star. They stand for paintings, movements, forecasts, ideas and Tarot spreads."),
 lead=("Человек пишет картину, придумывает движение, запоминает сон, предсказывает событие. Всё это создано его сознанием, но у такой работы редко бывает запись, имя автора и цена. ASRP строит систему, где они появятся. Это и называется экономикой сознания. Два первых шага уже сделаны: работает дневник снов и построена арт-площадка.",
       "A person paints, invents a movement, remembers a dream, foresees an event. All of it is made by their mind, yet such work rarely has a record, an author's name and a price. ASRP is building a system where it will. This is what we call the consciousness economy. Two first steps are done: the dream diary is running and the art platform is built."),
 body=[
 h("Зачем это придумали", "Why it was invented"),
 p("Фундаментальной науке трудно найти деньги: её результат часто виден через много лет. В {https://doi.org/10.55186/2413046X_2023_8_8_414|статье 2023 года} авторы ASRP предложили оплачивать исследования продажей собственных цифровых работ и описали рынок вокруг осознанных снов. Биржа с комиссией появилась в планах позже. В статье он назван «Рынок-Банченко». Так человек получает деньги за то, что создал, а наука — на следующий опыт. Рынок пока в планах.",
   "Fundamental science struggles to find money: its results often show only years later. In {https://doi.org/10.55186/2413046X_2023_8_8_414|a 2023 paper} ASRP's authors proposed paying for research by selling their own digital works and described a market around lucid dreams. An exchange with a fee appeared in the plans later. The paper calls it Banchenko-Market. A person is paid for what they made, and science gets its next experiment. The market is still planned."),
 p("Почему сейчас. Программы уже ведут бухгалтерию, переводят тексты и пишут код. Труднее всего им то, что человек делает во сне, в озарении и в искусстве. Основатели ASRP считают, что именно такая работа будет дорожать, и хотят заранее построить для неё то, чего нет: запись, имя автора и цену.",
   "Why now. Programs already keep the books, translate texts and write code. What they find hardest is what a person does in a dream, in a flash of insight and in art. ASRP's founders believe this is the work that will grow in value, and they want to build in advance what it lacks: a record, an author's name and a price."),
 h("Как сон или идея становится вещью", "How a dream or an idea becomes a thing"),
 p("Сам сон продать нельзя, а его запись можно: текст, рисунок, видео движения, а в будущем и сигналы мозга. Похоже на песню: мелодию не потрогать, но у неё есть автор, запись и права. ASRP называет такую запись **ментальным объектом**. У каждого будет автор, описание, категория и номер.",
   "A dream itself cannot be sold, but a record of it can: a text, a drawing, a video of a movement and, in the future, brain signals. It is like a song: you cannot touch a melody, yet it has an author, a recording and rights. ASRP calls such a record a **mental object**. Each will have an author, a description, a category and a number."),
 p("У этих слов в работах ASRP есть и второй, более трудный смысл. В {https://doi.org/10.33140/JIBF.03.01.03|статье 2025 года} ментальный объект — то, что создано сознанием, сохраняет устойчивые форму и содержание, как картина, и что, по мысли авторов, могут воспринять другие люди, даже во сне. Последнее не показано. Весной 2026 года основатели пошли дальше и описали его как устойчивый рисунок активности мозга, который можно найти в записи сигналов и когда-нибудь передать другому человеку. Записать рассказ о сне, измерить сигнал и передать переживание — три разные задачи. Между ними есть ещё один вопрос: удастся ли на новой записи узнать то же состояние. Сегодня можно сделать первое. Второе ASRP планирует исследовать, третье остаётся дальней целью, и показать его группа пока не может.",
   "In ASRP's papers these words also have a second, harder meaning. In a {https://doi.org/10.33140/JIBF.03.01.03|2025 paper} a mental object is something that is made by the mind, keeps a stable form and content, like a painting, and, in the authors' view, can be perceived by other people, even in a dream. The last point has not been shown. In spring 2026 the founders went further and described it as a stable pattern of brain activity that can be found in a recording of signals and one day passed to another person. Writing down the story of a dream, measuring a signal and passing on an experience are three different tasks. Between them lies one more question: can the same state be recognised in a new recording. The first can be done today. ASRP plans to study the second; the third remains a distant goal, and the group cannot show it yet."),
 h("Что сюда входит", "What it includes"),
 e("p-dream", "~moon", "PRODUCT_GFS", "Дневник снов", "Dream diary", "works", "Сон можно записать в дневник в {https://t.me/Arcanum12th_BOT|боте школы}. По плану запись получит номер и имя автора.", "A dream can be written into the diary in the {https://t.me/Arcanum12th_BOT|school's bot}. The plan is to give each record a number and its author's name."),
 e("p-art", "art", "PRODUCT_ART", "Картины и другие работы", "Paintings and other works", "built", "На площадке ASRP.art художник подаёт работу вместе с её описанием, а три эксперта проверяют документы. Продажа работ в разработке.", "On the ASRP.art platform an artist files a work with its description, and three experts check the documents. Sales are in development."),
 e("p-dance", "dance", "PRODUCT_DANCE", "Движения и танец", "Movement and dance", "plan", "Человек запишет своё движение, танцоры повторят его под датчиками, а школа будет преподавать под именем автора. Этим займётся ASRP.dance.", "A person will record a movement of their own, dancers will repeat it with sensors on, and the school will teach it under the author's name. This is the task of ASRP.dance."),
 e("p-gfs", "gfs", "PRODUCT_GFS", "Прогнозы", "Forecasts", "dev", "Система GFS будет сравнивать записи многих людей с новостями и событиями. По замыслу авторов, люди играют в ней роль датчиков; показать, что это работает, ещё предстоит. Поэтому дневник снов в боте для неё не дополнение, а вход: без ежедневных записей ей нечего сравнивать. Покупателями прогнозов могут стать компании.", "The GFS system will compare the records of many people with news and events. As its authors intend, people act as its sensors; that this works is still to be shown. So the dream diary in the bot is not an extra for it but the entrance: without daily records it has nothing to compare. Companies may become the buyers of forecasts."),
 e("p-tarot", "~star", "PRODUCT_EXCHANGE", "Расклады Таро, идеи и озарения", "Tarot spreads, ideas and insights", "plan", "Расклад, решение задачи или внезапная догадка тоже станут записью с автором. Таро здесь — практика и язык образов, а не способ узнать будущее.", "A spread, a solution to a problem or a sudden insight will also become a record with an author. Tarot here is a practice and a language of images, not a way to learn the future."),
 h("Как это будет работать", "How it will work"),
 s("gms", "Создать, записать, проверить, решить, получить награду", "Create, record, check, decide, be rewarded",
   ("brush", ("Создать", "сон, картину, идею"), ("Create", "a dream, a painting"), None), ("pencil", ("Записать", "с именем автора"), ("Record", "with the author's name"), "plan"), ("eye", ("Проверить", "эксперты, события"), ("Check", "experts, events"), "dev"), ("key", ("Решить", "хранить или продать"), ("Decide", "keep it or sell it"), "plan"), ("coin", ("Получить", "оплату и награду"), ("Be rewarded", "payment and Kapusta"), "plan")),
 p("""У каждого шага есть свой проект:

- **Записать.** {PRODUCT_GMS|Global Mental System (GMS)} — общая сеть, в которой хранятся работы и видно, кто автор.
- **Проверить.** Документы картины смотрят эксперты {PRODUCT_ART|ASRP.art}, движение проверят датчиками в {PRODUCT_DANCE|ASRP.dance}. Сны и прогнозы — работа {PRODUCT_GFS|GFS}. Один сон ничего не доказывает. И совпадение, найденное уже после новости, ещё не прогноз. Прогноз нужно записать до события, назвать срок, потом сверить с независимой записью и посчитать и попадания, и промахи. Такого журнала прогнозов пока нет, его предстоит завести. По замыслу, у тех, кто чаще точен, вырастет рейтинг.
- **Решить.** Автор сам выбирает: оставить работу себе, продать или разрешить пользоваться ею за плату. Для этого задумана биржа {PRODUCT_EXCHANGE|ASRP.exchange}.
- **Получить.** Кроме оплаты автор получит {PRODUCT_KAPUSTA|«Капусту»}. Сегодня это внутренний баланс в боте, позже — награда и рейтинг.""",
   """Every step has a project behind it:

- **Record.** {PRODUCT_GMS|Global Mental System (GMS)} is the shared network that keeps the works and shows who the author is.
- **Check.** Experts of {PRODUCT_ART|ASRP.art} look at a painting's documents, and sensors in {PRODUCT_DANCE|ASRP.dance} will check a movement. Dreams and forecasts are the job of {PRODUCT_GFS|GFS}. One dream proves nothing. And a match found after the news is not yet a forecast. A forecast has to be written down before the event, with a date, then checked against an independent record, counting both hits and misses. No such log of forecasts exists yet; it has to be set up. The idea is that those who are accurate more often will gain a higher rating.
- **Decide.** The author chooses: keep the work, sell it, or let others use it for a fee. The {PRODUCT_EXCHANGE|ASRP.exchange} is meant for this.
- **Be rewarded.** Besides payment the author will get {PRODUCT_KAPUSTA|Kapusta}. Today it is an internal balance in the bot; later a reward and a rating."""),
 h("Пример: путь одного сна", "An example: the road of one dream"),
 ("step", "1-bot", p, ("Откройте {https://t.me/Arcanum12th_BOT|бота школы} и запишите сон в дневник. За активность бот начисляет {PRODUCT_KAPUSTA|«Капусту»}, это внутренний баланс, и им можно оплатить толкование сна или комикс по нему. Запоминать сны и управлять ими учит {SCHOOL|школа Arcanum12th}.",
   "Open the {https://t.me/Arcanum12th_BOT|school's bot} and write the dream into the diary. For activity the bot gives {PRODUCT_KAPUSTA|Kapusta}, an internal balance that pays for a dream interpretation or a comic. The {SCHOOL|Arcanum12th school} teaches people to remember and steer their dreams.")),
 ("step", "2-gms", p, ("**{PRODUCT_GMS|Global Mental System (GMS)}** задумана как сеть людей, состояний их сознания и прав на них. Запись попадёт в базу, получит категорию и номер, а аккаунт автора покажет, кому что принадлежит. Устройство сети описано в {https://doi.org/10.33140/JIBF.03.01.03|статье 2025 года}, базу ещё предстоит построить.",
   "The **{PRODUCT_GMS|Global Mental System (GMS)}** is meant to be a network of people, their states of mind and the rights to them. A record will enter the base and get a category and a number, and the author's account will show who owns what. {https://doi.org/10.33140/JIBF.03.01.03|A 2025 paper} describes the design; the base is still to be built.")),
 ("step", "3-gfs", p, ("**{PRODUCT_GFS|Global Forecasting System (GFS)}** отвечает в этой сети за прогнозы. Алгоритм выделит в тексте сна места, людей и предметы и сопоставит их с новостями. Если в двух текстах похожи места, люди и предметы, их сравнит исследователь. Но если новость уже вышла, это только сходство текстов. Для прогноза нужны запись о будущем событии с датой, срок и условие, по которому засчитают попадание; после срока считают и промахи. Для событий в природе сверять записи по плану будет {PRODUCT_ECOMONITOR|EcoMonitor}. Способ подключить программу клиента подготовлен, регулярных прогнозов пока нет.",
   "The **{PRODUCT_GFS|Global Forecasting System (GFS)}** is the forecasting part of the network. An algorithm will pick places, people and objects out of the dream and match them with the news. If two texts share places, people and objects, a researcher compares them. But if the news is already out, this is only a likeness of texts. A forecast needs a dated record about a future event, a deadline and a rule for what counts as a hit; after the deadline the misses are counted too. For events in nature, {PRODUCT_ECOMONITOR|EcoMonitor} is planned as the source to check against. The way to connect a client's program is ready; there are no regular forecasts yet.")),
 ("step", "4-exchange", p, ("**{PRODUCT_EXCHANGE|ASRP.exchange}** станет площадкой, где покупатель описывает, что ищет, а биржа находит подходящие записи: сны, прогнозы, искусство, расклады Таро. Продаётся не сам сон, а право на его запись: автор может оставить её себе, передать права целиком или разрешить использование по лицензии.",
   "**{PRODUCT_EXCHANGE|ASRP.exchange}** will be the place where a buyer describes what they are looking for and the exchange finds matching records: dreams, forecasts, art, Tarot spreads. The author can keep the dream, sell it outright or license it.")),
 ("step", "5-kapusta", p, ("**{PRODUCT_KAPUSTA|«Капуста»}** сегодня внутренний баланс: её получают и тратят в боте. По плану она станет наградой за вклад, большей за запись, которую подтвердило событие, и рейтингом автора. Правила пока не написаны: награда за запись, бонус за совпадение и оценка точности того, кто сформулировал прогноз, имеют разные основания.",
   "**{PRODUCT_KAPUSTA|Kapusta}** is an internal balance today: people earn and spend it in the bot. The plan is to make it a reward for a contribution, a bigger one when an event confirms the dream, and the author's rating.")),
 h("Что помогает человеку", "What helps a person"),
 p("Чтобы создавать, нужны навык, силы и согласие с другими. Навыку учит {SCHOOL|школа}, а ещё два проекта пока в планах.", "To create, a person needs skill, strength and understanding with others. The {SCHOOL|school} teaches the skill; two more projects are planned."),
 e("p-drift", "drift", "PRODUCT_DRIFT", "ASRP.drift", "ASRP.drift", "plan", "Вопрос проекта: можно ли измерить, насколько команда настроена друг на друга, и связано ли это с её общим результатом. Вторая роль: собирать записи сразу нескольких людей, например зрителей одной картины.", "The project's question: can one measure how attuned a team is, and is that linked with its shared result. Its second role: to collect records from several people at once, for example viewers of one painting."),
 e("p-food", "bfs", "PRODUCT_BODY_FOOD", "Body Food System", "Body Food System", "plan", "Личный план питания, который учитывает генетические данные человека. Он задуман как общая часть курсов о снах, экстрасенсорике и бодибилдинге.", "A personal food plan that takes a person's genetic data into account. It is meant as a shared part of the courses on dreams, extrasensory perception and bodybuilding."),
 h("Что приходит в сеть и что из неё выходит", "What comes into the network and what goes out"),
 links("links-gms", "В сеть GMS по плану придут сны из дневника, картины и движения; из неё выйдут записи для GFS и работы для биржи. Сегодня работает одно: бот даёт «Капусту» за записанный сон", "By plan, dreams from the diary, paintings and movements will come into the GMS network; records for GFS and works for the exchange will go out. One thing works today: the bot gives Kapusta for a recorded dream",
   ("moon", ("Экономика", "сознания"), ("Consciousness", "economy")),
   (("pencil", ("Дневник снов", "сон с именем автора"), ("Dream diary", "a dream with its author's name"), 0), ("brush", ("ASRP.art", "картины и их авторы"), ("ASRP.art", "paintings and their authors"), 0), ("person", ("ASRP.dance", "записанные движения"), ("ASRP.dance", "recorded movements"), 0),),
   (("coin", ("«Капуста»", "за записанный сон"), ("Kapusta", "for a recorded dream"), 1), ("chart", ("GFS", "сравнит сон с событиями"), ("GFS", "compares a dream with events"), 0), ("cart", ("ASRP.exchange", "права и прогнозы"), ("ASRP.exchange", "rights and forecasts"), 0),)),
 p("""**Уже есть**

- **Сон → «Капуста».** Бот школы начисляет {PRODUCT_KAPUSTA|«Капусту»} за записанный сон.

**Строится или в планах**

- **Дневник → GMS.** Сон из бота сохранится в {PRODUCT_GMS|GMS} под именем автора.
- **GMS → GFS.** С разрешения автора {PRODUCT_GFS|GFS} сравнит сон с событиями.
- **GFS → биржа.** Прогнозы появятся на {PRODUCT_EXCHANGE|ASRP.exchange}, а прогноз, который сбылся, поднимет рейтинг того, кто его сформулировал.
- **Картина и танец → GMS.** Работы {PRODUCT_ART|ASRP.art} и движения {PRODUCT_DANCE|ASRP.dance} войдут в сеть вместе с именем автора.

{HOW_PROJECTS_CONNECT#права-и-прогнозы~rights-and-forecasts|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Dream → Kapusta.** The school bot gives {PRODUCT_KAPUSTA|Kapusta} for a recorded dream.

**Being built or planned**

- **Diary → GMS.** A dream from the bot will be kept in {PRODUCT_GMS|GMS} under its author's name.
- **GMS → GFS.** With the author's permission {PRODUCT_GFS|GFS} will compare the dream with events.
- **GFS → exchange.** Forecasts will appear on {PRODUCT_EXCHANGE|ASRP.exchange}, and a forecast that came true will raise the rating of the person who made it.
- **Painting and dance → GMS.** Works of {PRODUCT_ART|ASRP.art} and movements of {PRODUCT_DANCE|ASRP.dance} will join the network with the author's name.

{HOW_PROJECTS_CONNECT#права-и-прогнозы~rights-and-forecasts|All links of this section in a diagram}."""),
 p("Кто кому что передаёт во всей экосистеме, нарисовано на странице {HOW_PROJECTS_CONNECT|«Как связаны проекты»}.", "Who passes what to whom across the ecosystem is drawn on the page {HOW_PROJECTS_CONNECT|How the projects connect}."),
])

P["partners"] = dict(file="PARTNERS_AND_PATRONS", col="#fb923c", t=("Партнёрам и меценатам", "For partners and patrons"), head=(('Проверьте наш опыт.', 'Поддержите следующий.'), ('Check our experiment.', 'Back the next one.')), sub=('Лабораториям и меценатам', 'For labs and patrons'),
 desc=("Река между двумя берегами: на одном обсерватория ASRP, на другом город. С обеих сторон навстречу строят мост, в середине остался пролёт, над ним звезда, и двое людей тянутся к ней.", "A river between two shores: ASRP's observatory on one, a city on the other. A bridge is being built from both sides; a gap remains in the middle with a star above it, and two people reach for it."),
 lead=("ASRP хочет оставаться независимой: она не продаёт доли, а работу оплачивают семь разных источников, от меценатов до рекламы. Здесь сказано, что ASRP предлагает каждому, кто приходит, кого ищет сама и с чего начинается разговор. Написать можно на `info@asrp.tech`.",
       "ASRP wants to stay independent: it sells no shares, and seven different sources pay for the work, from patrons to advertising. This page says what ASRP offers to each person who comes, whom it is looking for and how a conversation begins. Write to `info@asrp.tech`."),
 body=[
 s("partners", "Три пути: партнёр начинает с пилота, меценат с поддержки, инвестор с вопросов", "Three ways: a partner starts with a pilot, a patron with support, an investor with questions",
   ("rings", ("Партнёр", "начинает с пилота"), ("A partner", "starts with a pilot"), None), ("heart", ("Меценат", "поддерживает науку"), ("A patron", "supports research"), None), ("chart", ("Инвестор", "задаёт вопросы"), ("An investor", "asks questions"), None)),
 h("Что ASRP предлагает и кого ищет", "What ASRP offers and whom it seeks"),
 p("""- **Автору курса.** Платформу школы, читателей и продвижение; с каждой продажи автор получает 80 %. Ищем экспертов с редким знанием.
- **Учёному.** Журнал с DOI и открытые репозитории с данными, по которым опыт можно повторить. Ищем сильные работы, рецензентов и лаборатории, готовые проверить наши результаты. Ответ «не подтвердилось» нам тоже нужен.
- **Компании.** Пилот, то есть одну небольшую совместную проверку. Например, ASRP изучает, меняет ли гиперболическое поле рост семян, дрожжей и водорослей; тот, кто их выращивает, может проверить это на своём материале. Ещё ASRP {CONTRACT_ENGINEERING|пишет программы на заказ}.
- **Редакции и блогеру.** Темы, интервью и материалы, которых нет у других. Ищем читателей и совместные выпуски.
- **Государственной организации и фонду.** Исследования по заказу и прогнозы {PRODUCT_GFS|GFS}, когда система заработает. Ищем гранты, заказы и доступ к лабораториям.""",
   """- **To a course author.** The school's platform, readers and promotion; the author receives 80% of every sale. We look for experts with rare knowledge.
- **To a scientist.** A journal with DOIs and open repositories with data that let an experiment be repeated. We look for strong papers, reviewers and laboratories ready to test our results. "Not confirmed" is an answer we need too.
- **To a company.** A pilot, that is one small joint test. For example, ASRP studies whether the hyperbolic field changes the growth of seeds, yeast and algae; those who grow them can test it on their own material. ASRP also {CONTRACT_ENGINEERING|writes software to order}.
- **To a newsroom or a blogger.** Topics, interviews and material no one else has. We look for readers and joint issues.
- **To a public body or a foundation.** Research to order and {PRODUCT_GFS|GFS} forecasts once the system runs. We look for grants, orders and access to laboratories."""),
 e("terms", "~rings", "PARTNERSHIPS_AND_TERMS", "Партнёрство и условия", "Partnerships and terms", None, "Та же таблица «предлагаем и ищем» с оговорками, контакты, шесть правил работы и лицензия.", "The same offer-and-seek table with its caveats, contacts, six working rules and the licence."),
 h("С чего начинается разговор", "How a conversation begins"),
 s("partners-talk", "Открытый репозиторий, публикация, пост, отклик, разговор", "An open repository, a publication, a post, a reply, a conversation",
   ("code", ("Репозиторий", "данные и метод"), ("Repository", "data and method"), None), ("page", ("Публикация", "статья или препринт"), ("Publication", "a paper or preprint"), None), ("chat", ("Пост", "когда тема на слуху"), ("A post", "when the topic is live"), None), ("in", ("Отклик", "кто-то ответил"), ("A reply", "someone answers"), None), ("rings", ("Разговор", "переписка, пилот"), ("Conversation", "letters, a pilot"), None)),
 p("ASRP не ждёт, пока её найдут. Она выкладывает данные и метод в открытый репозиторий, публикует статью и рассказывает о ней, когда тема на слуху. Чаще всего в LinkedIn: там видно, кто где работает. Потом отвечает тому, кто откликнулся. Так начались три разговора с лабораториями и компаниями. Договоров по ним пока нет.",
   "ASRP does not wait to be found. It puts data and method into an open repository, publishes a paper and talks about it when the topic is in the air. Most often on LinkedIn, where one can see who works where. Then it answers whoever replied. Three conversations with laboratories and companies began this way. No agreements have come of them yet."),
 e("outreach", "~chat", "OUTREACH", "Внешние контакты", "Outreach", None, "Все шаги этого пути и журнал откликов: кто ответил, когда и на чём разговор остановился.", "Every step of this road and the log of replies: who answered, when and where the conversation stopped."),
 e("track", "~flag", "TRACK_RECORD", "Примеры работ", "Track record", None, "Девять случаев из практики, и удачные, и нет. Например, заявка на государственный грант, подготовку которой остановила отмена всего конкурса.", "Nine cases from practice, both good and bad. One is a public grant application that stopped when the whole competition was cancelled."),
 h("Меценат: поддержать исследования", "A patron: support the research"),
 p("Меценат даёт деньги на науку и ничего не покупает: ни доли, ни товара. Традиция старая: на сайте ASRP вспоминают Медичи, Карнеги и Рокфеллера, на чьи деньги работали художники и открывались библиотеки. Взносы идут на лаборатории, открытые инструменты, подачу статей в журналы и на эти страницы.",
   "A patron gives money to science and buys nothing: no share, no product. The tradition is old: ASRP's site recalls the Medici, Carnegie and Rockefeller, whose money supported artists and opened libraries. Contributions go to laboratories, open tools, journal submissions and these pages."),
 p("Уровни меценатства идут от 100 долларов до 100 тысяч. Меценату обещаны имя на сайте и в публикациях, приглашения на закрытые встречи с командой, личные отчёты о том, на что пошёл вклад, и знакомство с другими меценатами. Можно {https://asrp.tech/ru/patrons~https://asrp.tech/en/patrons|выбрать уровень~choose a tier} или {https://asrp.tech/ru/donate/asrp~https://asrp.tech/en/donate/asrp|помочь один раз~give once}.",
   "Patron tiers run from 100 dollars to 100 thousand. A patron is promised a name on the site and in publications, invitations to closed meetings with the team, personal reports on what the contribution paid for, and contact with other patrons. You can {https://asrp.tech/ru/patrons~https://asrp.tech/en/patrons|выбрать уровень~choose a tier} or {https://asrp.tech/ru/donate/asrp~https://asrp.tech/en/donate/asrp|помочь один раз~give once}."),
 h("Семь источников денег", "Seven sources of money"),
 p("""На странице о финансировании сказано: «ASRP намеренно диверсифицирует финансирование по 7 потокам — так мы выжили 3+ года исследований и остаёмся независимыми». Проще: если один источник иссякнет, работа не остановится, и никто один не решает, что исследовать.

- **Меценаты.** Работает: около 165 тысяч долларов (со слов владельца, не проверено).
- **Реклама и партнёрские ссылки** в ASRP.media. Заявлены как работающие, суммы не опубликованы.
- **Научные гранты.** Заявки готовятся, грантов пока нет.
- **Лицензии на технологии.** Идут разговоры, договоров нет.
- **Краудфандинг.** В планах: {GOODS_AND_CROWDFUNDING|первая кампания} намечена на 12 января 2027 года.
- **Государственные заказы.** Цель.
- **Инвесторы без передачи долей.** Условия описаны на сайте ASRP.

Продажа курсов и разработка на заказ сюда не входят: это уже доход, о нём раздел {@HOW_ASRP_EARNS|«Как мы зарабатываем»~How ASRP earns}.""",
   """The funding page says: "ASRP deliberately diversifies funding across 7 streams — this is how we survived 3+ years of research-heavy work and stay independent." Put simply: if one source dries up, the work does not stop, and no single party decides what is studied.

- **Patrons.** Running: about 165 thousand dollars (the owner's figure, not verified).
- **Advertising and affiliate links** in ASRP.media. Stated as running; sums are not published.
- **Research grants.** Applications are being prepared; no grant yet.
- **Technology licences.** Talks are under way; no agreements.
- **Crowdfunding.** Planned: the {GOODS_AND_CROWDFUNDING|first campaign} is set for 12 January 2027.
- **Public contracts.** A goal.
- **Investors without a transfer of shares.** The terms are described on ASRP's site.

Course sales and contract engineering are not in this list: they are income already, covered in {@HOW_ASRP_EARNS|«Как мы зарабатываем»~How ASRP earns}."""),
 e("funding", "~heart", "FUNDING", "Финансирование и меценаты", "Funding and patrons", None, "Каждый из семи источников подробно, имена тех, кто уже помог, и правила, по которым на этих страницах считают деньги.", "Each of the seven sources in detail, the names of those who have already helped, and the rules by which these pages count money."),
 h("Инвестор: разобраться в картине", "An investor: understand the picture"),
 p("Эти страницы не предложение вложить деньги. Они показывают, какие рынки изучает ASRP, с кем она хочет говорить и как считает свою стоимость.",
   "These pages are not an offer to invest. They show which markets ASRP studies, whom it wants to talk to and how it estimates its own value."),
 e("market", "~chart", "MARKET_ANALYSIS", "Анализ рынков", "Market analysis", None, "Тридцать рынков в цифрах, и у каждой есть источник, дата и цитата. Доводы против стоят рядом с доводами за.", "Thirty markets in figures, each with a source, a date and a quotation. The arguments against stand beside the arguments for."),
 e("targets", "~globe", "TARGET_MARKETS", "Целевые рынки", "Target markets", None, "Восемь отраслей, от клеточного мяса до семян и спортивного питания. Для каждой сказано, что именно ASRP хочет ей предложить и к каким компаниям намерена обратиться. Это цели, а не партнёры.", "Eight industries, from cultured meat to seeds and sports nutrition. For each it says exactly what ASRP wants to offer and which companies it intends to approach. They are targets, not partners."),
 e("valuation", "~coin", "VALUATION_SUMMARY", "Оценка коротко", "Valuation in short", None, "Внутренняя модель в пяти строках: во что обошлось построенное и сколько оно могло бы стоить. Это расчёт, а не рыночная цена.", "An internal model in five lines: what the work so far cost and what it could be worth. It is a calculation, not a market price."),
 p("Вся модель с методами и сценариями — страница другого автора: {VALUATION|«Потенциальная капитализация и прогноз сбора средств»}.", "The whole model with its methods and scenarios is another author's page: {VALUATION|Potential valuation and funding forecast}."),
])

P["repos"] = dict(file="REPOSITORIES", col="#2dd4bf", t=("Память и хабы", "Memory and hubs"), head=(('У каждого утверждения', 'есть статус и источник.'), ('Every statement has', 'a status and a source.')), sub=('Девять открытых хабов для людей и ИИ', 'Nine open hubs for people and AI'),
 desc=("Полка с девятью светящимися книгами, по одной на каждый открытый хаб. Слева человек читает книгу, справа ИИ-ассистент отвечает на вопрос «Что такое ASRP?».", "A shelf with nine glowing books, one for each open hub. On the left a person reads a book; on the right an AI assistant answers the question 'What is ASRP?'"),
 lead=("Знания ASRP были разбросаны примерно по 165 репозиториям, сайтам и журналам. Теперь главное собрано в девяти открытых хабах, и у каждого утверждения указан источник. Это нужно человеку, который хочет проверить. И это нужно ИИ-ассистентам: их всё чаще спрашивают об ASRP вместо поисковика.",
       "ASRP's knowledge used to be scattered over about 165 repositories, sites and journals. Now the essentials are gathered in nine open hubs, and every statement names its source. A person who wants to check needs this. So do AI assistants, which are asked about ASRP more and more often instead of a search engine."),
 body=[
 h("Что происходит с одним утверждением", "What happens to one statement"),
 s("repos", "Утверждение получает источник, затем статус, затем попадает в ответ человеку или ИИ", "A statement gets a source, then a status, then goes into an answer to a person or an AI",
   ("page", ("Утверждение", "«заявок семь»"), ("A statement", "“seven applications”"), None), ("link", ("Источник", "документ и дата"), ("A source", "a document and a date"), None), ("seal", ("Статус", "один из четырёх"), ("A status", "one of four"), None), ("chat", ("Ответ", "человеку и ИИ"), ("An answer", "for people and AI"), None)),
 p("""Возьмём фразу «исследователи ASRP подали семь патентных заявок». В памяти она записана один раз. Рядом стоят документ, из которого это известно, дата и статус. Статусов четыре:

- **Задокументировано:** так написано в документе. Таких записей 462.
- **Заявлено:** так говорит сама ASRP, документа пока нет. Их 698.
- **Открыто:** вопрос не решён. Их 88.
- **Опровергнуто:** документ говорит обратное, рядом стоит исправление. Их 26.

Если цифра изменилась, её правят в одном месте, а страницы собираются из записей заново.""",
   """Take the sentence "ASRP's researchers have filed seven patent applications". The memory holds it once. Beside it stand the document it comes from, a date and a status. There are four statuses:

- **Documented:** a document says so. There are 462 such records.
- **Stated:** ASRP itself says so, with no document yet. 698 of them.
- **Open:** the question is not settled. 88 of them.
- **Refuted:** a document says the opposite, and a correction stands beside it. 26 of them.

When a number changes, it is corrected in one place, and the pages are rebuilt from the records."""),
 e("facts", "~check", "MEMORY_FACTS", "Факты в памяти", "Memory facts", None, "Цифры, патентные заявки, роли и суммы с этих страниц, и рядом с каждой её запись в памяти: статус, источник и формулировка.", "The figures, patent applications, roles and sums from these pages, each beside its record in the memory: status, source and wording."),
 h("Зачем это ИИ-ассистентам", "Why AI assistants need this"),
 p("Раньше человек искал компанию в поисковике и сам читал её сайт. Теперь он часто спрашивает ИИ-ассистента, например ChatGPT или Claude: «Чем занимается ASRP?» Ассистент отвечает по тому, что нашёл в открытом доступе. Найдёт обрывки и старые цифры, ответит с ошибками.",
   "People used to look a company up in a search engine and read its site themselves. Now they often ask an AI assistant, such as ChatGPT or Claude: \"What does ASRP do?\" The assistant answers from what it finds in the open. If it finds scraps and old figures, it answers with mistakes."),
 p("Поэтому ASRP готовит свои знания так, чтобы машина могла их найти, понять и верно пересказать. Каждый факт записан отдельной строкой с источником. В начале лежит короткий путеводитель для ассистента, файл {^llms.txt|`llms.txt`}: в нём сказано, что это за компания и где что искать. Такая подготовка называется GEO, оптимизация для ИИ-поиска. Это то же, что давно делают для поисковиков, только читатель теперь ассистент.",
   "So ASRP prepares its knowledge in a way that lets a machine find it, understand it and retell it correctly. Every fact is written as a separate line with its source. At the front lies a short guide for the assistant, the file {^llms.txt|`llms.txt`}: it says what the company is and where to look for what. This preparation is called GEO, optimisation for AI search. It is what has long been done for search engines, except that the reader is now an assistant."),
 p("Проверяют это тоже на ИИ. Перед последним выпуском памяти три модели ответили по ней на 24 вопроса об ASRP, и все 72 ответа признаны верными; оценивала их тоже модель. Те же записи читают собственные {@TECHNOLOGY_AND_AI|ИИ-агенты ASRP~ASRP's own AI agents}.",
   "This is tested on AI as well. Before the latest release of the memory three models answered 24 questions about ASRP from it, and all 72 answers were judged correct; the judge was a model too. ASRP's own {@TECHNOLOGY_AND_AI|ИИ-агенты ASRP~AI agents} read the same records."),
 e("layer", "~bulb", "KNOWLEDGE_LAYER", "Слой знаний и GEO", "The knowledge layer and GEO", "works", "Подробно: как хранится факт, какие файлы читают машины и чем память помогает продажам и агентам.", "In detail: how a fact is kept, which files machines read and how the memory helps sales and the agents."),
 h("Девять хабов", "The nine hubs"),
 p("Хаб — это открытая папка на GitHub, где собрано всё по одной теме. Открыть её может любой.", "A hub is an open folder on GitHub that gathers everything on one subject. Anyone can open it."),
 p("**Чтобы проверить**", "**To check**"),
 e("hub-memory", "~graph", f"{GH}ASRP_All_Memory", "ASRP_All_Memory: память компании", "ASRP_All_Memory: the company's memory", "works", "Кто, что, когда и откуда это известно: 1 274 факта о людях, проектах и работах ASRP и связи между ними. С неё начинают и люди, и ИИ.", "Who, what, when and how it is known: 1,274 facts about ASRP's people, projects and works, and the links between them. People and AI both start here."),
 e("hub-research", "~flask", f"{GH}ASRP_Research_Hub", "ASRP_Research_Hub: исследования", "ASRP_Research_Hub: research", "works", "Какие исследования идут и на какой они стадии: 14 исследований, пять из них открыты, 11 публикаций и отчётов.", "Which studies are under way and at what stage: 14 studies, five of them open, 11 publications and reports."),
 e("hub-patents", "~seal", f"{GH}ASRP_Patents_Hub", "ASRP_Patents_Hub: патентные заявки", "ASRP_Patents_Hub: patent applications", "works", "Номера и даты семи заявок, которые исследователи подали от своего имени. Патентов пока не выдано.", "Numbers and dates of the seven applications the researchers filed in their own names. No patent has been granted yet."),
 p("**Чтобы читать**", "**To read**"),
 e("hub-science", "science", f"{GH}ASRP_ASRP.science_Documents", "ASRP_ASRP.science_Documents: статьи журнала", "ASRP_ASRP.science_Documents: the journal's papers", "works", "Три статьи собственного журнала ASRP, у каждой есть DOI.", "Three papers of ASRP's own journal, each with a DOI."),
 e("hub-media", "media", f"{GH}ASRP_ASRP.media_Documents", "ASRP_ASRP.media_Documents: материалы СМИ", "ASRP_ASRP.media_Documents: media stories", "works", "29 материалов ASRP.media из 31, вышедшего на сайте: 18 интервью, девять статей и два исследовательских материала.", "29 of the 31 items published on the ASRP.media site: 18 interviews, nine articles and two research pieces."),
 e("hub-press", "~doc2", f"{GH}ASRP_ASRP.press_Documents", "ASRP_ASRP.press_Documents: что писала пресса", "ASRP_ASRP.press_Documents: what the press wrote", "works", "61 публикация с 29 сайтов за 2021–2026 годы. Больше половины, 36, написали другие издания.", "61 publications from 29 sites, 2021–2026. More than half, 36, come from other outlets."),
 e("hub-school", "education", f"{GH}ASRP_Arcanum12th_Documents", "ASRP_Arcanum12th_Documents: тексты школы", "ASRP_Arcanum12th_Documents: the school's texts", "works", "68 бесплатных текстов школы Arcanum12th, 46 из них на русском и английском.", "68 free texts of the Arcanum12th school, 46 of them in Russian and English."),
 p("**Чтобы выбрать**", "**To choose**"),
 e("hub-courses", "~cap", f"{GH}ASRP_Courses_Catalog", "ASRP_Courses_Catalog: каталог курсов", "ASRP_Courses_Catalog: the course catalogue", "works", "Чему учит каждый курс и кому он подойдёт: 15 курсов, 14 из них в продаже.", "What each course teaches and whom it suits: 15 courses, 14 of them on sale."),
 e("hub-portfolio", "~code", f"{GH}asrp-portfolio-public", "asrp-portfolio-public: программы для клиентов", "asrp-portfolio-public: software for clients", "works", "Два примера программ, сделанных для внешних клиентов. Имена клиентов не названы.", "Two examples of software built for outside clients. The clients are not named."),
 h("Найти нужное", "Find what you need"),
 e("where", "~shelf", "WHERE_THINGS_ARE", "Где что лежит", "Where things are", None, "Все открытые репозитории ASRP, включая пять с кодом и данными исследований: что внутри и зачем туда идти.", "Every open ASRP repository, including five with research code and data: what is inside and why go there."),
 e("graph", "~graph", "^graph/README", "Интерактивный граф", "Interactive graph", "works", "Карта ASRP на второй квартал 2026 года: 147 узлов и 246 связей, которые можно двигать и искать. {https://asrp-graph.surge.sh/preview.html|Открыть граф в браузере~Open the graph in a browser}.", "A map of ASRP as of the second quarter of 2026: 147 nodes and 246 links you can drag and search. {https://asrp-graph.surge.sh/preview.html|Открыть граф в браузере~Open the graph in a browser}."),
 h("Как мы ведём этот архив", "How this archive is kept"),
 p("Пришли по старой ссылке? Страница {OLD_README_LINKS|«Куда переехали старые разделы»} подскажет новый адрес. {RECOMMENDATIONS|Проверка репозиториев агентами} показывает, что в 17 репозиториях стоит починить и в каком порядке. А если хотите пересобрать этот репозиторий сами, откройте {MAINTAINERS|«Для сопровождающих»}.",
   "Came by an old link? The page {OLD_README_LINKS|Where the old sections went} gives the new address. The {RECOMMENDATIONS|agents' review of the repositories} shows what needs fixing in 17 of them and in what order. And to rebuild this repository yourself, open {MAINTAINERS|For maintainers}."),
])

P["research"] = dict(file="RESEARCH", col="#34d399", t=("Исследования и патенты", "Research and patents"), head=(('Публикуем и то,', 'что не подтвердилось.'), ('We also publish', 'what did not hold up.')), sub=('Сны, дыхание, гиперболическое поле, UAP', 'Dreams, breath, the hyperbolic field, UAP'),
 desc=("Раскрытый научный журнал. Слева вопрос, справа график: пунктир показывает, чего ждали, точки показывают, что измерили. Роста нет, на странице стоит красный крестик, и она всё равно открыта для всех. График условный.", "An open scientific journal. On the left is a question, on the right a chart: the dotted line shows what was expected, the dots show what was measured. There is no growth, the page carries a red cross, and it is open to everyone all the same. The chart is only an illustration."),
 lead=("Исследования стоят в центре ASRP. Из них вырастают статьи, приборы, новые проекты, а иногда и курсы. Часть дохода должна финансировать следующие исследования (план). Темы разные: сны, гиперболическое поле, неопознанные явления, свет живой ткани, состояние природы.",
       "Research stands at the centre of ASRP. Papers, devices, new projects and sometimes courses grow out of it. Part of the income is meant to fund the next studies (planned). The subjects differ: dreams, the hyperbolic field, unidentified phenomena, the light of living tissue, the state of nature."),
 body=[
 h("Какие вопросы задаёт ASRP", "The questions ASRP asks"),
 p("""Темы разные, но подход один: взять то, что люди замечают и пока не могут объяснить, и проверить.

- **Сознание и сны.** Можно ли научиться управлять сном, увидеть один сон вдвоём, записать состояние человека и передать его другому? {PRODUCT_GMS|С этого началась GMS}.
- **Сны и события.** Есть ли в снах многих людей подсказки о будущем? Это должна проверить {PRODUCT_GFS|GFS}.
- **Гиперболическое поле.** Может ли поле необычной формы ускорять или замедлять процессы в живой ткани? Это вопрос проекта {PRODUCT_FBHFS|FBHFS}.
- **Необъяснённые явления.** Что можно узнать о странном объекте, если собрать рассказы, снимки, архивы и лабораторные данные вместе? Так устроено {PRODUCT_UAP_STUDY|исследование UAP}.

Всё это гипотезы. Ответ «нет» здесь тоже результат.""",
   """The subjects differ, but the approach is one: take what people notice and cannot yet explain, and test it.

- **Mind and dreams.** Can people learn to steer a dream, share one dream between two, record a person's state and pass it to another? {PRODUCT_GMS|This is where GMS began}.
- **Dreams and events.** Do the dreams of many people hold hints of the future? {PRODUCT_GFS|GFS} is meant to test this.
- **The hyperbolic field.** Can a field of an unusual shape speed up or slow down processes in living tissue? This is the question of {PRODUCT_FBHFS|FBHFS}.
- **Unexplained phenomena.** What can be learnt about a strange object by putting reports, images, archives and laboratory data together? That is how the {PRODUCT_UAP_STUDY|UAP study} works.

All of these are hypotheses. A "no" is a result here too."""),
 h("Как ASRP ведёт исследование", "How ASRP runs a study"),
 s("research-method", "Исследователь учится методу, повторяет опыт, разбирает данные, открывает их и публикует", "A researcher learns the method, repeats the experiment, analyses the data, opens it and publishes",
   ("person", ("Учится", "методу опыта"), ("Learns", "the method"), None), ("flask", ("Повторяет", "и записывает данные"), ("Repeats", "and records data"), None), ("chart", ("Разбирает", "что видно, а что нет"), ("Analyses", "what shows and what not"), None), ("code", ("Открывает", "данные на GitHub"), ("Opens", "data on GitHub"), None), ("page", ("Публикует", "статью или отчёт"), ("Publishes", "a paper or report"), None)),
 p("У лабораторного опыта путь такой. Сначала свой исследователь учится методу и повторяет опыт, пока не получит чистую запись. Так было с плазмой крови: первые попытки биоинженера Валерии Овсянниковой не удались, и опыт получилось провести только после долгой подготовки. Потом данные разбирают и выкладывают в открытый репозиторий вместе с методом, чтобы разбор мог повторить кто угодно. Сам опыт с полем внешняя группа пока повторить не может: устройство излучателя закрыто, и авторы называют это главным ограничением. И только затем пишут статью. У других работ путь иной: теоретическая статья обходится без опыта, а исследование UAP большей частью разбирает архивы.",
   "A laboratory experiment takes this road. First ASRP's own researcher learns the method and repeats the experiment until there is a clean record. So it was with blood plasma: the first attempts of the biomedical engineer Valeria Ovseannicova failed, and the experiment could be run only after long preparation. Then the data is analysed and placed in an open repository together with the method, so that anyone can repeat the analysis. The field experiment itself cannot yet be repeated by an outside group: the design of the emitter is closed, and the authors call this the main limitation. Only after that is a paper written. Other work takes a different road: a theoretical paper needs no experiment, and the UAP study mostly analyses archives."),
 p("Открытые данные не значат, что гипотеза доказана. Действие поля на плазму не подтверждено, у дрожжей воспроизводимого эффекта пока нет, опыт с растениями спланирован, но результатов ещё не дал. Нужны бóльшие выборки и повторения в чужих лабораториях; для этого всё и выложено.",
   "Open data does not mean a proven hypothesis. The field's action on plasma is not confirmed, yeast shows no reproducible effect so far, and the plant test is designed but has given no results yet. Larger samples and repetitions in other laboratories are needed; that is why everything is published."),
 p("Проверяют и сам разбор. Когда модели ИИ оценивали снимки и видели подписи, их ответы менялись: одна модель выбрала один и тот же образец в 8 случаях из 15 вслепую и ни разу с подписями. Теперь учитывают только оценки вслепую. Опубликованные числа ASRP ещё и пересчитывает отдельным открытым кодом и записывает, какие совпали, какие нет и для каких не хватает данных. Это проверка расчёта, а не повтор опыта.",
   "The analysis itself is checked too. When AI models scored the images and could see the labels, their answers changed: one model picked the same sample 8 times out of 15 when blind and never when it saw the labels. Now only blind scores are counted. ASRP also recalculates its published numbers with separate open code and records which ones match, which do not and for which data are missing. This checks the calculation; it does not repeat the experiment."),
 h("Четыре метода работы со снами", "Four methods of working with dreams"),
 p(f"""Работы о снах опираются на методы, названные по именам авторов:

- **Метод Банченко.** Приёмы, которыми несколько человек готовятся увидеть во сне одни и те же заранее выбранные детали.
- **Сеть сновидений Блохина.** Идея группы людей, которые видят сны согласованно.
- **Модель Капустина.** ИИ-программа, которая ищет совпадения в записях снов разных людей.
- **Методика Гривцовой.** Способ измерить и снизить стресс перед практикой: в напряжении человеку трудно осознать себя во сне.

Первые три описаны в [статье 2024 года]({RG}378492219), четвёртый в [отдельной статье]({RG}394039715). Это первые наблюдения: в работе о совпадении снов не было группы для сравнения, а {{https://doi.org/10.33425/2690-8077.1119|работа о прогнозах}} не дала статистически значимого результата. Авторы рассказывают, что большинство статей журналы принимали после четырёх-пяти отказов.""",
   f"""The dream papers rest on methods named after their authors:

- **Banchenko's method.** Techniques by which several people prepare to see the same pre-chosen details in a dream.
- **Blokhin's dream network.** The idea of a group of people dreaming in concert.
- **Kapustin's model.** An AI program that looks for matches in the dream records of different people.
- **Grivtsova's method.** A way to measure and lower stress before practice: a tense person finds it hard to become lucid in a dream.

The first three are described in a [2024 paper]({RG}378492219), the fourth in a [separate paper]({RG}394039715). These are first observations: the paper on matching dreams had no comparison group, and the {{https://doi.org/10.33425/2690-8077.1119|paper on forecasts}} gave no statistically significant result. The authors say most of the papers were accepted by journals after four or five rejections."""),
 h("Кому это может пригодиться", "Who might use the results"),
 p("""У каждого направления есть те, кому ответ был бы нужен. Всё ниже верно, только если гипотеза подтвердится.

- **Поле и растения.** Тем, кто выращивает семена, и фондам, которые заботятся о продовольствии: вопрос в том, меняет ли поле всхожесть.
- **Поле и дрожжи.** Пищевой промышленности: вопрос в скорости брожения.
- **Поле и плазма крови.** Лабораториям, которые изучают свёртывание.
- **Сны и прогнозы.** Компаниям и государственным организациям, которым нужен ранний сигнал о событиях.
- **Неопознанные явления.** Инженерам и исследовательским организациям; из этой работы растёт курс.
- **Дыхание.** Тем, кто тренирует дыхание сам; отсюда вырос Inspira-X.

Что именно ASRP хочет предложить каждой отрасли, сказано в {PATHS_TO_MONEY_RESEARCH|«Путях к деньгам: исследования»} и {TARGET_MARKETS|«Целевых рынках»}.""",
   """Each direction has people who would need the answer. Everything below holds only if the hypothesis is confirmed.

- **The field and plants.** Seed growers and foundations concerned with food: the question is whether the field changes germination.
- **The field and yeast.** The food industry: the question is the speed of fermentation.
- **The field and blood plasma.** Laboratories that study clotting.
- **Dreams and forecasts.** Companies and public bodies that need an early signal about events.
- **Unidentified phenomena.** Engineers and research organisations; a course is growing out of this work.
- **Breathing.** People who train their own breathing; Inspira-X grew from here.

What exactly ASRP wants to offer each industry is set out in {PATHS_TO_MONEY_RESEARCH|Paths to money: research} and {TARGET_MARKETS|Target markets}."""),
 h("К чему приводят исследования", "What research leads to"),
 fan("research", "Вопрос ведёт к исследованию, а у исследования могут быть разные результаты: статья, прибор, новый проект, курс или новый вопрос", "A question leads to a study, and a study can have different results: a paper, a device, a new project, a course or a new question",
   ("question", ("Вопрос", "что хотим узнать"), ("A question", "what we want to know")), ("flask", ("Исследование", "опыты и данные"), ("A study", "tests and data")),
   ("page", ("Статья или отчёт", "читают и проверяют другие"), ("A paper or report", "others can read and check it")), ("wrench", ("Прибор и заявка", "например, FBHFS"), ("A device and application", "for example, FBHFS")),
   ("chart", ("Новый проект", "например, прогнозы GFS"), ("A new project", "for example, GFS forecasts")), ("cap", ("Курс", "если методу можно научить"), ("A course", "if the method can be taught")), ("bulb", ("Новый вопрос", "если гипотеза не подтвердилась"), ("A new question", "if the hypothesis fails"))),
 p("""У каждого исследования свой путь, и курс — лишь один из возможных результатов.

- **Статья или отчёт.** Опыты с гиперболическим полем на плазме крови, дрожжах и растениях описаны в {https://doi.org/10.66082/asrp-2026-003|общем отчёте}.
- **Прибор и патентная заявка.** Идею устройства {PRODUCT_FBHFS|FBHFS} описали в заявке, само устройство в планах.
- **Новый проект.** Исследования снов легли в основу {PRODUCT_GFS|GFS}: эта система будет сравнивать сны с событиями. Она в разработке.
- **Курс.** Метод осознанных снов из {https://doi.org/10.15761/JBN.1000134|статьи 2023 года} преподают в {SCHOOL|школе}.
- **Новый вопрос.** Если гипотеза не подтвердилась, {RESEARCH_AND_IP#asrp-публикует-и-то-что-не-подтвердилось~asrp-publishes-what-did-not-work|об этом тоже пишут}, и поиск продолжается.""",
   """Every study takes its own road, and a course is only one possible result.

- **A paper or report.** The hyperbolic-field tests on blood plasma, yeast and plants are described in {https://doi.org/10.66082/asrp-2026-003|one joint report}.
- **A device and a patent application.** The idea of the {PRODUCT_FBHFS|FBHFS} device is described in an application; the device itself is planned.
- **A new project.** The dream studies are the basis of {PRODUCT_GFS|GFS}, a system that will compare dreams with events. It is in development.
- **A course.** The {SCHOOL|school} teaches the lucid-dream method from a {https://doi.org/10.15761/JBN.1000134|2023 paper}.
- **A new question.** When a hypothesis fails, {RESEARCH_AND_IP#asrp-публикует-и-то-что-не-подтвердилось~asrp-publishes-what-did-not-work|that is published too}, and the search goes on."""),
 h("Над чем работают сейчас", "What is being studied now"),
 e("fbhfs", "fbhfs", "PRODUCT_FBHFS", "FBHFS, система гиперболических полей", "FBHFS, the hyperbolic field system", "plan", "Может ли устройство с необычной геометрией создать поле, которое влияет на живое? Прошли первые пробы на дрожжах и плазме крови, эффект не установлен. На странице описан опыт, который дал бы ответ.", "Can a device with an unusual geometry create a field that affects living matter? The first pilots used yeast and blood plasma; no effect is established. The page describes the test that would give an answer."),
 e("biophotonic", "biophotonic", "PRODUCT_BIOPHOTONIC", "Биофотонная система", "The biophotonic system", "plan", "Живая ткань едва заметно светится. Есть ли в свете из области глаза след ритмов мозга? Пока это проект из патентной заявки: измерений ещё не было, первый опыт предложен.", "Living tissue glows, very faintly. Does light from the eye carry a trace of brain rhythms? So far this is a design in a patent application: nothing has been measured, and a first experiment is proposed."),
 e("uap", "uap", "PRODUCT_UAP_STUDY", "Открытое исследование UAP", "The open UAP study", "works", "Одиннадцать направлений о неопознанных аномальных явлениях, открытых каждому. Любое утверждение здесь считается гипотезой, происхождение объекта не установлено. Из исследования растёт инженерный курс.", "Eleven tracks on unidentified anomalous phenomena, open to everyone. Every claim here is treated as a hypothesis, and the object's origin is not established. An engineering course is growing out of the study."),
 e("eco", "eco", "PRODUCT_ECOMONITOR", "ASRP EcoMonitor", "ASRP EcoMonitor", "dev", "Дым над лесом, замер прибора, снимок со спутника и сообщение жителя окажутся на одной карте, и у каждой записи будет виден источник. Демоверсия уже открывается в браузере.", "Smoke over a forest, an instrument reading, a satellite image and a resident's report will share one map, each with its source shown. A demo already runs in the browser."),
 h("Где об этом прочитать", "Where to read about it"),
 p("Готовые исследования выходят на сайте журнала. Материалы тех, что ещё идут или готовятся, лежат в открытых репозиториях — папках на GitHub. А Научный хаб собирает всё вместе и показывает связи.", "Finished studies come out on the journal's site. Materials of those under way or in preparation are kept in open repositories, which are folders on GitHub. The Research Hub brings it all together and shows the links."),
 e("science", "science", "PRODUCT_JOURNAL", "ASRP.science: готовые исследования", "ASRP.science: finished studies", "works", "Журнал ASRP. В нём вышли три статьи с DOI, постоянным номером, по которому на статью можно сослаться: {https://doi.org/10.66082/asrp-2026-001|о дыхании}, {https://doi.org/10.66082/asrp-2026-002|о реинкарнации} и {https://doi.org/10.66082/asrp-2026-003|о гиперболическом поле}.", "The journal of ASRP. It has released three papers with a DOI, a permanent number for citing a paper: {https://doi.org/10.66082/asrp-2026-001|on breathing}, {https://doi.org/10.66082/asrp-2026-002|on reincarnation} and {https://doi.org/10.66082/asrp-2026-003|on the hyperbolic field}."),
 e("openrepos", "~shelf", f"{GH}ASRP_Research_Hub/blob/main/docs/studies/README.ru.md~{GH}ASRP_Research_Hub/blob/main/docs/studies/README.md", "Открытые репозитории: как идёт работа", "Open repositories: work in progress", "works", f"Пять исследований открыты: [UAP]({GH}ASRP_UAP_Reverse_Engineering_Study), [плазма крови]({GH}ASRP_Hyperbolic_Field_BloodPlasma_Study), [дрожжи]({GH}ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study), [растения]({GH}ASRP_Hyperbolic_Field_Agricultural_Study) и [датчики времени QTDSA]({GH}ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA). Копии статей с сайта журнала лежат в [отдельном хабе]({GH}ASRP_ASRP.science_Documents).", f"Five studies are open: [UAP]({GH}ASRP_UAP_Reverse_Engineering_Study), [blood plasma]({GH}ASRP_Hyperbolic_Field_BloodPlasma_Study), [yeast]({GH}ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study), [plants]({GH}ASRP_Hyperbolic_Field_Agricultural_Study) and the [QTDSA time sensors]({GH}ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA). Copies of the papers from the journal's site are kept in [a separate hub]({GH}ASRP_ASRP.science_Documents)."),
 e("reshub", "~graph", f"{GH}ASRP_Research_Hub/blob/main/README.ru.md~{GH}ASRP_Research_Hub", "Научный хаб: анализ и взаимосвязи", "Research Hub: analysis and links", "works", "Общий список из 14 исследований. Здесь видно, на какой они стадии, как связаны со статьями и патентными заявками, что говорит за каждое утверждение и что против.", "One list of 14 studies. It shows their stage, how they are linked with papers and patent applications, and what speaks for and against each claim."),
 e("papers", "~page", "^whitepaper/README", "Все научные публикации", "All scientific publications", None, "Статьи ASRP в разных журналах с авторами и аннотациями: сны, прогнозирование, GMS и GFS, дыхание.", "ASRP papers in different journals, with authors and abstracts: dreams, forecasting, GMS and GFS, breathing."),
 h("Что исследования дают другим проектам и что получают", "What research gives other projects and what it takes"),
 links("links-research", "Исследования уже дают статьи журналу, метод школе и темы для ASRP.media; по плану на них строятся GFS, ASRP.drift и приборы. Взамен они должны получить записи EcoMonitor, записи учеников и часть дохода", "Research already gives papers to the journal, a method to the school and topics to ASRP.media; by plan GFS, ASRP.drift and the devices build on it. In return it is meant to receive EcoMonitor records, students' records and part of the income",
   ("flask", ("Исследования",), ("Research",)),
   (("leaf", ("EcoMonitor", "записи о природе"), ("EcoMonitor", "records of nature"), 0), ("cap", ("Ученики школы", "обезличенные записи"), ("School students", "anonymised records"), 0), ("coin", ("Доход проектов", "часть на новый опыт"), ("Project income", "a share for the next study"), 0),),
   (("page", ("ASRP.science", "статьи о пилотах"), ("ASRP.science", "papers on the pilots"), 1), ("cap", ("Школа", "метод стал курсом"), ("The school", "a method became a course"), 1), ("play", ("ASRP.media", "20 материалов о снах"), ("ASRP.media", "20 stories on dreams"), 1), ("wrench", ("Приборы", "образец Inspira-X"), ("Devices", "the Inspira-X sample"), 0), ("chart", ("GFS и ASRP.drift", "строятся на снах"), ("GFS and ASRP.drift", "built on the dream studies"), 0),)),
 p("""**Уже есть**

- **Опыт → курс.** Метод из статьи 2023 года преподают на курсе {SCHOOL|«Осознанные сновидения»}.
- **Опыт → статья.** Пилоты с дыханием и с полем опубликованы в {PRODUCT_JOURNAL|ASRP.science}.
- **Исследование → рассказ.** О снах {PRODUCT_MEDIA|ASRP.media} выпустило 20 материалов.

**Строится или в планах**

- **Сны → прогнозы и команды.** На исследованиях снов строятся {PRODUCT_GFS|GFS} и {PRODUCT_DRIFT|ASRP.drift}.
- **Природа → проверка.** {PRODUCT_ECOMONITOR|EcoMonitor} даст записи для проверки прогнозов и наблюдений UAP.
- **Доход → новые исследования.** {MONEY_WHEEL|Часть дохода} должна финансировать следующие исследования.

{HOW_PROJECTS_CONNECT#исследования~research|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Experiment → course.** The method from the 2023 paper is taught in the course {SCHOOL|Lucid Dreaming}.
- **Experiment → paper.** The breathing and field pilots are published in {PRODUCT_JOURNAL|ASRP.science}.
- **Study → story.** {PRODUCT_MEDIA|ASRP.media} published 20 stories about dreams.

**Being built or planned**

- **Dreams → forecasts and teams.** {PRODUCT_GFS|GFS} and {PRODUCT_DRIFT|ASRP.drift} are built on the dream studies.
- **Nature → checking.** {PRODUCT_ECOMONITOR|EcoMonitor} will give records for checking forecasts and UAP reports.
- **Income → new studies.** {MONEY_WHEEL|Part of the income} is meant to fund the next studies.

{HOW_PROJECTS_CONNECT#исследования~research|All links of this section in a diagram}."""),
 h("Патентные заявки", "Patent applications"),
 p("Исследователи ASRP подали семь заявок в шести семействах: шесть в Казахстане и одну международную, она считается отозванной. Они описывают **GFS**, **ASRP.drift**, **ASRP.art**, **Inspira-X**, **биофотонную систему** и **FBHFS**. Патентов пока нет: заявки проходят экспертизу.", "ASRP researchers have filed seven applications in six families: six in Kazakhstan and one international, which is considered withdrawn. They describe **GFS**, **ASRP.drift**, **ASRP.art**, **Inspira-X**, the **biophotonic system** and **FBHFS**. No patent has been granted yet: the applications are being examined."),
 e("rip", "~seal", "RESEARCH_AND_IP#исследования-и-патентные-заявки~research-and-patent-applications", "Номера и стадии заявок", "Numbers and stages", None, f"Каждая заявка с номером, стадией и датой, авторские права в США и связь заявок с исследованиями и товарами. Отдельный реестр ведёт [Патентный хаб]({GH}ASRP_Patents_Hub).", f"Every application with its number, stage and date, the US copyrights, and how the applications relate to studies and products. The [Patents Hub]({GH}ASRP_Patents_Hub) keeps the registry."),
])

P["school"] = dict(file="SCHOOL", col="#fbbf24", t=("Школа", "School"), head=(('Учим тому, что сами', 'исследуем и строим.'), ('We teach what we', 'study and build.')), sub=('14 курсов и диплом', '14 courses and a diploma'),
 desc=("Слева исследователь показывает запись сна с китом и вопрос к ней. Справа тот же кит стоит на листе с заданием: ученик выполняет его карандашом, а наставник ставит зелёную отметку.", "On the left a researcher shows a record of a whale dream with a question. On the right the same whale is on a task sheet: a student works on it with a pencil, and a mentor gives it a green mark."),
 lead=("Arcanum12th — онлайн-школа ASRP. В продаже 14 курсов: микроэлектроника, робототехника, осознанные сновидения, Таро, дыхание. Сюда приходят из видео, статей и исследований ASRP, когда хочется не только прочитать, но и попробовать самому. Выпускник получает диплом и может участвовать в других проектах ASRP.",
       "Arcanum12th is ASRP's online school. Fourteen courses are on sale: microelectronics, robotics, lucid dreaming, Tarot, breathing. People come here from the videos, articles and studies of ASRP when they want to try things themselves. A graduate gets a diploma and can take part in other ASRP projects."),
 body=[
 h("Как проходит путь ученика", "A student's road"),
 road("school", "Человек приходит из видео, статьи, исследования, дневника снов или бесплатного урока, решает попробовать, выбирает курс, учится, получает диплом и идёт дальше", "A person comes from a video, an article, a study, the dream diary or a free lesson, decides to try, picks a course, studies, gets a diploma and goes on",
   (("play", ("Посмотрел видео", "YouTube, TikTok"), ("Watched a video", "YouTube, TikTok")), ("page", ("Прочитал статью", "в ASRP.media"), ("Read an article", "on ASRP.media")), ("flask", ("Нашёл исследование", "в ASRP.science"), ("Found a study", "on ASRP.science")), ("moon", ("Записал сон", "в боте школы"), ("Wrote down a dream", "in the school's bot")), ("cap", ("Открыл сайт школы", "видео и тексты"), ("Opened the school site", "videos and texts"))),
   ("bulb", ("Хочу", "попробовать"), ("I want", "to try")),
   (("door", ("Выбирает курс", "и поток, то есть группу"), ("Picks a course", "and a group to join")), ("play", ("Смотрит уроки", "в своём темпе"), ("Watches lessons", "at their own pace")), ("pencil", ("Делает задания", "наставник проверяет"), ("Does homework", "a mentor checks it")), ("medal", ("Получает диплом", "и аккредитацию ASRP"), ("Gets a diploma", "and ASRP accreditation")), ("key", ("Идёт дальше", "новый курс или проект"), ("Goes on", "a new course or a project")))),
 p("""**Сначала человеку что-то показалось интересным.** Он увидел {MEDIA_AND_CHANNELS|короткое видео}, прочитал интервью в {PRODUCT_MEDIA|ASRP.media} или нашёл исследование в {PRODUCT_JOURNAL|ASRP.science}. Кто-то сразу открыл сайт школы.

**Потом он пробует бесплатно.** На страницах курсов есть короткие учебные видео, в открытом архиве лежат тексты школы, а в боте можно вести дневник снов. Так видно, твоё это или нет, ещё до оплаты.

**Если понравилось, он выбирает курс.** На странице курса написано, что в программе и сколько он стоит. Человек выбирает поток, то есть группу, с которой начнёт, и оплачивает.

**Учёба идёт в своём темпе.** Это видеоуроки, практика и домашние задания. Наставник проверяет работу и пишет, что исправить, и сдать её можно ещё раз. Заниматься можно и в Telegram.

**В конце ASRP аккредитует ученика и выдаёт диплом.** Это собственный документ ASRP. Дальше можно взять следующий курс или найти себе дело в проектах ASRP.""",
   """**First, something catches a person's interest.** They saw {MEDIA_AND_CHANNELS|a short video}, read an interview on {PRODUCT_MEDIA|ASRP.media} or found a study on {PRODUCT_JOURNAL|ASRP.science}. Some open the school's site straight away.

**Then they try for free.** Course pages carry short teaching videos, the open archive holds the school's texts, and the bot keeps a dream diary. It shows whether this is for you before you pay.

**If they like it, they pick a course.** The course page says what the programme covers and what it costs. The person chooses an intake, the group they will start with, and pays.

**Study goes at their own pace.** There are video lessons, practice and homework. A mentor checks the work and says what to correct, and it can be handed in again. Telegram works for study too.

**At the end ASRP accredits the student and issues a diploma.** It is ASRP's own document. After that one can take the next course or find something to do in ASRP projects."""),
 h("Зачем ASRP школа", "Why ASRP has a school"),
 p("""У школы пять дел сразу:

- **Даёт исследованиям вопросы.** Школа старше опубликованных исследований: первые курсы прошли в 2020 году, первая статья вышла в 2023-м. В её текстах того года уже есть предмет, который должен измеримо действовать на человека, специально выращенный кристалл и каналы с номерами. Школа излагала это как учение. Похожие идеи есть и в поздних исследованиях ASRP. Подтверждения пока нет.
- **Учит методам, которые проходят через исследования.** Курс о снах школа вела уже в 2020 году. В 2023 году метод описали в статье, и сегодняшний курс опирается на неё.
- **Возвращает исследованиям материал.** Ученик ведёт дневник снов и делает практику; по плану с его согласия обезличенные записи пойдут в исследования. Записи учеников в исследования пока не передавали. Опыт с дрожжами 2026 года в {https://doi.org/10.66082/asrp-2026-003|статье} отнесён к школе, но провела его основатель ASRP Валерия Овсянникова.
- **Готовит людей для других проектов.** Экспертов для ASRP.art, операторов для кристалла, инженеров для приборов.
- **Зарабатывает.** С авторского курса 80 % получает автор, 20 % ASRP.""",
   """The school does five jobs at once:

- **It gives research its questions.** The school is older than the published research: its first courses ran in 2020, and the first paper came out in 2023. Its texts of that year already speak of an object meant to act measurably on a person, a specially grown crystal and numbered channels. The school set these out as teaching. Similar ideas also appear in ASRP's later research. There is no confirmation yet.
- **It teaches methods that go through research.** The school already ran a course on dreams in 2020. In 2023 the method was described in a paper, and today's course relies on it.
- **It gives material back to research.** A student keeps a dream diary and practises; by plan, with consent, anonymised records will go into studies. Students' records have not been passed to research yet. The {https://doi.org/10.66082/asrp-2026-003|paper} attributes the 2026 yeast experiment to the school, but it was carried out by ASRP founder Valeria Ovseannicova.
- **It prepares people for the other projects.** Experts for ASRP.art, operators for the crystal, engineers for the devices.
- **It earns.** Of an outside author's course 80% goes to the author and 20% to ASRP."""),
 h("Шесть дорог: куда ведёт курс", "Six roads: where a course leads"),
 p("Курс здесь не конец пути. За каждым стоит дорога из нескольких шагов: что человек читает до курса, что получает после и где на этой дороге появляются деньги. Часть шагов уже работает, часть в планах; стадия каждого шага есть на странице дороги.",
   "A course is not the end of the road here. Behind each one lies a road of several steps: what a person reads before the course, what they get after it and where money appears along the way. Some steps already work and some are planned; the page of each road gives the stage of every step."),
 e("ex-dream", "~moon", "PRODUCT_LINES#осознанные-сновидения-от-статьи-к-курсу-и-прибору~lucid-dreams-from-a-paper-to-a-course-and-a-device", "Сны: от статьи к курсу и прибору", "Dreams: from a paper to a course and a device", "works", "В 2023 году вышла {https://doi.org/10.15761/JBN.1000134|научная статья} о том, как вызывать осознанные сны. ASRP.media выпустило о ней 20 материалов. Они зовут в {https://t.me/Arcanum12th_BOT|бот}, где человек начинает записывать сны, а бот ведёт на курс за 3 740 долларов. Дальше по плану идут дневник «Тридцать утр» и дыхательный тренажёр Inspira-X. Здесь работает больше шагов, чем на других дорогах.", "In 2023 {https://doi.org/10.15761/JBN.1000134|a scientific paper} on inducing lucid dreams came out. ASRP.media published 20 stories about it. They invite readers into the {https://t.me/Arcanum12th_BOT|bot}, where a person starts writing dreams down, and the bot leads to the course at 3,740 dollars. Next in the plan come the diary Thirty Mornings and the Inspira-X breathing trainer. More steps work here than on any other road."),
 e("ex-tarot", "~star", "PRODUCT_LINES#таро-книга-курс-диплом-карты-биржа~tarot-book-course-diploma-cards-exchange", "Таро: книга, курс, карты, рынок", "Tarot: a book, a course, cards, the market", "works", "Дорога началась с книги Дениса Банченко о Таро. С темой можно познакомиться по бесплатному тексту школы, потом пройти курс за 1 480 долларов и получить диплом. Для практики готовятся учебные карты (запуск намечен на июнь 2027 года), за ними собственная колода. В конце расклады станут отдельной категорией будущего рынка.", "The road began with Denis Banchenko's book on Tarot. One can meet the subject through a free text of the school, then take the course at 1,480 dollars and get a diploma. Study cards are being prepared for practice (launch planned for June 2027), then a deck of the school's own. In the end readings are to become a category of the future market."),
 e("ex-operator", "~gem", "PRODUCT_LINES#от-ученика-до-сертифицированного-оператора~from-student-to-certified-operator", "От ученика до оператора кристаллов", "From student to crystal operator", "plan", "Курс «Экстрасенсорика» учит держать внимание, вести дневник и отличать сигнал от шума; его восьмой модуль называется «Высшая школа оператора». По замыслу основателя, выпускник пройдёт отдельную программу, будет проверять кристаллы DAAT перед продажей и получать долю с каждого. Курс уже продаётся, программа проверки и доля ещё не записаны.", "The course Extrasensory Perception teaches holding attention, keeping a diary and telling signal from noise; its eighth module is called The Operator's Higher School. In the founder's design a graduate takes a separate programme, checks DAAT crystals before sale and receives a share of each. The course is already on sale; the checking programme and the share are not yet written down."),
 e("ex-expert", "art", "PRODUCT_LINES#от-ученика-до-эксперта-asrpart~from-student-to-expert-on-asrpart", "От ученика до эксперта ASRP.art", "From student to ASRP.art expert", "built", "Выпускник сможет подать заявку и стать одним из трёх экспертов, которые независимо друг от друга смотрят работу перед продажей. Работа получает сертификат с QR-кодом. Роль на площадке построена, приём заявок в разработке, оплата экспертам в планах.", "A graduate will be able to apply and become one of three experts who look at a work independently before it is sold. The work receives a certificate with a QR code. The role is built on the platform, intake of applications is in development, and payment to experts is planned."),
 e("ex-eng", "~wrench", "PRODUCT_LINES#инженерная-лестница-и-набор-электроники~the-engineering-ladder-and-the-embedded-kit", "Инженерная лестница", "The engineering ladder", "works", "Пять курсов по 3 000 долларов, каждый опирается на предыдущий: микроэлектроника, встроенные системы, операционные системы реального времени, протоколы связи, а в конце робототехника или безопасность. К ним готовится набор электроники (сентябрь 2027 года). По плану выпускники смогут работать над приборами ASRP, а следующей ступенью станет курс по инженерии UAP.", "Five courses at 3,000 dollars each, every one resting on the one before: microelectronics, embedded systems, real-time operating systems, communication protocols and, at the end, robotics or security. An electronics kit is being prepared for them (September 2027). The plan is for graduates to work on ASRP devices, with the UAP engineering course as the next step."),
 e("ex-author", "~pencil", "PRODUCT_LINES#дорога-автора~the-authors-road", "Дорога автора", "The author's road", "built", "Тот, кто сам хочет учить или писать, подаёт одну заявку, и её признают школа, журнал и СМИ. Писать можно в веб-панели или со своим ИИ-ассистентом; публикует всегда человек. С каждой продажи автор получает 80 %.", "Someone who wants to teach or write submits one application, and the school, the journal and the media outlet all accept it. One can write in a web panel or with one's own AI assistant; a person always publishes. The author receives 80% of every sale."),
 p("Вдоль каждой дороги задуманы ссылки на подходящие вещи: курс о снах ведёт к дневнику и кристаллу, курс о дыхании к Inspira-X, курс бодибилдинга к питанию. Все дороги с ценами и недостающими шагами собраны на странице {PRODUCT_LINES|«От курса до товара и роли»}.",
   "Along each road links to fitting objects are planned: the dream course leads to the diary and the crystal, the breathing course to Inspira-X, the bodybuilding course to nutrition. All the roads, with prices and missing steps, are on the page {PRODUCT_LINES|From a course to a product and a role}."),
 h("Что здесь изучают", "What is taught here"),
 p("""- **Инженерия:** микроэлектроника, встроенные системы, протоколы связи, робототехника, безопасность, ИИ-агенты, математика.
- **Сознание и традиции:** осознанные сновидения, Таро, экстрасенсорика, артефакты. Школа преподаёт их как практику и традицию.
- **Тело:** дыхательные практики и бодибилдинг для женщин.""",
   """- **Engineering:** microelectronics, embedded systems, communication protocols, robotics, security, AI agents, mathematics.
- **Mind and traditions:** lucid dreaming, Tarot, extrasensory perception, artefacts. The school teaches them as practice and tradition.
- **Body:** breathing practices, and bodybuilding for women."""),
 e("school", "education", "SCHOOL", "Все курсы и цены", "All courses and prices", "works", f"Курсы стоят от 1 480 до 9 990 долларов. Чему учит каждый курс, рассказывает [открытый каталог]({GH}ASRP_Courses_Catalog), а записаться можно на {{https://arcanum12th.education|сайте школы}}.", f"Courses cost from 1,480 to 9,990 dollars. The [open catalogue]({GH}ASRP_Courses_Catalog) says what each course teaches, and you can enrol on the {{https://arcanum12th.education|school's site}}."),
 h("Кем можно стать", "What you can become"),
 p("""После курса можно остаться и участвовать в проектах ASRP. Что-то открыто уже сегодня, что-то ещё строится. У каждой роли свои правила: одного диплома для неё мало.

**Уже сегодня**

- **Сновидец.** Записывает сны в дневник в боте. Позже, по плану, за сон, который подтвердило событие, появится награда. Так школа связана с {@GMS_AND_GFS|экономикой сознания}.
- **Автор.** Публикует статьи, картины или собственный курс и получает 80 % с каждой продажи. Публикации уже выходят, приём новых авторов в разработке.

**Скоро**

- **Эксперт ASRP.art.** Трое экспертов независимо друг от друга решают, выйдет ли работа на продажу. Роль построена, приём заявок в разработке.

**В планах**

- **Сертифицированный оператор.** Проверяет кристаллы DAAT перед продажей и получает долю от неё.
- **Инженер UAP.** Работает в исследовательских проектах.""",
   """After a course you can stay and take part in ASRP projects. Some doors are open today, others are still being built. Every role has its own rules, and a diploma alone is not enough.

**Today**

- **Dream contributor.** Keeps a dream diary in the bot. Later, as planned, a dream confirmed by an event will earn a reward. This is how the school meets the {@GMS_AND_GFS|consciousness economy}.
- **Author.** Publishes papers, paintings or a course of their own and receives 80% of every sale. Publications already come out; intake of new authors is in development.

**Soon**

- **ASRP.art expert.** Three experts decide independently of one another whether a work goes on sale. The role is built; intake of applications is in development.

**Planned**

- **Certified operator.** Checks DAAT crystals before sale and receives a share of it.
- **UAP engineer.** Works in research projects."""),
 e("roles", "~person", "ROLES", "Найти свою роль", "Find your role", None, "Ученик, автор, преподаватель, покупатель, меценат, партнёр, журналист. Для каждого сказано, что он получает, что даёт взамен и с чего начать.", "Student, author, teacher, buyer, patron, partner, journalist. For each one the page says what they get, what they give and where to start."),
 h("Что школа получает и что отдаёт", "What the school takes and what it gives"),
 links("links-school", "Школа уже получает методы от исследований, читателей от ASRP.media и людей из бота с дневником снов, а компаниям даёт обучение команд. В планах выпускники идут в эксперты ASRP.art, в операторы кристалла и в инженеры приборов, а записи учеников в исследования", "The school already takes methods from research, readers from ASRP.media and people from the dream-diary bot, and gives companies team training. By plan graduates become ASRP.art experts, crystal operators and device engineers, and students' records go to research",
   ("cap", ("Школа",), ("The school",)),
   (("flask", ("Исследования", "методы для курсов"), ("Research", "methods for courses"), 1), ("play", ("ASRP.media", "статьи зовут учиться"), ("ASRP.media", "stories invite to study"), 1), ("moon", ("Бот школы", "дневник снов"), ("The school's bot", "the dream diary"), 1),),
   (("rings", ("Компании", "курс для команды"), ("Companies", "a course for a team"), 1), ("brush", ("ASRP.art", "выпускник-эксперт"), ("ASRP.art", "a graduate as expert"), 0), ("gem", ("Кристалл DAAT", "оператор проверяет"), ("DAAT crystal", "an operator checks it"), 0), ("wrench", ("Приборы", "инженеры для Inspira-X"), ("Devices", "engineers for Inspira-X"), 0), ("flask", ("Исследования", "записи учеников"), ("Research", "students' records"), 0),)),
 p("""**Уже есть**

- **Бот → курс.** Бот ведёт дневник снов, которого просит курс «Осознанные сновидения», и приводит людей в школу.
- **Медиа → школа.** Статьи {PRODUCT_MEDIA|ASRP.media} зовут читателя учиться.
- **Школа → компании.** Курс можно заказать {CONTRACT_ENGINEERING|для команды} от трёх человек.

**Строится или в планах**

- **Ученик → исследование.** Взрослый ученик сможет разрешить использовать свои обезличенные записи в исследованиях и заплатит за курс меньше. Такой тариф в разработке, выбрать его пока нельзя; согласие можно будет отозвать.
- **Выпускник → искусство.** Он сможет готовиться в эксперты {PRODUCT_ART|ASRP.art}.
- **Выпускник → кристалл.** Оператор будет проверять {PRODUCT_DAAT_CRYSTAL|кристаллы DAAT}.
- **Инженер → приборы.** Выпускники инженерных курсов будут работать над {PRODUCT_INSPIRA_X|Inspira-X} и нейроинтерфейсом.

{HOW_PROJECTS_CONNECT#школа~school|Все связи этого раздела на схеме}.""",
   """**Exists today**

- **Bot → course.** The bot keeps the dream diary the course Lucid Dreaming asks for, and brings people to the school.
- **Media → school.** Stories in {PRODUCT_MEDIA|ASRP.media} invite readers to study.
- **School → companies.** A course can be ordered {CONTRACT_ENGINEERING|for a team} of three or more.

**Being built or planned**

- **Student → research.** An adult student will be able to allow anonymised records to be used in studies and pay less for the course. This plan is in development and cannot be chosen yet; consent can be withdrawn.
- **Graduate → art.** They will be able to train as an {PRODUCT_ART|ASRP.art} expert.
- **Graduate → crystal.** An operator will check {PRODUCT_DAAT_CRYSTAL|DAAT crystals}.
- **Engineer → devices.** Graduates of the engineering courses are to work on {PRODUCT_INSPIRA_X|Inspira-X} and the neural interface.

{HOW_PROJECTS_CONNECT#школа~school|All links of this section in a diagram}."""),
 h("Попробовать бесплатно", "Try it for free"),
 p(f"""- **Посмотреть:** учебные видео на страницах [курсов](https://arcanum12th.education/ru/courses).
- **Прочитать:** любой из [68 открытых текстов школы]({GH}ASRP_Arcanum12th_Documents).
- **Записать:** сегодняшний сон в [бот](https://t.me/Arcanum12th_BOT).""",
   f"""- **Watch:** the teaching videos on the [course](https://arcanum12th.education/en/courses) pages.
- **Read:** any of the [68 open texts of the school]({GH}ASRP_Arcanum12th_Documents).
- **Write down:** today's dream in the [bot](https://t.me/Arcanum12th_BOT)."""),
])

P["art"] = dict(file="ART_AND_GOODS", col="#f472b6", t=("Искусство, приборы, вещи", "Art, devices, objects"), head=(('Измерить, сохранить,', 'передать состояние.'), ('Measure, keep and', 'pass on a state.')), sub=('Картина, кристалл, дыхание, танец, одежда', 'Painting, crystal, breath, dance, clothes'),
 desc=("Человек с поясом на груди, на экране волна его дыхания. Та же волна пунктиром повторяется в картине, под которой стоит синий кристалл, и над головой зрителя, рядом с вопросом. Измерить состояние можно пробовать уже сейчас, а сохранит ли его вещь и почувствует ли другой человек, ещё предстоит проверить.", "A person wears a belt on the chest, and a screen shows the wave of their breath. The same wave, now dotted, appears in a painting with a blue crystal below it, and above a viewer's head next to a question mark. Measuring a state can be tried today; whether an object keeps it and another person feels it is still to be tested."),
 lead=("Картина, кристалл, дыхательный прибор, танец и одежда кажутся совсем разными. В ASRP их объединяет один вопрос: можно ли состояние человека измерить, сохранить и передать другому? Каждый проект ищет ответ своим путём. Готового ответа пока нет, и здесь видно, как его ищут.",
       "A painting, a crystal, a breathing device, a dance and clothes seem to have nothing in common. At ASRP one question unites them: can a person's inner state be measured, kept and passed on to someone else? Each project looks for the answer in its own way. There is no ready answer yet, and this page shows how it is being sought."),
 body=[
 h("Один вопрос, пять путей", "One question, five roads"),
 fan("art-ways", "Состояние человека измеряют по сигналам тела, а дальше ответ ищут пятью путями: картина, кристалл, дыхание, движение, одежда", "A person's state is measured by signals of the body, and the answer is sought along five roads: painting, crystal, breath, movement, clothes",
   ("heart", ("Состояние", "покой, восторг, сон"), ("A state", "calm, delight, a dream")), ("wave", ("Измерить", "сигналы тела"), ("Measure", "signals of the body")),
   ("brush", ("Картина", "хранит ли она состояние?"), ("A painting", "does it keep a state?")), ("gem", ("Кристалл", "помнит ли он, как рос?"), ("A crystal", "does it remember how it grew?")),
   ("chart", ("Дыхание", "дышу ли я так, как думаю?"), ("Breath", "do I breathe the way I think?")), ("person", ("Движение", "что делает танец с мозгом?"), ("Movement", "what does dance do to the brain?")), ("star", ("Одежда", "может ли ткань быть живой?"), ("Clothes", "can a fabric be alive?"))),
 h("Картина: хранит ли она состояние художника", "Painting: does it keep the artist's state"),
 p("О картине обычно знают две вещи: кто её написал и сколько она стоит. Основатели ASRP думают о третьей. В {https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md|интервью 2024 года~a 2024 interview} Денис Банченко объяснил её так: картина может хранить состояние, в котором её писали, и передавать его зрителю. Он приводит два примера. Монах годами созерцает мандалу и начинает видеть связанный с ней мысленный образ. Оригинал «Моны Лизы» действует на людей иначе, чем репродукции. Отсюда и мерило: «Вы можете сделать несколько клякс, но при этом сможете запечатлеть в них состояние сознания, а можете нарисовать совершенно симметричную картину фотографического качества, но пустую». Это убеждение авторов, и ASRP.art задуман как способ его проверить.",
   "People usually know two things about a painting: who made it and what it costs. ASRP's founders think of a third. In {https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md|интервью 2024 года~a 2024 interview} Denis Banchenko put it this way: a painting can keep the state in which it was painted and pass it to the viewer. He gives two examples. A monk contemplates a mandala for years and begins to see a mental image connected with it. The original Mona Lisa affects people differently from its reproductions. Hence the measure: \"You can make a few blots and still capture a state of consciousness in them, or you can paint a perfectly symmetrical picture of photographic quality that is empty.\" This is the authors' conviction, and ASRP.art is meant as a way to test it."),
 p("Первой участницей стала Валерия Овсянникова, биомедицинский инженер и художница, которая видит яркие осознанные сны. Она написала три картины по своим снам и к каждой записала не только сюжет, но и состояние: сострадание в «Bearer of Souls», отчуждение в «The Crowd», любопытство исследователя в «The Watcher». Дальше нужны измерения. По плану художнику записывают сон и сигналы мозга за работой, а зрителям сигналы мозга перед готовой картиной. Для первого опыта задуманы 30–50 работ 10–30 художников и 20–50 зрителей. Вопросов три, и они разные. Похожи ли реакции разных зрителей? Похожи ли они на состояние художника? Меняет ли такая запись в паспорте выбор покупателя? Результатов пока нет. Метод называют SPR, платформой записи реакций; на него подана {RESEARCH_AND_IP|патентная заявка}.",
   "The first participant was Valeria Ovseannicova, a biomedical engineer and an artist who has vivid lucid dreams. She painted three pictures from her dreams and for each wrote down not only the plot but the state: compassion in Bearer of Souls, estrangement in The Crowd, a researcher's curiosity in The Watcher. Measurements have to come next. The plan is to record the artist's sleep and brain signals at work, and viewers' brain signals in front of the finished painting. The first test is meant for 30–50 works by 10–30 artists and 20–50 viewers. There are three questions, and they differ. Do different viewers respond alike? Do their responses resemble the artist's state? Does such a record in the passport change a buyer's choice? There are no results yet. The method is called SPR, a platform for recording reactions; a {RESEARCH_AND_IP|patent application} has been filed for it."),
 e("art", "art", "PRODUCT_ART", "ASRP.art", "ASRP.art", "built", "Площадка для работ, в том числе написанных по осознанным снам. Автор рассказывает, как появилась работа, три эксперта независимо проверяют документы. Когда откроются продажи, автор получит 80 % цены.", "A platform for works, including those painted from lucid dreams. The author tells how the work came about, and three experts check the documents independently. When sales open, the author will receive 80% of the price."),
 h("Кристалл: помнит ли вещь, как её вырастили", "Crystal: does a thing remember how it was grown"),
 s("crystal-line", "Путь кристалла: рассказ школы о кристалле и аукционах в 2020 году, статья курса в 2025-м, гипотеза в 2026-м, номерной кристалл DAAT в разработке, исследование в планах", "The crystal's road: the school's account of a crystal and auctions in 2020, a course article in 2025, a hypothesis in 2026, the numbered DAAT crystal in development, a study planned",
   ("gem", ("2020", "рассказ школы"), ("2020", "the school's account"), None), ("page", ("2025", "что знает физика"), ("2025", "what physics knows"), None), ("bulb", ("2026", "гипотеза о форме"), ("2026", "a hypothesis of form"), None), ("seal", ("DAAT", "32 кристалла"), ("DAAT", "32 crystals"), "dev"), ("flask", ("Проверка", "рядом с двойником"), ("A test", "next to a twin"), "plan")),
 p("У кристалла DAAT длинная история, и начинается она с вопроса, а не с товара. В 2020 году Денис Банченко писал ученикам школы о вещах, сделанных с определённой целью. Мысль была такая: особым образом сделанный предмет может действовать на человека, и это действие можно зарегистрировать. Тогда же школа рассказала о выращенном кристалле и о двух аукционах среди учеников и выпускников: «ДААТ, или искусственная Сефира» и «Кристалл ДААТ Ver. 2.0». Название пришло из каббалы: Даат значит «знание». Это {https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/market-of-magical-forms-objects-and-technologies/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/market-of-magical-forms-objects-and-technologies/content.en.md|учение школы~the school's teaching}, а не научный вывод.",
   "The DAAT crystal has a long history, and it begins with a question, not with a product. In 2020 Denis Banchenko wrote to the school's students about things made for a definite purpose. The thought was this: an object made in a special way can act on a person, and that action can be registered. At that time the school also told about a grown crystal and about two auctions among students and graduates: DAAT, or the Artificial Sephira, and DAAT Crystal Ver. 2.0. The name comes from Kabbalah: Daat means knowledge. This is {https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/market-of-magical-forms-objects-and-technologies/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/market-of-magical-forms-objects-and-technologies/content.en.md|учение школы~the school's teaching}, not a scientific finding."),
 p("В 2025 году о кристаллах заговорили языком физики. В 2025 году {https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/content.en.md|статья курса «Артефакты»~an article of the Artefacts course} перечислила то, что о кристаллах знает физика. Некоторые из них под давлением дают электрический заряд; у медного купороса, из которого растят DAAT, такого свойства нет. Кварц держит ритм так точно, что по нему идут часы. Статья назвала четыре пути, которыми кристалл мог бы влиять на тело, и сама отметила: измерения на теле пока не позволяют сделать однозначный вывод. В январе 2026 года вышла гипотеза Овсянниковой и Банченко ({https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p/content.en.md|часть первая~part one} и {https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/content.en.md|часть вторая~part two}). Главное в ней форма, а не вещество. По мысли авторов, кристалл ничего не излучает, но его строгая решётка может «запоминать» определённый порядок и поддерживать его вокруг себя. Вторая мысль: заметит ли это человек, зависит от его подготовки. В планах есть и сертифицированный оператор, обученный человек, который проверит каждый кристалл перед продажей.",
   "In 2025 crystals began to be discussed in the language of physics. In 2025 {https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/content.en.md|статья курса «Артефакты»~an article of the Artefacts course} listed what physics knows about crystals. Some of them give an electric charge under pressure; copper sulphate, from which DAAT is grown, does not have this property. Quartz keeps a rhythm so exactly that clocks run by it. The article named four ways a crystal might affect the body, and noted itself that measurements on the body do not yet allow a clear conclusion. In January 2026 the Ovseannicova–Banchenko hypothesis came out ({https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p/content.en.md|часть первая~part one} and {https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents/blob/main/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/content.en.md|часть вторая~part two}). What matters in it is form, not substance. The authors suggest that a crystal radiates nothing, but that its strict lattice can \"remember\" a certain order and keep it around itself. The second thought: whether a person notices this depends on their training. The plans also include a certified operator, a trained person who will check each crystal before sale."),
 p("Сегодняшний кристалл растят около месяца из медного купороса. Всё это время рядом работает излучатель {PRODUCT_FBHFS|гиперболического поля}; по замыслу основателей, кристалл сохраняет «подпись» этого поля. Чужие опыты учат осторожности. В {https://doi.org/10.1017/S1092852925100515|работе 2025 года} 138 человек две недели носили розовый кварц или его стеклянную копию. Тревога снизилась только у тех, кто верил в силу камней, и одинаково с настоящим камнем и со стеклом. Кварц и медный купорос разные вещества, но урок общий: DAAT нужно проверять рядом с двойником, выращенным при выключенном излучателе, и так, чтобы человек не знал, какой из двух у него в руках. И даже это покажет только, различаются ли ответы людей. Изменилось ли что-то в самом кристалле, придётся измерять отдельно, без человека. Исследование в планах, результатов нет, и о действии кристалла ASRP ничего не обещает.",
   "Today's crystal is grown for about a month from copper sulphate. All that time an emitter of the {PRODUCT_FBHFS|hyperbolic field} works next to it; as the founders intend, the crystal keeps a \"signature\" of that field. Other people's experiments teach caution. In a {https://doi.org/10.1017/S1092852925100515|2025 study} 138 people wore rose quartz or its glass copy for two weeks. Anxiety fell only in those who believed in the power of stones, and equally with the real stone and with glass. Quartz and copper sulphate are different substances, but the lesson is shared: DAAT has to be tested next to a twin grown with the emitter switched off, and in such a way that the person does not know which of the two they hold. And even that will only show whether people respond differently. Whether anything changed in the crystal itself has to be measured separately, without a person. The study is planned, there are no results, and ASRP promises nothing about what the crystal does."),
 e("daat", "daat", "PRODUCT_DAAT_CRYSTAL", "Кристалл DAAT", "DAAT crystal", "dev", "Представлен как номерной предмет искусства: синий диск, всего их 32. Объявленная цена 3 500 долларов, сбор средств на серию намечен на 12 января 2027 года.", "Presented as a numbered object of art: a blue disc, 32 in all. The announced price is 3,500 dollars; fundraising for the series is planned for 12 January 2027."),
 h("Дыхание: дышу ли я так, как думаю", "Breath: do I breathe the way I think I do"),
 p("Нельзя приказать сердцу биться спокойнее, а дыхание замедлить можно. Поэтому оно входит во многие практики. В методе осознанных снов дыхание тоже есть, но там это другая техника. Трудность в другом: человек плохо чувствует собственное дыхание. Ему кажется, что он дышит животом, а на деле работает грудь. Inspira-X показывает это на экране. Один пояс надевают на грудь, второй на живот, и человек видит две линии: как движется грудная клетка и как живот. Ощущение «кажется, получается» заменяет картинка, по которой можно поправить себя сразу.",
   "You cannot order your heart to calm down, but you can slow your breath. That is why it is part of many practices. The lucid-dream method has breathing too, but there it is a different technique. The difficulty lies elsewhere: a person senses their own breathing poorly. They feel they breathe with the belly, while in fact the chest does the work. Inspira-X shows this on a screen. One belt goes on the chest, the other on the belly, and the person sees two lines: how the chest moves and how the belly moves. The feeling of \"I think it is working\" gives way to a picture you can correct yourself by at once."),
 p("Так прошёл пробный опыт с этой системой: 77 человек занимались четыре недели, почти каждый день по 10–20 минут. Режимов было три: дыхание животом с экраном перед глазами, медленное дыхание в заданном темпе и дыхание по счёту: вдох на четыре, задержка, выдох. По {https://doi.org/10.66082/asrp-2026-001|статье}, к концу они дышали реже: в среднем 12,5 вдоха в минуту вместо 16,6. Статья не говорит, какими приборами сняты эти числа, и записей самих поясов не приводит. И группы, которая делала бы те же упражнения без прибора, не было. Поэтому неизвестно, почему изменилась частота дыхания: из-за поясов, самих упражнений или ежедневного внимания к себе. Следующий опыт должен это разделить и показать записи самого прибора.",
   "This is how a pilot trial with this system went: 77 people practised for four weeks, almost every day for 10–20 minutes. There were three modes: breathing with the belly while watching the screen, slow breathing at a set pace and breathing by count: in for four, hold, out. According to the {https://doi.org/10.66082/asrp-2026-001|paper}, by the end they breathed less often: 12.5 breaths a minute on average instead of 16.6. The paper does not say which instruments were used to take these numbers, and it gives no records from the belts themselves. And there was no group doing the same exercises without the device. So it is unknown why the breathing rate changed: because of the belts, the exercises themselves or the daily attention to oneself. The next trial has to separate these and show the device's own records."),
 e("inspira", "inspira", "PRODUCT_INSPIRA_X", "Inspira-X", "Inspira-X", "dev", "Дыхательный тренажёр, не медицинское изделие. Два пояса пишут дыхание груди и живота, датчик следит за сердцем, программа ведёт по 22 методикам (в пробном опыте проверяли три режима). Рабочий образец есть, сбор средств на первую партию намечен на 13 апреля 2027 года.", "A breathing trainer, not a medical device. Two belts record the breathing of the chest and the belly, a sensor follows the heart, and a program guides you through 22 methods (the pilot tested three modes). A working sample exists; fundraising for the first batch is planned for 13 April 2027."),
 h("Движение: что делает танец с мозгом", "Movement: what dance does to the brain"),
 p("За каждую часть тела отвечает свой участок мозга. Когда мы идём или печатаем, работают привычные. А если движение сложное и незнакомое? ASRP.dance хочет записать сигналы мозга и мышц во время таких движений. Начать задумано с готовых традиций: танцев дервишей, движений Гурджиева, пасов толтеков.",
   "Each part of the body has its own area in the brain. When we walk or type, the familiar ones work. What if the movement is complex and new? ASRP.dance wants to record signals of the brain and muscles during such movements. The plan is to begin with ready-made traditions: dervish dances, Gurdjieff's movements, Toltec passes."),
 e("move", "dance", "PRODUCT_DANCE", "ASRP.dance", "ASRP.dance", "plan", "Движение запишут, проверят датчиками и будут преподавать в школе под именем того, кто его придумал.", "A movement will be recorded, checked with sensors and taught at the school under the name of the person who invented it."),
 h("Одежда: может ли ткань быть живой", "Clothes: can a fabric be alive"),
 p("Мы носим ткань, которая уже не живёт. ASRP.fashion хочет вырастить такую, которая живёт и после того, как из неё сшили вещь: из растений, бактерий и грибницы. Дальше начинаются вопросы: как за ней ухаживать, как она ведёт себя на теле и меняет ли её рост гиперболическое поле.",
   "The fabric we wear is no longer alive. ASRP.fashion wants to grow one that lives on after it is made into clothes: from plants, bacteria and fungal threads. Then the questions begin: how to care for it, how it behaves on the body and whether the hyperbolic field changes its growth."),
 e("fashion", "fashion", "PRODUCT_FASHION", "ASRP.fashion", "ASRP.fashion", "plan", "Задуманы три линии: для танца, для сна и на каждый день. Первого образца ткани ещё нет.", "Three lines are planned: for dance, for sleep and for every day. There is no first sample of the fabric yet."),
 h("Приборы, которые нужны на всех путях", "Devices every road needs"),
 e("neuro", "~wave", "HOW_PROJECTS_CONNECT#приборы-команды-и-природа~devices-teams-and-nature", "Нейроинтерфейс", "Neurointerface", "plan", "Обычно так называют прибор, который связывает мозг с компьютером. Авторы ASRP в {https://doi.org/10.33140/JIBF.03.01.03|статье 2025 года} ставят другую цель: передать состояние от человека к человеку. Первый шаг проще: надёжно записать сигналы мозга.", "The word usually means a device that links a brain with a computer. In a {https://doi.org/10.33140/JIBF.03.01.03|2025 paper} ASRP's authors set another aim: to pass a state from person to person. The first step is simpler: to record brain signals reliably."),
 e("bio", "biophotonic", "PRODUCT_BIOPHOTONIC", "Биофотонная система", "Biophotonic system", "plan", "Живая ткань очень слабо светится. Прибор должен проверить, есть ли в свете из области глаза след ритмов мозга.", "Living tissue glows very faintly. The device is meant to test whether light from the eye carries a trace of brain rhythms."),
 h("Один опыт, где сходятся кристалл, дыхание и мозг", "One experiment where crystal, breath and brain meet"),
 road("one-test", "План опыта: будут ли различаться результаты задания с двумя похожими кристаллами, выращенными в разных условиях. Участник не знает, какой получил. Результаты хотят сопоставить с записями дыхания, сердца, мозга и кожи. Общей установки пока нет", "Plan of the experiment: will task results differ with two similar crystals grown in different conditions. The participant does not know which one they got. The results are to be compared with records of breath, heart, brain and skin. There is no joint set-up yet",
   (("gem", ("Кристалл DAAT", "или его двойник"), ("DAAT crystal", "or its twin")), ("chart", ("Inspira-X", "дыхание и сердце"), ("Inspira-X", "breath and heart")), ("wave", ("Нейроинтерфейс", "сигналы мозга"), ("Neurointerface", "brain signals")), ("drop", ("Датчик кожи", "электрическая реакция"), ("Skin sensor", "electrical response"))),
   ("flask", ("Один", "опыт"), ("One", "experiment")),
   (("pencil", ("Задание на память", "с каждым из двух"), ("A memory task", "with each of the two")), ("graph", ("ASRP.drift", "сводит записи вместе"), ("ASRP.drift", "puts the records together")), ("doc2", ("Отчёт с данными", "даже если эффекта нет"), ("A report with data", "even if there is no effect")))),
 p("Весной 2026 года основатели описали кристалл не как украшение, а как часть связки приборов: «кристалл + нейродыхание Inspira-X + нейроинтерфейс + AI ASRP.drift». За этой строкой стоит план одного опыта. В апреле он выглядел просто: тесты на память и внимание до и после. Сегодня понятно, что этого мало: во второй раз человек справится лучше уже потому, что знает задание. Поэтому сравнивать нужно кристалл DAAT и его двойник, и человек не должен знать, какой из двух перед ним. {PRODUCT_INSPIRA_X|Inspira-X} пишет дыхание и сердце, нейроинтерфейс сигналы мозга, датчик электрическую реакцию кожи. Программа {PRODUCT_DRIFT|ASRP.drift} должна свести записи вместе. Все записи нужны сразу, иначе не понять, что произошло. Человек мог справиться лучше просто потому, что успокоил дыхание, а кристалл тут ни при чём. Такой совместной установки пока нет: есть образец Inspira-X, остальное в планах.",
   "In spring 2026 the founders described the crystal not as an ornament but as part of a set of devices: \"crystal + Inspira-X neurobreath + neurointerface + ASRP.drift AI\". Behind that line is a plan for one experiment. In April it looked simple: tests of memory and attention before and after. Today it is clear that this is not enough: the second time a person does better just because they know the task. So the comparison has to be between a DAAT crystal and its twin, and the person must not know which of the two is in front of them. {PRODUCT_INSPIRA_X|Inspira-X} records breath and heart, a neurointerface records brain signals, a sensor records the skin's electrical response. The {PRODUCT_DRIFT|ASRP.drift} program is meant to put the records together. All the records are needed at once, otherwise there is no telling what happened. A person may have done better simply because they calmed their breathing, and the crystal had nothing to do with it. No such joint set-up exists yet: there is a sample of Inspira-X, the rest is planned."),
 h("Вещи, чтобы попробовать самому", "Objects for trying it yourself"),
 e("goods", "~box", "GOODS_AND_CROWDFUNDING", "Карты, дневник, набор электроники", "Cards, a diary, an electronics kit", "dev", "Они продолжают курсы школы: учебные карты к курсу Таро, дневник «Тридцать утр» к осознанным снам, набор к встроенным системам. На той же странице шоколад «Канал 19», книги и даты запусков.", "They continue the school's courses: study cards for the Tarot course, the diary Thirty Mornings for lucid dreaming, a kit for embedded systems. The same page has Channel 19 chocolate, books and launch dates."),
 h("Пример: от исследования до прибора", "An example: from a study to a device"),
 s("art", "Inspira-X: исследование, образец, краудфандинг, магазин", "Inspira-X: a study, a sample, crowdfunding, a shop",
   ("flask", ("Исследование", "77 человек"), ("A study", "77 people"), None), ("wrench", ("Образец", "уже собран"), ("A sample", "already built"), "dev"), ("rocket", ("Сбор средств", "апрель 2027"), ("Fundraising", "April 2027"), "plan"), ("cart", ("Магазин", "вход по ASRP ID"), ("The shop", "with an ASRP ID"), "dev")),
 p("Посмотрите на **{PRODUCT_INSPIRA_X|Inspira-X}**. ASRP изучала дыхание: 77 человек занимались четыре недели, о работе вышла {https://doi.org/10.66082/asrp-2026-001|статья}. Сегодня у команды есть рабочий образец тренажёра. Сбор средств намечен на 13 апреля 2027 года и должен оплатить первую партию; когда начнутся поставки, ещё не объявлено. Курс «Дыхательные практики» идёт рядом: по плану Inspira-X станет его прибором.",
   "Look at **{PRODUCT_INSPIRA_X|Inspira-X}**. ASRP studied breathing: 77 people practised for four weeks, and {https://doi.org/10.66082/asrp-2026-001|a paper} came out. Today the team has a working sample of the trainer. Fundraising is planned for 13 April 2027 and should pay for the first batch; when deliveries start has not been announced. The course Breathing Practices runs alongside: the plan is for Inspira-X to become its device."),
 h("Что эти проекты берут у других и что дают", "What these projects take from others and what they give"),
 links("links-art", "Из исследований уже вырос образец Inspira-X. В планах: сны становятся картинами, школа готовит оператора кристалла и получает прибор для курса дыхания, проверенные работы идут на биржу, а записи приборов возвращаются в исследования", "The Inspira-X sample has already grown out of research. Planned: dreams become paintings, the school trains a crystal operator and gets a device for the breathing course, checked works go to the exchange, and device records return to research",
   ("gem", ("Искусство,", "приборы, вещи"), ("Art, devices,", "objects")),
   (("flask", ("Исследования", "пилот дыхания"), ("Research", "the breathing pilot"), 1), ("moon", ("Дневник снов", "сон для картины"), ("Dream diary", "a dream for a painting"), 0), ("cap", ("Школа", "оператор кристалла"), ("The school", "a crystal operator"), 0),),
   (("cap", ("Курсы школы", "прибор, карты, набор"), ("School courses", "a device, cards, a kit"), 0), ("cart", ("ASRP.exchange", "проверенные работы"), ("ASRP.exchange", "checked works"), 0), ("flask", ("Исследования", "записи приборов"), ("Research", "device records"), 0),)),
 p("""**Уже есть**

- **Исследование → прибор.** Пилот {PRODUCT_INSPIRA_X|Inspira-X} опубликован в {PRODUCT_JOURNAL|журнале ASRP.science}.

**Строится или в планах**

- **Прибор → искусство.** Нейроинтерфейс нужен, чтобы записать реакцию художника и зрителя для {PRODUCT_ART|ASRP.art}.
- **Сон → картина.** Художник записывает сон, и с этой записи начинается работа для {PRODUCT_ART|ASRP.art}.
- **Картина → биржа.** Проверенную работу покажут на {PRODUCT_EXCHANGE|ASRP.exchange}. Автор сам решит, оставить права, продать их или дать лицензию.
- **Курс → прибор.** Inspira-X станет прибором курса {SCHOOL|«Дыхательные практики»}.
- **Школа → кристалл.** Выпускник-оператор проверит {PRODUCT_DAAT_CRYSTAL|кристалл DAAT} перед продажей.
- **Курс Таро → карты.** Учебная колода намечена на июнь 2027 года.

{HOW_PROJECTS_CONNECT#искусство-и-движение~art-and-movement|Все связи искусства}, {HOW_PROJECTS_CONNECT#товары-и-питание~goods-and-nutrition|товаров} и {HOW_PROJECTS_CONNECT#приборы-команды-и-природа~devices-teams-and-nature|приборов} со схемами.""",
   """**Exists today**

- **Study → device.** The {PRODUCT_INSPIRA_X|Inspira-X} pilot is published in the {PRODUCT_JOURNAL|ASRP.science journal}.

**Being built or planned**

- **Device → art.** The neurointerface is needed to record how the artist and the viewer respond, for {PRODUCT_ART|ASRP.art}.
- **Dream → painting.** An artist records a dream, and a work for {PRODUCT_ART|ASRP.art} begins with that record.
- **Painting → exchange.** A reviewed work will be shown on {PRODUCT_EXCHANGE|ASRP.exchange}. The author decides whether to keep the rights, sell them or give a licence.
- **Course → device.** Inspira-X will be the device of the {SCHOOL|breathing course}.
- **School → crystal.** A graduate operator will check the {PRODUCT_DAAT_CRYSTAL|DAAT crystal} before sale.
- **Tarot course → cards.** The study deck is planned for June 2027.

{HOW_PROJECTS_CONNECT#искусство-и-движение~art-and-movement|All links of art}, {HOW_PROJECTS_CONNECT#товары-и-питание~goods-and-nutrition|goods} and {HOW_PROJECTS_CONNECT#приборы-команды-и-природа~devices-teams-and-nature|devices}, with diagrams."""),
 h("Что уже продаётся", "What is on sale now"),
 e("sells", "~cart", "WHAT_ASRP_SELLS", "Всё, что продаёт ASRP", "Everything ASRP sells", None, "Сегодня продаются курсы школы, а обучение команды и разработку делают по заявке. Магазин приборов и вещей ещё строится. Остальное стоит в том же списке со стадией и планом.", "The school's courses are on sale today; team training and software are done on request. The shop for devices and objects is still being built. Everything else is in the same list with its stage and plan."),
])

P["media"] = dict(file="MEDIA_AND_JOURNAL", col="#38bdf8", t=("Медиа", "Media"), head=(('Одно исследование,', 'пять форм.'), ('One study,', 'five forms.')), sub=('Статья, рассказ, видео, пост, занятие', 'A paper, a story, a video, a post, a practice'),
 desc=("Две линии дыхания повторяются пять раз: в статье с таблицей, в интервью, на экране с видео, в коротком посте и в задании ученика. Исследование одно, а рассказать о нём можно по-разному. Рисунок показывает сам приём, а не пять готовых материалов об одном опыте.", "The same two breathing lines appear five times: in a paper with a table, in an interview, on a video screen, in a short post and in a student's task. The study is one, and it can be told in different ways. The picture shows the approach, not five finished pieces about one experiment."),
 lead=("Исследование мало провести, о нём нужно рассказать, и каждому на его языке. Журнал говорит со специалистом, ASRP.media с широким читателем, а видео и посты с тем, у кого есть одна минута.",
       "Doing the research is not enough; it has to be told, to each reader in their own language. The journal speaks to specialists, ASRP.media to the general reader, videos and posts to someone with a minute to spare."),
 body=[
 h("Как одна тема находит читателя", "How one topic finds its reader"),
 s("media", "Научная статья, материалы СМИ, бот школы, курс", "A scientific paper, media stories, the school's bot, a course",
   ("page", ("Статья", "для специалистов"), ("A paper", "for specialists"), None), ("doc2", ("20 материалов", "для всех"), ("20 stories", "for everyone"), None), ("chat", ("Бот", "с дневником снов"), ("The bot", "with a dream diary"), "works"), ("cap", ("Курс", "для тех, кто хочет сам"), ("A course", "to try it yourself"), "works")),
 p("Так было с осознанными снами. В 2023 году {https://doi.org/10.15761/JBN.1000134|научная статья} описала метод, и в том же году ASRP.media выпустило 20 материалов, в основном о сне и сновидениях. Часть из них зовёт читателя в бот школы, а оттуда путь ведёт к курсу. Сколько человек прошло его целиком, пока не записано; сами шаги разобраны на странице {CHAINS|«Что уже работает вместе»}. Не каждая тема ведёт к курсу. Данные опыта с плазмой крови ASRP выложила в открытый репозиторий, и рассказ о них в LinkedIn весной 2026 года привёл к разговорам с лабораториями. {https://doi.org/10.66082/asrp-2026-003|Сводная статья о гиперболическом поле} вышла в журнале позже, в июле.",
   "This is what happened with lucid dreams. In 2023 {https://doi.org/10.15761/JBN.1000134|a scientific paper} described the method, and the same year ASRP.media published 20 stories, mostly about sleep and dreams. Some of them invite the reader into the school's bot, and from there the road leads to the course. How many people went all the way is not recorded yet; the steps are set out on the page {CHAINS|What already works together}. Not every topic leads to a course. ASRP placed the data of the blood-plasma experiment in an open repository, and telling about it on LinkedIn in spring 2026 led to conversations with laboratories. The {https://doi.org/10.66082/asrp-2026-003|combined paper on the hyperbolic field} came out in the journal later, in July."),
 h("С чего началось ASRP.media", "How ASRP.media began"),
 p("ASRP.media началось в марте 2023 года с вопросов к учёным: первые материалы — интервью с исследователями сна и сновидений. Эти разговоры стали для ASRP источником. {https://doi.org/10.55186/2413046X_2023_8_8_414|Статья 2023 года} ссылается на пять таких интервью, а {https://doi.org/10.33425/2690-8077.1119|статья о прогнозах 2024 года} на десять материалов ASRP.media. Медиа не только рассказывает об исследованиях, но и собирает для них знание.",
   "ASRP.media began in March 2023 with questions to scientists: its first pieces were interviews with researchers of sleep and dreams. Those conversations became a source for ASRP. A {https://doi.org/10.55186/2413046X_2023_8_8_414|2023 paper} cites five of these interviews, and the {https://doi.org/10.33425/2690-8077.1119|2024 forecasting paper} cites ten ASRP.media pieces. The media does more than tell about research: it gathers knowledge for it."),
 p("Собеседников спрашивают и о гипотезах самой ASRP, а ответ печатают как есть. В {https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/hyperbolic-fields-and-pyramids-of-giza-how-ancient-civilizations-influenced-time-and-space/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/hyperbolic-fields-and-pyramids-of-giza-how-ancient-civilizations-influenced-time-and-space/content.en.md|интервью 2025 года о гиперболических полях~2025 interview on hyperbolic fields} гостя, исследователя гиперболических полей, спросили, можно ли увидеть во сне будущее. Он ответил: «Затрудняюсь ответить. По уравнениям — можно, но как по факту — надо проводить эксперименты». Сегодня на сайте 31 материал, последний вышел в декабре 2025 года.",
   "Guests are also asked about ASRP's own hypotheses, and the answer is printed as given. In a {https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/hyperbolic-fields-and-pyramids-of-giza-how-ancient-civilizations-influenced-time-and-space/content.ru.md~https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents/blob/main/documents/hyperbolic-fields-and-pyramids-of-giza-how-ancient-civilizations-influenced-time-and-space/content.en.md|интервью 2025 года о гиперболических полях~2025 interview on hyperbolic fields} the guest, a researcher of hyperbolic fields, was asked whether the future can be seen in a dream. He answered: \"I find it difficult to answer. According to the equations it is possible, but as a fact, experiments need to be conducted.\" The site holds 31 pieces today; the latest came out in December 2025."),
 h("Зачем одному исследованию пять форм", "Why one study takes five forms"),
 p("""У каждой формы своя работа:

- **Статья в журнале** даёт доверие: у неё есть DOI, на неё можно сослаться.
- **Материал ASRP.media** переводит её на обычный язык.
- **Длинное видео** даёт глубину: лекция, интервью с автором.
- **Короткое видео и пост** дают охват: их увидит тот, кто о теме не слышал.
- **Бот и школа** превращают интерес в занятие: человек начинает вести дневник снов или идёт на курс.""",
   """Each form has its own job:

- **A journal paper** gives trust: it has a DOI and can be cited.
- **An ASRP.media story** puts it into everyday language.
- **A long video** gives depth: a lecture, an interview with the author.
- **A short video and a post** give reach: people who never heard of the topic will see them.
- **The bot and the school** turn interest into practice: a person starts a dream diary or takes a course."""),
 h("Где читать и смотреть", "Where to read and watch"),
 e("media", "media", "PRODUCT_MEDIA", "ASRP.media", "ASRP.media", "works", "Собственное СМИ ASRP с казахстанской лицензией: интервью и статьи о снах, технологиях, здоровье и науке. Черновики помогают готовить ИИ-агенты, публикуют люди. Читать можно на {https://asrp.media|asrp.media}.", "ASRP's own media outlet, licensed in Kazakhstan: interviews and stories on dreams, technology, health and science. AI agents help with drafts, people publish. Read it at {https://asrp.media|asrp.media}."),
 e("journal", "science", "PRODUCT_JOURNAL", "Журнал ASRP.science", "The ASRP.science journal", "works", "Журнал, который ASRP издаёт сама. Вышли три статьи с DOI: о {https://doi.org/10.66082/asrp-2026-001|дыхательной системе Inspira-X}, о {https://doi.org/10.66082/asrp-2026-002|реинкарнации как предмете изучения} и о {https://doi.org/10.66082/asrp-2026-003|гиперболическом поле}. Интерфейс {https://asrp.science|сайта~the site} есть на 15 языках.", "A journal ASRP publishes itself. Three papers with a DOI are out: on the {https://doi.org/10.66082/asrp-2026-001|Inspira-X breathing system}, on {https://doi.org/10.66082/asrp-2026-002|reincarnation as a subject of study} and on the {https://doi.org/10.66082/asrp-2026-003|hyperbolic field}. {https://asrp.science|сайта~The site} has an interface in 15 languages."),
 e("channels", "~play", "MEDIA_AND_CHANNELS", "Каналы и темы", "Channels and topics", None, "Все каналы с адресами: YouTube, Telegram, TikTok, LinkedIn и другие. Там же схема производства материалов и темы, о которых уже писала пресса.", "Every channel with its address: YouTube, Telegram, TikTok, LinkedIn and others. Also the production scheme and the topics the press has already covered."),
 h("У каждого проекта свой голос", "Each project has its own voice"),
 p("Каналы ASRP задуманы как одна система. У школы, журнала, СМИ, искусства и моды свои страницы на разных площадках. Один исходный материал, например запись опыта или съёмка, должен превращаться примерно в 11 публикаций на 10 площадках: семь видео и четыре текста. Собирать их должны программы, а длинные видео и посты для LinkedIn люди готовят сами. Это целевая схема; охват пока не измерен.",
   "ASRP's channels are designed as one system. The school, the journal, the media outlet, art and fashion have pages of their own on different platforms. One source item, say a recording of an experiment or a shoot, is meant to become about 11 publications on 10 platforms: seven videos and four texts. Programs are to assemble them, while long videos and LinkedIn posts are prepared by people. This is the target design; reach has not been measured yet."),
 p("LinkedIn стоит отдельно: там читают специалисты, и оттуда пришли первые {@PARTNERS_AND_PATRONS|разговоры с лабораториями и компаниями~conversations with laboratories and companies}.",
   "LinkedIn stands apart: specialists read it, and the first {@PARTNERS_AND_PATRONS|разговоры с лабораториями и компаниями~conversations with laboratories and companies} came from there."),
 h("Статья ведёт дальше", "A story leads further"),
 p("В каждой статье, видео и курсе задумано место для ссылки на свой продукт или на товар партнёра. Статья о дыхании ведёт к Inspira-X, курс о снах к кристаллу. Один такой случай уже был: читатель перешёл по баннеру и купил нейроинтерфейс у другого продавца, а ASRP получила комиссию (со слов владельца, не проверено).",
   "Every story, video and course is meant to have a place for a link to ASRP's own product or a partner's. A story on breathing leads to Inspira-X, a course on dreams to the crystal. One such case has happened: a reader followed a banner and bought a neurointerface from another seller, and ASRP received a commission (the owner's account, not verified)."),
 h("Новый читатель: ИИ-ассистент", "A new reader: the AI assistant"),
 p("О компании всё чаще спрашивают не поисковик, а ИИ-ассистента. Он отвечает по тому, что нашёл в открытых источниках. Поэтому ASRP держит открытую память с фактами и источниками: {@REPOSITORIES|«Память и хабы»~Memory and hubs}.",
   "More and more often people ask about a company not in a search engine but from an AI assistant. It answers from what it finds in open sources. So ASRP keeps an open memory of facts with sources: {@REPOSITORIES|«Память и хабы»~Memory and hubs}."),
 p("О том, как всё это связано и как зарабатывает ASRP, готовится {VIDEO|новый фильм}.", "A {VIDEO|new film} on how it all fits together and how ASRP earns is being made."),
 h("Что пишут другие", "What others write"),
 p(f"[Архив прессы]({GH}ASRP_ASRP.press_Documents) хранит 61 публикацию с 29 сайтов за 2021–2026 годы. Больше половины, 36, написали другие издания.",
   f"The [press archive]({GH}ASRP_ASRP.press_Documents) keeps 61 publications from 29 sites, 2021–2026. More than half of them, 36, come from other outlets."),
 h("Что медиа получает и что отдаёт", "What the media takes and what it gives"),
 links("links-media", "Журнал уже получает статьи от исследований, редакция получает черновики от ИИ-агентов, а читатели приходят в школу и в бот с дневником снов. В планах баннеры ведут к товарам, а ASRP.media пересказывает статьи журнала", "The journal already takes papers from research, the newsroom takes drafts from AI agents, and readers come to the school and to the dream-diary bot. Planned: banners lead to the goods, and ASRP.media retells the journal's papers",
   ("play", ("Журнал", "и СМИ"), ("Journal", "and media")),
   (("flask", ("Исследования", "статьи для журнала"), ("Research", "papers for the journal"), 1), ("gear", ("ИИ-агенты", "черновики, решают люди"), ("AI agents", "drafts, people decide"), 1),),
   (("cap", ("Школа", "читатели идут учиться"), ("The school", "readers come to study"), 1), ("moon", ("Бот школы", "дневник снов"), ("The school's bot", "the dream diary"), 1), ("cart", ("Магазин", "баннеры к товарам"), ("The shop", "banners to the goods"), 0), ("page", ("ASRP.media", "пересказ статей журнала"), ("ASRP.media", "retelling the journal"), 0),)),
 p("""**Уже есть**

- **Статья → школа.** Материалы ASRP.media приводят читателей в {SCHOOL|школу} и в бот с дневником снов.
- **Агенты → редакция.** {AION_AND_AGENTS|ИИ-агенты} готовят черновики, публикуют люди.
- **Исследования → журнал.** ASRP публикует свои {RESEARCH_AND_IP|исследования} в ASRP.science.
- **Интервью → статьи.** Научные статьи ASRP ссылаются на интервью ASRP.media с учёными.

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

P["tech"] = dict(file="TECHNOLOGY_AND_AI", col="#22d3ee", t=("Технологии и ИИ", "Technology and AI"), head=(("Три человека", "и 915 ИИ-агентов."), ("Three people", "and 915 AI agents.")), sub=("Как это устроено?", "How does it work?"),
 desc=("Слева облако из десятков связанных точек, это ИИ-агенты. От них к человеку идёт готовый черновик, и человек ставит на нём зелёную отметку.", "On the left a cloud of dozens of linked dots, the AI agents. A finished draft goes from them to a person, who puts a green mark on it."),
 lead=("ASRP строит работу вокруг искусственного интеллекта. У неё свои ИИ-агенты: 915 ролей, от нейронауки до журналистики. Своя программа для работы с ними, AION. Своя общая память, из которой агенты берут факты. Людей в команде трое, и последнее слово всегда за ними.",
       "ASRP builds its work around artificial intelligence. It has its own AI agents: 915 roles, from neuroscience to journalism. Its own program for working with them, AION. Its own shared memory, from which the agents take facts. The team is three people, and they always have the last word."),
 body=[
 h("Как идёт работа", "How the work goes"),
 s("tech-work", "Задача, агент-специалист, агент-проверяющий, решение человека", "A task, a specialist agent, a reviewing agent, a person's decision",
   ("flag", ("Задача", "ставит человек"), ("A task", "set by a person"), None), ("gear", ("Специалист", "агент делает черновик"), ("Specialist", "an agent drafts"), None), ("eye", ("Проверка", "другой агент ищет ошибки"), ("Review", "another agent looks for errors"), None), ("check", ("Решение", "принимает человек"), ("Decision", "made by a person"), None)),
 p("ИИ-агент — это программа на основе языковой модели, которой дали одну профессию: статистик, редактор, инженер по датчикам. Человек ставит задачу, система находит агента с нужной профессией, тот готовит черновик. Потом работу смотрит другой агент, задача которого найти ошибки. Решение принимает человек. Каждый запуск оставляет запись: кто делал, кто проверял и что получилось.",
   "An AI agent is a program built on a language model and given one profession: a statistician, an editor, a sensor engineer. A person sets a task, the system finds the agent with the right profession, and that agent prepares a draft. Then another agent, whose job is to find errors, looks at the work. A person decides. Every run leaves a record: who did it, who checked it and what came out."),
 p("Пример: в редакции {PRODUCT_MEDIA|ASRP.media} 30 агентов готовят черновики статей, а каждая публикация проходит через двух разных людей. Опубликовать что-нибудь сам агент не может.",
   "An example: in the {PRODUCT_MEDIA|ASRP.media} newsroom 30 agents prepare drafts of articles, and every publication passes through two different people. No agent can publish anything on its own."),
 p("Ещё пример, из лаборатории. Программу, в которой разные модели ИИ вслепую оценивали снимки плазмы крови, сделали из части приложения журнала, а код для опыта с дрожжами построили по её образцу. В тесте с фотографиями растений кадры показывают ещё и зеркально: так видно, выбирает модель растение или просто сторону снимка.",
   "Another example, from the laboratory. The program in which several AI models scored images of blood plasma blind was made from part of the journal's application, and the code for the yeast experiment was modelled on it. In the test with plant photographs the frames are also shown mirrored: this shows whether a model picks the plant or just a side of the picture."),
 h("Свои агенты: 915 ролей", "Our own agents: 915 roles"),
 p("Роли собраны в иерархию, как отделы в институте: медицина, нейронаука, физика, электроника, биология, статистика, право, дизайн, журналистика. У каждой роли есть письменное описание: что агент умеет, какими инструментами пользуется и кому передаёт работу. Если нужного специалиста нет, система так и отвечает, и тогда описывают новую роль. Самопроверку прошли 866 ролей из 915.",
   "The roles form a hierarchy, like departments in an institute: medicine, neuroscience, physics, electronics, biology, statistics, law, design, journalism. Each role has a written description: what the agent can do, which tools it uses and to whom it hands the work. If the right specialist is missing, the system says so, and a new role is described. 866 of the 915 roles have passed self-checking."),
 h("Своя инженерная среда: AION", "Our own engineering environment: AION"),
 p("""Команде нужна сильная помощь ИИ. Но она не хочет отдавать свои разработки чужому сервису без защиты и не хочет верить модели на слово. Поэтому ASRP пишет собственную программу, AION. В ней одно окно для разных моделей и для всех агентов, и несколько правил:

- **Сначала свой компьютер.** Часть моделей работает прямо на нём, без интернета.
- **В облако только через фильтр.** Перед отправкой имена, почта и номера заменяются условными словами, а в ответе возвращаются обратно.
- **Действие подтверждает человек.** Записать файл или выполнить команду агент может только после согласия.
- **Проверяет не тот, кто делал.** Работа считается незаконченной, пока её не принял другой.""",
   """The team needs strong help from AI. But it does not want to hand its work to someone else's service unprotected, and it does not want to take a model at its word. So ASRP writes its own program, AION. It gives one window for different models and for all the agents, and a few rules:

- **Your own computer first.** Some models run right on it, with no internet.
- **To the cloud only through a filter.** Before sending, names, e-mail addresses and numbers are replaced with stand-in words and put back in the answer.
- **A person confirms an action.** An agent may write a file or run a command only after consent.
- **The checker is not the maker.** Work counts as unfinished until someone else accepts it."""),
 e("aion", "~gear", "AION_AND_AGENTS", "AION и иерархия агентов", "AION and the agents hierarchy", "dev", "Сегодня AION — внутренний прототип. Цель больше: вести проекты особенно сложной техники от сбора документов до расчёта и проверки. Там же цифры иерархии и то, что ещё не сделано.", "Today AION is an internal prototype. The aim is larger: to carry projects of especially complex technology from gathering documents to calculation and review. The same page has the hierarchy's figures and what is still to be done."),
 p("AION настраивают под вид работы пакетами. Готовы два: «ИТ» для репозиториев и планов и «Курс», который сверяет курс с его версией на сайте школы. Так же задуманы пакеты для редакции и для авторов курсов.",
   "AION is fitted to a kind of work with packages. Two are ready: IT, for repositories and plans, and Course, which compares a course with its version on the school's site. Packages for the newsroom and for course authors are planned in the same way."),
 h("Люди учатся работать с ИИ", "People learn to work with AI"),
 p("В ASRP так работают все: задачу ставят агенту, а результат принимают только с записью о проверке. Этому учат сотрудников и подрядчиков. Для остальных в {SCHOOL|школе Arcanum12th} есть курс «ИИ-агенты»: он в продаже, программа ещё пишется.",
   "Everyone at ASRP works this way: a task goes to an agent, and a result is accepted only with a record of its review. Staff and contractors are taught this. For everyone else the {SCHOOL|Arcanum12th school} has the course AI Agents: it is on sale, and its programme is still being written."),
 h("Общая память", "Shared memory"),
 p("Агент не должен выдумывать факты о компании. Поэтому у ASRP есть открытая память: больше тысячи утверждений, и у каждого указан источник и статус. Её читают и свои агенты, и чужие ИИ-ассистенты, когда их спрашивают об ASRP. Подробнее: {@REPOSITORIES|«Память и хабы»~Memory and hubs}.",
   "An agent must not invent facts about the company. So ASRP keeps an open memory: more than a thousand statements, each with its source and status. Its own agents read it, and so do outside AI assistants when asked about ASRP. More: {@REPOSITORIES|«Память и хабы»~Memory and hubs}."),
 h("Один вход для всех проектов", "One entrance for every project"),
 s("tech", "Один аккаунт, выбор статьи, курса или картины, общая оплата, доступ", "One account, choosing a paper, a course or a painting, a shared payment, access",
   ("person", ("Вход", "один ASRP ID"), ("Sign in", "one ASRP ID"), "works"), ("cart", ("Выбор", "статья, курс, картина"), ("Choose", "a paper, course, painting"), "works"), ("coin", ("Оплата", "общая для всех"), ("Pay", "shared by all"), "built"), ("key", ("Доступ", "открывается сам"), ("Access", "opens by itself"), "built")),
 p("Читатель регистрируется один раз и входит в школу, журнал, СМИ и на арт-площадку под одним именем. За этим стоит общая служба asrp.tech. Проектам не нужно строить собственные аккаунты и кассы, поэтому новый может начать продажи быстрее.",
   "A reader signs up once and enters the school, the journal, the media outlet and the art marketplace under one name. A shared service, asrp.tech, stands behind this. Projects need no accounts or tills of their own, so a new one can start selling sooner."),
 e("backbone", "asrp", "TECH_BACKBONE", "asrp.tech: общий аккаунт и оплата", "asrp.tech: shared account and payment", "works", "Кто вошёл, аккредитован ли автор, что оплачено: на эти вопросы отвечает asrp.tech. Что человеку можно делать дальше, решает сам продукт.", "Who has signed in, whether the author is accredited, what is paid for: asrp.tech answers these. What a person may do next is up to each product."),
 h("Что технологии дают остальным проектам", "What technology gives the other projects"),
 links("links-tech", "Технологии уже дают четырём площадкам один аккаунт, школе сверку курса с сайтом, редакции черновики агентов, а сами берут факты из открытой памяти. В планах AION выбирает агента под задачу, а часть дохода от заказов идёт на исследования", "Technology already gives four platforms one account, the school a check of a course against the site, the newsroom agents' drafts, and itself takes facts from the open memory. Planned: AION picks an agent for a task, and part of the income from orders goes to research",
   ("gear", ("Технологии", "и ИИ"), ("Technology", "and AI")),
   (("shelf", ("Открытая память", "факты для агентов"), ("Open memory", "facts for the agents"), 1), ("rings", ("Заказы компаний", "задачи и доход"), ("Company orders", "tasks and income"), 1),),
   (("key", ("Один аккаунт", "школа, СМИ, журнал, арт"), ("One account", "school, media, journal, art"), 1), ("cap", ("Школа", "AION сверяет курс"), ("The school", "AION checks a course"), 1), ("play", ("ASRP.media", "черновики агентов"), ("ASRP.media", "agents' drafts"), 1), ("flask", ("Исследования", "часть дохода от заказов"), ("Research", "a share of order income"), 0),)),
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
 e("contract", "~wrench", "CONTRACT_ENGINEERING", "Разработка по договору", "Contract engineering", "works", f"Инженеры ASRP пишут программы и для внешних клиентов: телефонию, голосовой ИИ, платформы для офисной работы. Главная работа там не в соединении программ, а в том, чтобы заранее решить, какая система отвечает за какой факт о звонке. Два примера без имён клиентов лежат в [открытом портфолио]({GH}asrp-portfolio-public).", f"ASRP's engineers also write software for outside clients: telephony, voice AI, platforms for office work. The main work there is not connecting programs but deciding in advance which system answers for which fact about a call. Two examples, clients not named, are in the [open portfolio]({GH}asrp-portfolio-public)."),
])

P["earn"] = dict(file="HOW_ASRP_EARNS", col="#facc15", t=("Как мы зарабатываем", "How ASRP earns"), head=(('Доход должен оплатить', 'следующий опыт.'), ('Income is meant to pay', 'for the next study.')), sub=('Четыре способа и стадия каждого', 'Four ways and the stage of each'),
 desc=("Слева колба: сегодняшний опыт. От него стрелка к дому с четырьмя окнами. Два светятся: курсы и программы на заказ. Два ещё закрыты: продажа чужих работ и платный доступ. От дома монеты пунктиром идут к следующей колбе, потому что оплачивать новый опыт из дохода пока только планируется.", "On the left is a flask, today's study. An arrow leads from it to a house with four windows. Two are lit: courses and software made to order. Two are still closed: sales of other people's work and paid access. From the house dotted coins lead to the next flask, because paying for a new study out of income is still a plan."),
 lead=("ASRP зарабатывает четырьмя способами. Продаёт своё: курсы и вещи. Берёт 20 %, когда через неё продаёт автор курса или картины. Пишет программы на заказ. А позже будет брать плату за доступ, например к прогнозам. Курс можно купить, а разработку заказать уже сегодня. Часть дохода предназначена для новых исследований; это план.",
       "ASRP earns in four ways. It sells its own: courses and objects. It takes 20% when the author of a course or a painting sells through it. It writes software to order. And later it will charge for access, for example to forecasts. A course can be bought and software ordered today. Part of the income is meant for new research; that is the plan."),
 body=[
 h("Один оборот колеса", "One turn of the wheel"),
 s("earn", "Статья, аккаунт, покупка, оплата, исследования", "A story, an account, a purchase, a payment, research",
   ("page", ("Статья", "привлекла"), ("A story", "draws you in"), "works"), ("person", ("Аккаунт", "один на всё"), ("An account", "one for all"), "works"), ("cart", ("Покупка", "курс, картина, вещь"), ("A purchase", "a course, art, an object"), "works"), ("coin", ("Оплата", "80 % автору"), ("Payment", "80% to author"), "built"), ("flask", ("Наука", "новый вопрос"), ("Research", "a new question"), "plan")),
 p("Возьмём условный пример. Человек прочитал статью, завёл аккаунт и что-то купил. Сегодня это курс. Оплата картин на ASRP.art и платное чтение статей журнала ещё не открыты, кристалл и прогноз впереди. Правило одно: с продажи авторской работы 80 % получает автор, 20 % ASRP. Если авторский курс стоит 3 740 долларов, автор получает 2 992, а ASRP 748. Собственные курсы и вещи ASRP так не делятся. Доля ASRP по плану идёт на исследования, они дают новую статью, и колесо делает следующий оборот. Меценатство и гранты стоят отдельно: это поддержка, а не доход.",
   "Take a made-up example. A person read a story, opened an account and bought something. Today that is a course. Payment for paintings on ASRP.art and paid reading of journal papers are not open yet, and the crystal and the forecast lie ahead. The rule is one: of the sale of an author's work 80% goes to the author and 20% to ASRP. If an outside author's course costs 3,740 dollars, the author receives 2,992 and ASRP 748. ASRP's own courses and objects are not split this way. ASRP's share is meant for research, research gives a new paper, and the wheel turns again. Patronage and grants stand apart: they are support, not income."),
 e("wheel", "~wheel", "MONEY_WHEEL", "Как зарабатывает ASRP: подробно", "How ASRP earns, in detail", None, "Четыре способа зарабатывать и каждый шаг продажи. У любой суммы сказано, откуда она известна, а в конце — чего колесу ещё не хватает.", "The four ways to earn and every step of a sale. Each sum says how it is known, and the end lists what the wheel still lacks."),
 e("list", "~cart", "WHAT_ASRP_SELLS", "Что продаётся и за сколько", "What is sold and for how much", None, "Один список: курсы, обучение команд, разработка, искусство и вещи, у каждой строки стадия и цена, если она назначена.", "One list: courses, team training, software, art and objects, each with its stage and a price if one is set."),
 p("Тот же путь основатель описал шестью станциями: журнал, СМИ, школа, оператор, магазин, общая оплата. На {MONEY_WHEEL#поток-основателя-шесть-станций~the-founders-flow-six-stations|рисунке потока~picture of the flow} видно, где деньги приходят уже сегодня, а где только должны появиться.",
   "The founder described the same road as six stations: journal, media, school, operator, shop, ecosystem payment. The {MONEY_WHEEL#поток-основателя-шесть-станций~the-founders-flow-six-stations|рисунке потока~picture of the flow} shows where money comes in today and where it is only meant to appear."),
 h("По кругу идут не только деньги", "More than money goes round"),
 p("Вместе с деньгами движутся знания. Ученик ведёт дневник снов и проходит курс. Его записи, если он согласен, становятся материалом для исследований. Из них вырастают статьи, прогнозы {PRODUCT_GFS|GFS} и работы для {PRODUCT_EXCHANGE|будущего рынка}. А {PRODUCT_KAPUSTA|Капуста}, внутренняя единица школы и рынка, должна поощрять тех, чьи прогнозы точнее. Сегодня из этого круга работают дневник снов и курсы, остальное строится.",
   "Knowledge moves together with money. A student keeps a dream diary and takes a course. With consent, those records become material for research. Papers, {PRODUCT_GFS|GFS} forecasts and works for the {PRODUCT_EXCHANGE|future market} grow out of them. And {PRODUCT_KAPUSTA|Kapusta}, the internal unit of the school and the market, is meant to reward those whose forecasts are more accurate. Of this circle the dream diary and the courses run today; the rest is being built."),
 h("Восемь кругов и дорога одного человека", "Eight circles and one person's road"),
 e("lines", "~map", "PRODUCT_LINES", "От курса до товара и роли", "From a course to a product and a role", None, "Основатель ASRP описал восемь кругов, по которым могут идти деньги: кристалл, журнал, сны, UAP, шоколад и другие. Рядом шесть дорог, которые может пройти один человек.", "ASRP's founder described eight circles that money can follow: the crystal, the journal, dreams, UAP, chocolate and others. Beside them are six roads one person can take."),
 e("chains", "~link", "CHAINS", "Что уже работает вместе", "What already works together", None, "Семь цепочек, где одно действительно привело к другому. Видно, какие шаги записаны и какого звена не хватает.", "Seven chains where one thing really led to another. You can see which steps are recorded and which link is missing."),
 e("engine", "~play", "MONEY_ENGINE_TZ", "Генератор денег: замысел основателя", "The money engine: the founder's design", None, "Техническое задание Дениса Банченко от 1 декабря 2026 года. По нему сделана {https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/|интерактивная модель~interactive model}: откройте её и проследите путь денег сами.", "Denis Banchenko's specification of 1 December 2026. An {https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/|интерактивная модель~interactive model} was made from it: open it and follow the money yourself."),
 h("Пять этапов плана", "The five phases of the plan"),
 p("""Весной 2026 года основатели записали путь в пять этапов:

1. **Проверить эффект.** Довести исследования поля на плазме, дрожжах и растениях до повторяемых результатов и статьи.
2. **Первая выручка.** Курсы, магазин, краудфандинг, первый проданный прогноз.
3. **Персональное питание.** Первая версия {PRODUCT_BODY_FOOD|Body Food System}.
4. **Нейротехнологии.** Приборы и пробный запуск {PRODUCT_GMS|GMS} с рынком.
5. **Сложные рынки.** Фармацевтика, клиника, оборонные исследования.

Это план, сроки с тех пор не пересматривались: {ROADMAP|дорожная карта}.""",
   """In spring 2026 the founders wrote the road down in five phases:

1. **Test the effect.** Bring the field studies on plasma, yeast and plants to repeatable results and a paper.
2. **First revenue.** Courses, the shop, crowdfunding, the first forecast sold.
3. **Personal nutrition.** A first version of the {PRODUCT_BODY_FOOD|Body Food System}.
4. **Neurotechnology.** Devices and a trial launch of {PRODUCT_GMS|GMS} with its market.
5. **Demanding markets.** Pharmaceuticals, clinics, defence research.

This is a plan, and its dates have not been revised since: the {ROADMAP|roadmap}."""),
 h("Что может появиться дальше", "What may come next"),
 p("Какие направления способны приносить деньги, разобрано в двух обзорах. {PATHS_TO_MONEY_PRODUCTS|Пути к деньгам: продукты} — об искусстве, медиа, школе, танце, одежде и кристаллах. {PATHS_TO_MONEY_RESEARCH|Пути к деньгам: исследования} — об изучении UAP, плазме крови, растениях и прогнозах GFS.",
   "Two reviews look at which directions could bring money. {PATHS_TO_MONEY_PRODUCTS|Paths to money: products} covers art, media, the school, dance, clothing and crystals. {PATHS_TO_MONEY_RESEARCH|Paths to money: research} covers the UAP study, blood plasma, plants and GFS forecasts."),
])

P["company"] = dict(file="COMPANY", col="#a5b4ce", t=("Компания", "Company"), head=(('Исследовательская группа', 'из трёх человек.'), ('A research group', 'of three people.')), sub=('Две компании, две страны', 'Two companies, two countries'),
 desc=("Денис Банченко, Валерия Овсянникова и Михаил Капустин подняли знаки своей работы: лампочку, колбу и строку кода.", "Denis Banchenko, Valeria Ovseannicova and Mykhailo Kapustin hold up the signs of their work: a light bulb, a flask and a line of code."),
 lead=("ASRP — частная исследовательская группа на ранней стадии. Сейчас в команде Денис Банченко, Валерия Овсянникова и Михаил Капустин. Здесь можно узнать, кто за что отвечает, проверить документы двух юридических лиц и увидеть, что построено.",
       "ASRP is an early-stage private research group. The team today is Denis Banchenko, Valeria Ovseannicova and Mykhailo Kapustin. Here you can see who is responsible for what, check the papers of the two legal entities and find out what is built."),
 body=[
 h("Начните с пяти минут", "Start with five minutes"),
 e("five", "~clock", "ASRP_IN_FIVE_MINUTES", "ASRP за пять минут", "ASRP in five minutes", None, "Для тех, кто слышит об ASRP впервые: что исследует группа, какие у неё проекты, как они связаны, на что она живёт и кто за этим стоит.", "For those hearing about ASRP for the first time: what the group studies, which projects it has, how they connect, what it lives on and who stands behind it."),
 e("glance", "~eye", "AT_A_GLANCE", "Коротко и с подтверждениями", "At a glance, with proof", None, "Для тех, кто любит проверять: что есть сегодня и чем подтверждено каждое утверждение.", "For those who like to check: what exists today and what backs each statement."),
 h("Как основатели описывают ASRP", "How the founders describe ASRP"),
 p("В первом описании компании сказано: ASRP — «модульная экосистема, соединяющая образование, науку, медиа, R&D / deep tech, технологии сознания и коммерцию в одну связанную систему». Проще это выглядит так. Исследование даёт статью. СМИ пересказывает её обычным языком. Школа учит методу тех, кто хочет попробовать сам. Приборы и вещи помогают практиковать. А часть дохода должна оплатить следующее исследование. Вход везде один: один аккаунт открывает журнал, СМИ, школу и арт-площадку.",
   "The company's first description says: ASRP is \"a modular ecosystem that combines education, science, media, R&D / deep tech, consciousness technology and commerce into one cross-linked system\". Put simply, it looks like this. A study gives a paper. The media outlet retells it in everyday language. The school teaches the method to those who want to try it themselves. Devices and objects help with practice. And part of the income is meant to pay for the next study. There is one entrance everywhere: one account opens the journal, the media outlet, the school and the art platform."),
 p("Направлений несколько, и они стоят рядом: {@RESEARCH|исследования}, {@MEDIA_AND_JOURNAL|журнал и СМИ}, {@SCHOOL|школа}, {@GMS_AND_GFS|экономика сознания}, {@ART_AND_GOODS|искусство, приборы и вещи}, {@TECHNOLOGY_AND_AI|собственные ИИ-агенты}. Центр у них общий: исследования.",
   "There are several directions, and they stand side by side: {@RESEARCH|research}, {@MEDIA_AND_JOURNAL|the journal and the media outlet}, {@SCHOOL|the school}, {@GMS_AND_GFS|the consciousness economy}, {@ART_AND_GOODS|art, devices and objects}, {@TECHNOLOGY_AND_AI|its own AI agents}. They share one centre: research."),
 h("Люди и документы", "People and papers"),
 e("team", "~person", "TEAM", "Команда", "Team", None, "Денис Банченко, основатель и генеральный директор. Валерия Овсянникова, основатель и главный биомедицинский инженер. Михаил Капустин, сооснователь и технический директор.", "Denis Banchenko, founder and CEO. Valeria Ovseannicova, founder and chief biomedical engineer. Mykhailo Kapustin, co-founder and CTO."),
 e("legal", "~seal", "LEGAL_ENTITIES", "Юридические лица", "Legal entities", None, "Компания ASRP LLC во Флориде ведёт продажи и расчёты, ТОО «Перспективные Научно-Исследовательские Разработки» в Казахстане — исследования и патентную переписку. На странице номера, даты и ссылки на государственные реестры, по которым это можно проверить.", "ASRP LLC in Florida handles sales and payments; a limited partnership in Kazakhstan handles research and patent correspondence. The page gives numbers, dates and links to the state registers where this can be checked."),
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
