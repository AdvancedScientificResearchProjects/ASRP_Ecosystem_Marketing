**[English](README.md) | Русский**

[Экосистема ASRP](../README.ru.md) → [Память и хабы](../docs/sections/REPOSITORIES.ru.md) → **Интерактивный граф**

# Экосистема ASRP — Интерактивный граф

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/header-graph-readme-mobile.ru.svg"><img src="../docs/assets/sections/header-graph-readme.ru.svg" width="100%" alt="Круговая схема графа: все 147 узлов и 246 связей взяты из файла данных графа, каждая дуга объединяет узлы одного из 16 типов. Светом выделены пять связей, входящих в узел Global Mental System (GMS). Это архив на Q2 2026: схема не утверждает, что эти связи действуют сегодня."></picture>

*Круговая схема графа: все 147 узлов и 246 связей взяты из файла данных графа, каждая дуга объединяет узлы одного из 16 типов. Светом выделены пять связей, входящих в узел Global Mental System (GMS). Это архив на Q2 2026: схема не утверждает, что эти связи действуют сегодня.*

<picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/facts-graph-readme-mobile.ru.svg"><img src="../docs/assets/sections/facts-graph-readme.ru.svg" width="100%" alt="Главное. 147 узлов: люди, проекты, статьи; 246 связей: кто с чем связан; В браузере: без регистрации (работает); 2 языка: русский и английский (работает)"></picture>

