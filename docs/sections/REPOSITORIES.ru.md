**[English](REPOSITORIES.md) | Русский**

[Экосистема ASRP](../../README.ru.md) → **Память и хабы**

# Память и хабы

Наши знания были разбросаны примерно по 165 репозиториям, сайтам и журналам; в апрельской концепции 2026 года сказано, что это мешало серьёзным разговорам с инвесторами и партнёрами. Теперь главное собрано в девяти открытых хабах, и у каждого утверждения указан источник. Партнёр может проверить утверждение без долгой переписки, а ИИ-ассистент — верно ответить на вопрос об ASRP.

<picture><source media="(max-width: 600px)" srcset="../assets/sections/header-repos-mobile.ru.svg"><img src="../assets/sections/header-repos.ru.svg" width="100%" alt="Дерево с девятью светящимися узлами, по одному на каждый открытый хаб. Его корни уходят в документы: свет поднимается от первоисточников к хабам. Так устроены наши архивы: утверждение в хабе опирается на документ."></picture>

*Дерево с девятью светящимися узлами, по одному на каждый открытый хаб. Его корни уходят в документы: свет поднимается от первоисточников к хабам. Так устроены наши архивы: утверждение в хабе опирается на документ.*

**На этой странице:** [Что происходит с одним утверждением](#что-происходит-с-одним-утверждением) · [Зачем это ИИ-ассистентам](#зачем-это-ии-ассистентам) · [Девять хабов](#девять-хабов) · [Найти нужное](#найти-нужное) · [Как мы ведём этот архив](#как-мы-ведём-этот-архив) · [Куда дальше](#куда-дальше)

## Что происходит с одним утверждением

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-repos-mobile.ru.svg"><img src="../assets/sections/story-repos.ru.svg" width="100%" alt="Утверждение получает источник, затем статус, затем попадает в ответ человеку или ИИ"></picture>

Возьмём фразу «исследователи ASRP подали семь патентных заявок». В памяти она записана один раз. Рядом стоят документ, из которого это известно, дата и статус. Статусов четыре:

- **Задокументировано:** так написано в документе; само по себе это ещё не делает утверждение верным. Таких записей 462.
- **Заявлено:** кто-то так сказал, и мы указываем, кто именно. Само сообщение ещё не подтверждает, что так и было. Их 698.
- **Открыто:** вопрос не решён. Их 88.
- **Опровергнуто:** документ говорит обратное, рядом стоит исправление. Их 26.

Если цифра изменилась, её правят в одном месте, а страницы собираются из записей заново. У каждого выпуска памяти есть список изменений и список хешей файлов: по нему видно, что файл не менялся после выпуска. «Проверено» здесь значит «не изменено», а не «истинно».

<a href="../MEMORY_FACTS.ru.md"><img align="left" width="84" src="../assets/sections/tile-facts.svg" alt="Факты в памяти"></a>
**[Факты в памяти](../MEMORY_FACTS.ru.md)**<br>
Цифры, патентные заявки, роли и суммы с этих страниц, и рядом с каждой её запись в памяти: статус, источник и формулировка.<br clear="left">

## Зачем это ИИ-ассистентам

Раньше человек искал компанию в поисковике и сам читал её сайт. Теперь он часто спрашивает ИИ-ассистента, например ChatGPT или Claude: «Чем занимается ASRP?» Ассистент отвечает по тому, что нашёл в открытом доступе. Найдёт обрывки и старые цифры, ответит с ошибками.

Поэтому мы готовим свои знания так, чтобы машина могла их найти, понять и верно пересказать. Каждый факт записан отдельной строкой с источником. В начале лежит короткий путеводитель для ассистента, файл [`llms.txt`](../../llms.txt): в нём сказано, что это за компания и где что искать. Такая подготовка называется GEO, оптимизация для ИИ-поиска. Это то же, что давно делают для поисковиков, только читатель теперь ассистент.

Проверяют это тоже на ИИ. Перед последним выпуском памяти три модели ответили по ней на 24 вопроса об ASRP, и все 72 ответа признаны верными; оценивала их тоже модель. Те же записи читают собственные [ИИ-агенты ASRP](TECHNOLOGY_AND_AI.ru.md).

<a href="../KNOWLEDGE_LAYER.ru.md"><img align="left" width="84" src="../assets/sections/tile-layer.svg" alt="Слой знаний и GEO"></a>
**[Слой знаний и GEO](../KNOWLEDGE_LAYER.ru.md)** · работает<br>
Подробно: как хранится факт, какие файлы читают машины и чем память помогает продажам и агентам.<br clear="left">

## Девять хабов

Хаб — открытый репозиторий на GitHub, в котором собраны материалы по одной теме: записи, их источники и история изменений.

**Чтобы проверить**

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory"><img align="left" width="84" src="../assets/sections/tile-hub-memory.svg" alt="ASRP_All_Memory: память компании"></a>
**[ASRP_All_Memory: память компании](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory)** · работает<br>
Кто, что, когда и откуда это известно: 1 274 факта о людях, проектах и работах ASRP и связи между ними. С неё начинают и люди, и ИИ.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub"><img align="left" width="84" src="../assets/sections/tile-hub-research.svg" alt="ASRP_Research_Hub: исследования"></a>
**[ASRP_Research_Hub: исследования](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub)** · работает<br>
Какие исследования идут и на какой они стадии: 14 исследований, пять из них открыты, 11 публикаций и отчётов.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub"><img align="left" width="84" src="../assets/sections/tile-hub-patents.svg" alt="ASRP_Patents_Hub: патентные заявки"></a>
**[ASRP_Patents_Hub: патентные заявки](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub)** · работает<br>
Номера и даты семи заявок, которые исследователи подали от своего имени. Патентов пока не выдано.<br clear="left">

**Чтобы читать**

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.science_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-science.svg" alt="ASRP_ASRP.science_Documents: статьи журнала"></a>
**[ASRP_ASRP.science_Documents: статьи журнала](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.science_Documents)** · работает<br>
Три статьи собственного журнала ASRP, у каждой есть DOI.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-media.svg" alt="ASRP_ASRP.media_Documents: материалы СМИ"></a>
**[ASRP_ASRP.media_Documents: материалы СМИ](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents)** · работает<br>
29 материалов ASRP.media из 31, вышедшего на сайте: 18 интервью, девять статей и два исследовательских материала.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.press_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-press.svg" alt="ASRP_ASRP.press_Documents: что писала пресса"></a>
**[ASRP_ASRP.press_Documents: что писала пресса](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.press_Documents)** · работает<br>
61 публикация с 29 сайтов за 2021–2026 годы. Больше половины, 36, написали другие издания.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-school.svg" alt="ASRP_Arcanum12th_Documents: тексты школы"></a>
**[ASRP_Arcanum12th_Documents: тексты школы](https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents)** · работает<br>
68 бесплатных текстов школы Arcanum12th, 46 из них на русском и английском.<br clear="left">

**Чтобы выбрать**

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog"><img align="left" width="84" src="../assets/sections/tile-hub-courses.svg" alt="ASRP_Courses_Catalog: каталог курсов"></a>
**[ASRP_Courses_Catalog: каталог курсов](https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog)** · работает<br>
Чему учит каждый курс и кому он подойдёт: 15 курсов, 14 из них в продаже.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public"><img align="left" width="84" src="../assets/sections/tile-hub-portfolio.svg" alt="asrp-portfolio-public: программы для клиентов"></a>
**[asrp-portfolio-public: программы для клиентов](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public)** · работает<br>
Два примера программ, сделанных для внешних клиентов. Имена клиентов не названы.<br clear="left">

## Найти нужное

<a href="../WHERE_THINGS_ARE.ru.md"><img align="left" width="84" src="../assets/sections/tile-where.svg" alt="Где что лежит"></a>
**[Где что лежит](../WHERE_THINGS_ARE.ru.md)**<br>
Все открытые репозитории ASRP, включая пять с кодом и данными исследований: что внутри и зачем туда идти.<br clear="left">

<a href="../../graph/README.ru.md"><img align="left" width="84" src="../assets/sections/tile-graph.svg" alt="Интерактивный граф"></a>
**[Интерактивный граф](../../graph/README.ru.md)** · работает<br>
Карта ASRP на второй квартал 2026 года: 147 узлов и 246 связей, которые можно двигать и искать. [Открыть граф в браузере](https://asrp-graph.surge.sh/preview.html).<br clear="left">

## Как мы ведём этот архив

Пришли по старой ссылке? Страница [«Куда переехали старые разделы»](../OLD_README_LINKS.ru.md) подскажет новый адрес. [Проверка репозиториев агентами](../RECOMMENDATIONS.ru.md) показывает, что в 17 репозиториях стоит починить и в каком порядке. Здесь же хранится [задание основателя от 1 декабря 2026 года](../MONEY_ENGINE_TZ.ru.md), по которому нарисованы схемы денег. А если хотите пересобрать этот репозиторий сами, откройте [«Для сопровождающих»](../MAINTAINERS.ru.md).

## Куда дальше

Вы узнали, где лежат записи. Дальше: люди, которые за ними стоят. Круг замкнулся. **[Об ASRP →](COMPANY.ru.md)**

<a href="COMPANY.ru.md"><picture><source media="(max-width: 600px)" srcset="../assets/sections/gate-company-mobile.ru.svg"><img src="../assets/sections/gate-company.ru.svg" width="100%" alt="Об ASRP"></picture></a>

**Все десять дверей**

<a href="COMPANY.ru.md"><img src="../assets/sections/mini-company.ru.svg" width="148" alt="Об ASRP"></a> <a href="RESEARCH.ru.md"><img src="../assets/sections/mini-research.ru.svg" width="148" alt="Исследования и патенты"></a> <a href="MEDIA_AND_JOURNAL.ru.md"><img src="../assets/sections/mini-media.ru.svg" width="148" alt="Медиа"></a> <a href="SCHOOL.ru.md"><img src="../assets/sections/mini-school.ru.svg" width="148" alt="Школа"></a> <a href="GMS_AND_GFS.ru.md"><img src="../assets/sections/mini-gms.ru.svg" width="148" alt="Экономика сознания"></a> <a href="ART_AND_GOODS.ru.md"><img src="../assets/sections/mini-art.ru.svg" width="148" alt="Искусство, приборы, вещи"></a> <a href="HOW_ASRP_EARNS.ru.md"><img src="../assets/sections/mini-earn.ru.svg" width="148" alt="Как мы зарабатываем"></a> <a href="PARTNERS_AND_PATRONS.ru.md"><img src="../assets/sections/mini-partners.ru.svg" width="148" alt="Партнёрам и меценатам"></a> <a href="TECHNOLOGY_AND_AI.ru.md"><img src="../assets/sections/mini-tech.ru.svg" width="148" alt="Технологии и ИИ"></a> <img src="../assets/sections/here-repos.ru.svg" width="148" alt="Память и хабы (вы здесь)">

[Об ASRP](COMPANY.ru.md) · [Исследования и патенты](RESEARCH.ru.md) · [Медиа](MEDIA_AND_JOURNAL.ru.md) · [Школа](SCHOOL.ru.md) · [Экономика сознания](GMS_AND_GFS.ru.md) · [Искусство, приборы, вещи](ART_AND_GOODS.ru.md) · [Как мы зарабатываем](HOW_ASRP_EARNS.ru.md) · [Партнёрам и меценатам](PARTNERS_AND_PATRONS.ru.md) · [Технологии и ИИ](TECHNOLOGY_AND_AI.ru.md) · **Память и хабы**

[Главная страница](../../README.ru.md) · [Все страницы](../README.ru.md)

---

**Последнее обновление:** 2026-12-30 · [↑ Наверх](#память-и-хабы) · [EN](REPOSITORIES.md) · [RU](REPOSITORIES.ru.md)

**Поддержать:** если эта работа для вас ценна — [asrp.tech/ru/patrons](https://asrp.tech/ru/patrons)