**На этой странице:** [Что внутри](#что-внутри) · [Вариант 1 — Открыть живую версию](#вариант-1--открыть-живую-версию) · [Вариант 2 — Запустить локально](#вариант-2--запустить-локально) · [Вариант 3 — Импорт в Kumu.io для размещённой карты, которой можно делиться](#вариант-3--импорт-в-kumuio-для-размещённой-карты-которой-можно-делиться) · [Структура графа](#структура-графа) · [Обновление графа](#обновление-графа) · [Для чего это полезно](#для-чего-это-полезно) · [Заметки / открытые вопросы](#заметки--открытые-вопросы) · [Поддержать](#поддержать) · [Куда дальше](#куда-дальше)

<!-- section-nav:end -->

> Статусы и цифры на этой странице приведены на 2 квартал 2026, если не указана другая дата, и даны со слов проекта; независимо они не перепроверялись. Данные графа описывают 2 квартал 2026; текущая картина того, как ASRP зарабатывает, — [Колесо денег](../docs/MONEY_WHEEL.ru.md).

> 🌐 **Живая ссылка:** **<https://asrp-graph.surge.sh/preview.html>** — открывается на любом устройстве, без регистрации.
>
> 147 сущностей · 246 связей · двуязычный EN ⇄ RU · 16 типов сущностей · раскладка fcose с учётом подписей · эмодзи-иконки для каждого типа · фильтр по типам / поиск / экспорт в PNG.

> 💛 **Понравился граф? Поддержите работу:** **<https://asrp.tech/en/patrons>** · **<https://asrp.tech/ru/patrons>**

## Что внутри

```
asrp_kumu.json     — данные графа (формат Kumu blueprint)
preview.html       — автономный интерактивный просмотрщик (регистрация не нужна)
build_blueprint.py — Python-источник, генерирующий asrp_kumu.json
libs/              — вендорные cytoscape.js + fcose + cose-bilkent (~700 KB)
README.md          — этот файл
```

## Вариант 1 — Открыть живую версию

<picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/open-graph-readme-mobile.ru.svg"><img src="../docs/assets/sections/open-graph-readme.ru.svg" width="100%" alt="Паутина, в узлах которой люди, исследования, статьи и сайты. На настоящей карте узлов 147: нажмите на любой, и она покажет, с чем он связан. Данные карты описывают весну 2026 года."></picture>

*Паутина, в узлах которой люди, исследования, статьи и сайты. На настоящей карте узлов 147: нажмите на любой, и она покажет, с чем он связан. Данные карты описывают весну 2026 года.*

**<https://asrp-graph.surge.sh/preview.html>**

Размещено на бесплатном тарифе Surge.sh (24/7, неограниченный трафик, HTTPS, CDN-узлы в 10 городах). Для просмотра аккаунт не нужен.

## Вариант 2 — Запустить локально

```bash
cd graph/
python3 -m http.server 8765
# then open http://localhost:8765/preview.html in a browser
```

**Что можно делать в просмотрщике:**
- Клик по любому узлу → все поля + связи (стрелки входящих/исходящих + тип связи)
- Чипы фильтра по типам (справа вверху) → включение и выключение целых категорий
- Поле поиска → подсвечивает подходящие узлы + их ближайших соседей
- Три раскладки: `cose` (силовая), `concentric` (хабы в центре), `tree`
- Кнопка **PNG export** → сохраняет скриншот текущего вида в 2× разрешении
- Перетаскивание, масштаб, сдвиг холста
- Все 16 типов сущностей выделены цветом (см. легенду на панели)

## Вариант 3 — Импорт в Kumu.io для размещённой карты, которой можно делиться

Пошагово:

1. Зарегистрируйтесь в Kumu (бесплатно для публичных проектов): https://kumu.io/signup
2. New Project → назовите, например, *ASRP Marketing Ecosystem* → выберите **Public** (бесплатно) или Private (пробный период)
3. Нажмите зелёный **+** внизу пустой карты → **Import** → **Advanced** → **Import JSON file** → загрузите `asrp_kumu.json`
4. Kumu автоматически отрисует граф. Можно:
   - Использовать панель legend / decorate, чтобы задать цвета и формы по типам
   - Добавлять собственные поля, фильтры видов, перспективы
   - Получить публичную ссылку, которой можно делиться (в любом браузере, аккаунт Kumu у зрителей не нужен)
   - Экспортировать в PNG/SVG/PDF прямо из меню загрузки Kumu
5. Процесс повторного импорта: отредактируйте `build_blueprint.py`, перегенерируйте `asrp_kumu.json`, перетащите новый файл в проект Kumu (Kumu дедуплицирует по `id`)

## Структура графа

<sub>Тип · Кол-во · Что это</sub>

<img align="left" width="64" src="../docs/assets/sections/in-box-repos-116.svg" alt=""> **`project`** · 26<br>*Что это:* Все продукты ASRP как узлы графа: рабочие (4), в активной разработке (13 узлов; в списке компонентов 12), планируемые (3), исследовательские репозитории (6 узлов; Научный хаб ASRP насчитывает 14 исследований в 8 семействах, 5 публичных)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-chat-repos.svg" alt=""> **`channel`** · 24<br>*Что это:* Соцканалы — TikTok / YouTube / Telegram / LinkedIn / Facebook / X / IG / RG<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-shelf-repos.svg" alt=""> **`institution`** · 21<br>*Что это:* DARPA, Tesla, NIH/NCI, DoE/LANL, Stanford, Cortical Labs, NSWC IHD, VA, Boeing, JINR Dubna и др.<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-globe-repos.svg" alt=""> **`person · external`** · 11<br>*Что это:* Контакты в NSWC IHD, Стэнфорде (2), NIH/NCI и Cortical Labs — по ролям (частные лица не называются)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-person-repos-92.svg" alt=""> **`person · team`** · 10<br>*Что это:* Участники и соавторы на Q2 2026. На 30 декабря 2026 года в команде трое: Banchenko, Ovseannicova, Kapustin. Соавторы статей: Bilovodenko, Savelev, Sepehri, Grivtsova. Участники команды того времени: Zmiienko, Kryliuk, Gromyko<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-seal-repos-116.svg" alt=""> **`patent`** · 9<br>*Что это:* 6 национальных заявок KZ из Научного хаба ASRP (ни одна не выдана; 7-я, PCT/KZ2026/000010, считается отозванной, узла нет) + записи GMS и Banchenko-Technology + 1 из 3 регистраций авторского права США (произведения, не патенты)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-page-repos-116.svg" alt=""> **`publication`** · 8<br>*Что это:* 8 канонических работ ASRP на ResearchGate — подмножество ResearchGate из 11 публикаций и отчётов Научного хаба, 10 с DOI (Inspira-X, BCI report, GMS/GFS, Grivtsova, Forecasting, Dream-sync, Banchenko-Market, Lucid-dream induction)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-out-repos.svg" alt=""> **`outreach`** · 8<br>*Что это:* Cortical Labs, NSWC IHD, лаборатория Стэнфорда, NCI SBIR, DoE first-read (вывод), лог инвесторов — контакты, не партнёрства<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-coin-repos.svg" alt=""> **`funding-source`** · 7<br>*Что это:* Меценаты, инвесторы, краудфандинг, госконтракты, гранты, партнёрские комиссии, прямые продажи<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-bulb-repos.svg" alt=""> **`theory-anchor`** · 5<br>*Что это:* Гипотеза временной десинхронизации, фреймворк 3D-Time, таксономия Channel-19/21, статья о гиперболической дисперсии<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-map-repos-92.svg" alt=""> **`cluster`** · 5<br>*Что это:* Группы целевых компаний: клеточное мясо, big-pharma / функциональное питание, биореакторы / производители водорослей, семена и агро-инпуты, спортивное питание<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-clock-repos.svg" alt=""> **`event`** · 4<br>*Что это:* Theta Hackathon Berlin, AstanaHub Pitch Battle, ECP-2026-04-04<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-doc2-repos.svg" alt=""> **`legal-entity`** · 3<br>*Что это:* US LLC (Флорида) + KZ ТОО ПНИР + UK-юрлицо (ликвидировано в 2019)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-gear-repos.svg" alt=""> **`tooling-class`** · 3<br>*Что это:* Классы инструментов контент-фабрики: AI-производство видео, мультиплатформенная публикация, почасовая автоматизация Pinterest<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-medal-repos.svg" alt=""> **`accreditation`** · 2<br>*Что это:* Доступ к порталу DARPA BAA + Tesla Business Program<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-eye-repos.svg" alt=""> **`legal-disclosure`** · 1<br>*Что это:* Пункт об UBO<br clear="left">

Числа посчитаны по `asrp_kumu.json` 17 ноября 2026.

**Итого: 147 сущностей, 246 связей, средняя степень 3,3.**

Топ-хабы (самые связанные узлы): ASRP LLC (Флорида) (23), ASRP ТОО ПНИР (Казахстан) (21), DAAT Crystal (17), Банченко Денис Юрьевич (14), UAP_Reverse_Engineering_Study (14), ASRP.media (13), GFS — Глобальная система прогнозирования (11), Arcanum12th.education (10).

## Обновление графа

Отредактируйте `build_blueprint.py` (Python — добавляет сущности и связи через две вспомогательные функции `E()` и `C()`), затем выполните:

```bash
python3 build_blueprint.py
```

Повторный импорт сохраняет ID стабильными, поэтому Kumu / preview подхватывают только изменения.

## Для чего это полезно

- **Разговоры с инвесторами и партнёрами**: откройте preview, кликните Cortical Labs → увидите исследование плазмы → Valeria как воспроизводящая → whitepaper GMS/GFS → коммерческий слой Banchenko-Market → всё на одном экране.
- **Исследование в стиле OSINT**: отфильтруйте только `outreach` + `person · external` + `institution` → увидите сеть контактов (Cortical Labs / Stanford / NSWC IHD / DoE / NCI; контакты, не партнёрства).
- **Проверка покрытия**: отфильтруйте `patent` и убедитесь, что каждый узел патентной заявки связан со своим продуктовым проектом.
- **Полнота данных**: отфильтруйте `publication` и проверьте авторство — у каждой статьи как минимум Denis в соавторах, плюс нужные члены команды.

## Заметки / открытые вопросы

- Сущность **JINR Dubna + элемент 115** включена как институциональный контекст для работы по UAP, но полный граф UAP-репозитория (хронология Lazar, архив Chernobrov, Kazatomprom и т. д.) намеренно живёт в отдельном репозитории `UAP_Reverse_Engineering_Study` по маршрутизации Denis. Этот граф ссылается на институт, но не дублирует внутреннюю сеть сущностей UAP.
- **Две компании LinkedIn + проектные группы**: вторая страница компании и дополнительные проектные группы (`ASRP.fashion` / `ASRP.drift` / `Arcanum12th`) — заготовки; заполнить, когда будут подтверждены живые URL.
- **Лог инвесторского аутрича**: узел-заглушка есть в графе; заполнить, когда Denis пришлёт исходный список контактов фондов/частных лиц.
- **Mewery Brno**: включён как заглушка до подтверждения Denis, что чешского партнёра по клеточному мясу можно называть публично.

## Поддержать

Если этот граф помогает вам разобраться с ASRP — для разговора с инвесторами, OSINT-работы, партнёрских питчей — поддержите работу за ним. Уровни меценатства финансируют лаборатории, open-source инструменты и поддержание этого графа в двуязычном виде.

→ **<https://asrp.tech/en/patrons>** · **<https://asrp.tech/ru/patrons>** · **<https://asrp.tech/ru/donate/asrp>** (Inspira-X pre-launch)

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Куда дальше

Карта показывает связи. Откуда взята каждая цифра об ASRP, можно проверить на следующей странице. **[Цифры и их источники →](../docs/MEMORY_FACTS.ru.md)**

<a href="../docs/MEMORY_FACTS.ru.md"><picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/go-memory-facts-mobile.ru.svg"><img src="../docs/assets/sections/go-memory-facts.ru.svg" width="100%" alt="Цифры и их источники"></picture></a>

**Ещё за этой дверью**

<a href="../docs/WHERE_THINGS_ARE.ru.md"><img src="../docs/assets/sections/mini-where-things-are.ru.svg" width="148" alt="Все открытые репозитории"></a> <img src="../docs/assets/sections/here-graph-readme.ru.svg" width="148" alt="Интерактивный граф (вы здесь)"> <a href="../docs/MEMORY_FACTS.ru.md"><img src="../docs/assets/sections/mini-memory-facts.ru.svg" width="148" alt="Цифры и их источники"></a> <a href="../docs/OLD_README_LINKS.ru.md"><img src="../docs/assets/sections/mini-old-readme-links.ru.svg" width="148" alt="Старые ссылки"></a> <a href="../docs/RECOMMENDATIONS.ru.md"><img src="../docs/assets/sections/mini-recommendations.ru.svg" width="148" alt="Проверка репозиториев"></a> <a href="../docs/MONEY_ENGINE_TZ.ru.md"><img src="../docs/assets/sections/mini-money-engine-tz.ru.svg" width="148" alt="Техзадание основателя"></a> <a href="../docs/MAINTAINERS.ru.md"><img src="../docs/assets/sections/mini-maintainers.ru.svg" width="148" alt="Для сопровождающих"></a> <a href="../docs/KNOWLEDGE_LAYER.ru.md"><img src="../docs/assets/sections/mini-knowledge-layer.ru.svg" width="148" alt="Открытые знания для ИИ"></a>

[Все открытые репозитории](../docs/WHERE_THINGS_ARE.ru.md) · **Интерактивный граф** · [Цифры и их источники](../docs/MEMORY_FACTS.ru.md) · [Старые ссылки](../docs/OLD_README_LINKS.ru.md) · [Проверка репозиториев](../docs/RECOMMENDATIONS.ru.md) · [Техзадание основателя](../docs/MONEY_ENGINE_TZ.ru.md) · [Для сопровождающих](../docs/MAINTAINERS.ru.md) · [Открытые знания для ИИ](../docs/KNOWLEDGE_LAYER.ru.md)

**Вернуться к двери:** [Память и хабы](../docs/sections/REPOSITORIES.ru.md)

<a href="../docs/sections/REPOSITORIES.ru.md"><picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/gate-repos-mobile.ru.svg"><img src="../docs/assets/sections/gate-repos.ru.svg" width="100%" alt="Память и хабы"></picture></a>

**Все десять дверей:** [Об ASRP](../docs/sections/COMPANY.ru.md) · [Исследования и патенты](../docs/sections/RESEARCH.ru.md) · [Медиа](../docs/sections/MEDIA_AND_JOURNAL.ru.md) · [Школа](../docs/sections/SCHOOL.ru.md) · [Экономика сознания](../docs/sections/GMS_AND_GFS.ru.md) · [Искусство, приборы, вещи](../docs/sections/ART_AND_GOODS.ru.md) · [Как мы зарабатываем](../docs/sections/HOW_ASRP_EARNS.ru.md) · [Партнёрам и меценатам](../docs/sections/PARTNERS_AND_PATRONS.ru.md) · [Технологии и ИИ](../docs/sections/TECHNOLOGY_AND_AI.ru.md) · [Память и хабы](../docs/sections/REPOSITORIES.ru.md)

[Главная страница](../README.ru.md) · [Все страницы](../docs/README.ru.md)

---

**Последнее обновление:** 2026-12-30 · [↑ Наверх](#экосистема-asrp--интерактивный-граф) · [EN](README.md) · [RU](README.ru.md)

**Поддержать:** если эта работа для вас ценна — [asrp.tech/ru/patrons](https://asrp.tech/ru/patrons)

<!-- page-nav:end -->
