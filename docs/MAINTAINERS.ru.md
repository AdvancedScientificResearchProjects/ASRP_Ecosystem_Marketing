**[English](MAINTAINERS.md) | Русский**

[Экосистема ASRP](../README.ru.md) → [Память и хабы](sections/REPOSITORIES.ru.md) → **Для сопровождающих**

# Экосистема ASRP — Для сопровождающих

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="assets/sections/header-maintainers-mobile.ru.svg"><img src="assets/sections/header-maintainers.ru.svg" width="100%" alt="Окно терминала и отметка проверки обозначают этапы сопровождения репозитория. Руководство описывает сборку навигации, схем и файлов данных."></picture>

*Окно терминала и отметка проверки обозначают этапы сопровождения репозитория. Руководство описывает сборку навигации, схем и файлов данных.*

<picture><source media="(max-width: 600px)" srcset="assets/sections/facts-maintainers-mobile.ru.svg"><img src="assets/sections/facts-maintainers.ru.svg" width="100%" alt="Главное. Карта папок: что где лежит; Программы: собирают страницы; Проверки: ищут потери и ошибки"></picture>

**На этой странице:** [Структура репозитория](#структура-репозитория) · [Как устроена главная страница](#как-устроена-главная-страница) · [Пересборка и проверка](#пересборка-и-проверка) · [Прежние значки](#прежние-значки) · [Куда дальше](#куда-дальше)

<!-- section-nav:end -->

> Как устроен репозиторий и как пересобрать его генерируемые части. Чтобы читать об ASRP, эта страница не нужна.

## Структура репозитория

<picture><source media="(max-width: 600px)" srcset="assets/sections/open-maintainers-mobile.ru.svg"><img src="assets/sections/open-maintainers.ru.svg" width="100%" alt="Открытый часовой механизм: шестерёнки обозначают тексты, программы и готовые страницы. Меняется текст или цифра — программы заново собирают страницы, где они стоят. Чтобы читать об ASRP, эта страница не нужна."></picture>

*Открытый часовой механизм: шестерёнки обозначают тексты, программы и готовые страницы. Меняется текст или цифра — программы заново собирают страницы, где они стоят. Чтобы читать об ASRP, эта страница не нужна.*

```
ASRP_Ecosystem_Marketing/
├── README.md / README.ru.md
│     # главная: короткая витрина,
│     на двух языках
├── CHANGELOG(.ru).md
│     # история изменений
├── LICENSE
│     # все права защищены; исключения
│     перечислены внутри
├── .asrp/project.yaml
│     # манифест проекта ASRP
├── docs/
│   ├── README(.ru).md
│   │     # указатель документации
│   ├── sections/
│   │     # по странице на каждую дверь
│   │     главной (создаются сами)
│   ├── WHAT_ASRP_SELLS(.ru).md
│   │     # полный список (создаётся сам)
│   ├── AT_A_GLANCE(.ru).md
│   │     # коротко, подтверждения
│   ├── STATUS_TODAY(.ru).md
│   │     # что насколько построено
│   ├── WHERE_THINGS_ARE(.ru).md
│   │     # открытые репозитории
│   ├── data/
│   │     # site_map, hub, money_wheel,
│   │     product_lines, факты памяти
│   ├── ECOSYSTEM(.ru).md
│   │     # тезис, кластеры, схемы,
│   │     статус компонентов
│   ├── RESEARCH_AND_IP(.ru).md
│   │     # статьи, патентные заявки,
│   │     аккредитации
│   ├── TEAM(.ru).md
│   │     # команда руководства
│   ├── LEGAL_ENTITIES(.ru).md
│   │     # данные реестров, примечание
│   │     о владении и UBO
│   ├── PATHS_TO_MONEY_RESEARCH(.ru).md
│   ├── PATHS_TO_MONEY_PRODUCTS(.ru).md
│   ├── VALUATION(.ru).md
│   │     # потенциальная капитализация
│   │     v2: ядро, подсистемы,
│   │     сценарии, тендеры,
│   │     краудфандинг
│   ├── MARKET_ANALYSIS(.ru).md
│   │     # анализ рынков: страница-хаб
│   ├── market/
│   │     # страницы рынков, реестры
│   │     (CSV), методология
│   ├── TRACK_RECORD(.ru).md
│   │     # девять кейсов
│   ├── OUTREACH(.ru).md
│   │     # воронка и журнал аутрича
│   ├── FUNDING(.ru).md
│   │     # потоки финансирования,
│   │     меценаты, поддержка
│   ├── MEDIA_AND_CHANNELS(.ru).md
│   │     # медиа-стратегия, каналы,
│   │     темы в прессе
│   ├── TARGET_MARKETS(.ru).md
│   │     # цели аутрича по вертикалям
│   ├── ROADMAP(.ru).md
│   │     # пять этапов
│   ├── PARTNERSHIPS_AND_TERMS(.ru).md
│   └── assets/
│         # баннер, инфографика, схемы,
│         значки (генерируемые SVG)
├── assets/diagrams/
│     # исходные PNG-схемы
├── whitepaper/
│     # список публикаций и аннотации
│     (README.md / README.ru.md)
├── graph/
│     # интерактивный граф: данные,
│     просмотр, генератор, потоки денег
├── archive/
│     # прежние версии README, сохранены
│     дословно, и шапка последней
│     длинной главной
├── tools/
│     # опись содержимого, проверка на
│     потери, генераторы графики
└── tests/
      # регрессионная проверка на потери
```

## Как устроена главная страница

`README.md` и `README.ru.md` — короткая витрина. Длинный текст живёт на подробной странице, а витрина на него ссылается. Тест `tests/test_hub.py` не проходит, если главная вышла за рамки: размер, один большой рисунок (обложка) и одно место под рисунок экосистемы, никаких свёрнутых блоков, а двери, таблица для читателей и ключевые факты стоят в первых 15 000 знаков.

<sub>Часть · Данные → инструмент</sub>

<img align="left" width="64" src="assets/sections/in-cart-repos-92.svg" alt=""> **Что продаёт ASRP (коротко и [полный список](WHAT_ASRP_SELLS.ru.md)), стадии, восемь контуров**<br>`docs/​data/​hub.json`; стадии и цены берутся из `money_​wheel.json` и `product_​lines.json`<br>→ `tools/​build_​ecosystem.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-shelf-repos.svg" alt=""> **Репозитории; `llms.txt`; JSON-LD**<br>`metadata.yaml`<br>→ `tools/​build_​ecosystem.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-door-repos-92.svg" alt=""> **Двери, таблица для читателей, [все страницы](README.ru.md), страницы разделов в `docs/​sections/`, путь к странице, меню раздела, «назад» и «дальше»**<br>`docs/​data/​site_​map.json`<br>→ `tools/​build_​nav.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-page-repos.svg" alt=""> **Рамка страниц за дверями: рисунок сверху, «Главное», «Куда дальше»**<br>`docs/​data/​doors.json`<br>→ `tools/​build_​doors.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-check-repos.svg" alt=""> **Факты памяти**<br>`docs/​data/​memory_​claims.json`<br>→ `tools/​check_​memory_​sync.py --write`<br clear="left">

<img align="left" width="64" src="assets/sections/in-eye-repos.svg" alt=""> **Телефонные варианты, ширина и описания рисунков**<br>файлы SVG<br>→ `tools/​mobile_​pictures.py`<br clear="left">

<a href="OLD_README_LINKS.ru.md"><img align="left" width="64" src="assets/sections/in-out-repos.svg" alt=""></a> **[Куда переехали старые разделы](OLD_README_LINKS.ru.md)**<br>архивные главные страницы<br>→ `tools/​build_​legacy_​map.py`<br clear="left">

Новой странице нужны обе языковые версии и одна запись в `docs/data/site_map.json`; затем запустите `tools/build_nav.py`. Новой позиции в продаже нужна одна запись в `sells` файла `docs/data/hub.json`; если её нет в любом из двух списков, тесты не проходят.

Картинку без ссылки GitHub сам превращает в ссылку на файл картинки. Поэтому значки на главной всегда ведут в свой раздел.

## Пересборка и проверка

Пересобрать графику: `python3 tools/build_visuals.py` и `python3 tools/build_diagrams.py`, затем телефонные варианты рисунков — `python3 tools/gen_mobile_figures.py`. Повторить проверку на потери: `python3 tools/verify_no_loss.py`. Проверить, что исходные тексты на месте: `python3 tools/founder_text.py --check`. Запустить тесты: `python3 -m unittest discover -s tests`.

Пересобрать таблицы главной, блок экосистемы, llms.txt и JSON-LD: `python3 tools/build_ecosystem.py`; навигацию: `python3 tools/build_nav.py`; выдержки, если они есть на главной: `python3 tools/build_readme_excerpts.py`.

## Прежние значки

Две строки значков с прежних главных страниц, сохранены для истории и проверки на потери. Первая стояла до 2026-12-21:

Строка значков до 2026-12-21 (заменена шестью значками в стиле семейства вверху; сохранена здесь для истории и проверки на потери):

```text
![Статус: ранняя стадия](https://img.shields.io/badge/статус-ранняя_стадия-yellow?style=flat-square)
![Содержание на: 2 кв. 2026](https://img.shields.io/badge/содержание_на-2_кв._2026-ffa657?style=flat-square)
![Структура обновлена: 2026-12](https://img.shields.io/badge/структура_обновлена-2026--12-2ea043?style=flat-square)
![Language: EN/RU](https://img.shields.io/badge/Language-EN%2FRU-brightgreen?style=flat-square)
![Лицензия: проприетарная](https://img.shields.io/badge/лицензия-проприетарная-blue?style=flat-square)
[![Публикации и отчёты: 11 (Научный хаб)](https://img.shields.io/badge/Публикации_и_отчёты-11_(Научный_хаб)-34d399?style=flat-square)](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/blob/main/README.ru.md)
![Патентные заявки: 7 в 6 семействах, не выданы](https://img.shields.io/badge/патентные_заявки-7_в_6_семействах,_не_выданы-818CF8?style=flat-square)
[![Исследования: 14 в 8 семействах, 5 публичных](https://img.shields.io/badge/Исследования-14_в_8_семействах,_5_публичных-8957e5?style=flat-square)](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/blob/main/README.ru.md)
[![ASRP: Ecosystem](https://img.shields.io/badge/ASRP-Ecosystem-purple?style=flat-square)](https://asrp.tech)
[![Interactive Graph: asrp-graph.surge.sh](https://img.shields.io/badge/Interactive%20Graph-asrp--graph.surge.sh-blue?logo=cytoscape&style=flat-square)](https://asrp-graph.surge.sh/preview.html)
[![Поддержать нашу работу: asrp.tech/patrons](https://img.shields.io/badge/💛%20Поддержать%20нашу%20работу-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/ru/patrons)
```

Вторая стояла с 2026-12-21 по 2026-12-30; теперь главная говорит то же словами:

```text
![Статус: ранняя стадия](https://img.shields.io/badge/статус-ранняя_стадия-94A3B8?style=flat-square&labelColor=121E34)
![Актуально: компоненты 2026-Q2, репозитории 2026-12-21](https://img.shields.io/badge/актуально-компоненты_2026--Q2_%C2%B7_репозитории_2026--12--21-FBBF24?style=flat-square&labelColor=121E34)
[![Исследования: 5 открытых](https://img.shields.io/badge/исследования-5_открытых-38BDF8?style=flat-square&labelColor=121E34)](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub/blob/main/README.ru.md)
[![Патентные заявки: 7, не выданы](https://img.shields.io/badge/патентные_заявки-7%2C_не_выданы-818CF8?style=flat-square&labelColor=121E34)](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub)
[![Язык: EN / RU](https://img.shields.io/badge/язык-EN_%2F_RU-A5B4CE?style=flat-square&labelColor=121E34)](README.md)
[![Лицензия: проприетарная](https://img.shields.io/badge/лицензия-проприетарная-A5B4CE?style=flat-square&labelColor=121E34)](LICENSE)
```

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Куда дальше

Вы увидели, как устроены эти страницы. А зачем ASRP открывает свои записи всем, рассказывает последняя страница за этой дверью. **[Открытые знания для ИИ →](KNOWLEDGE_LAYER.ru.md)**

<a href="KNOWLEDGE_LAYER.ru.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/go-knowledge-layer-mobile.ru.svg"><img src="assets/sections/go-knowledge-layer.ru.svg" width="100%" alt="Открытые знания для ИИ"></picture></a>

**Ещё за этой дверью**

<a href="WHERE_THINGS_ARE.ru.md"><img src="assets/sections/mini-where-things-are.ru.svg" width="148" alt="Все открытые репозитории"></a> <a href="../graph/README.ru.md"><img src="assets/sections/mini-graph-readme.ru.svg" width="148" alt="Интерактивный граф"></a> <a href="MEMORY_FACTS.ru.md"><img src="assets/sections/mini-memory-facts.ru.svg" width="148" alt="Цифры и их источники"></a> <a href="OLD_README_LINKS.ru.md"><img src="assets/sections/mini-old-readme-links.ru.svg" width="148" alt="Старые ссылки"></a> <a href="RECOMMENDATIONS.ru.md"><img src="assets/sections/mini-recommendations.ru.svg" width="148" alt="Проверка репозиториев"></a> <a href="MONEY_ENGINE_TZ.ru.md"><img src="assets/sections/mini-money-engine-tz.ru.svg" width="148" alt="Техзадание основателя"></a> <img src="assets/sections/here-maintainers.ru.svg" width="148" alt="Для сопровождающих (вы здесь)"> <a href="KNOWLEDGE_LAYER.ru.md"><img src="assets/sections/mini-knowledge-layer.ru.svg" width="148" alt="Открытые знания для ИИ"></a>

[Все открытые репозитории](WHERE_THINGS_ARE.ru.md) · [Интерактивный граф](../graph/README.ru.md) · [Цифры и их источники](MEMORY_FACTS.ru.md) · [Старые ссылки](OLD_README_LINKS.ru.md) · [Проверка репозиториев](RECOMMENDATIONS.ru.md) · [Техзадание основателя](MONEY_ENGINE_TZ.ru.md) · **Для сопровождающих** · [Открытые знания для ИИ](KNOWLEDGE_LAYER.ru.md)

**Вернуться к двери:** [Память и хабы](sections/REPOSITORIES.ru.md)

<a href="sections/REPOSITORIES.ru.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/gate-repos-mobile.ru.svg"><img src="assets/sections/gate-repos.ru.svg" width="100%" alt="Память и хабы"></picture></a>

**Все десять дверей:** [Об ASRP](sections/COMPANY.ru.md) · [Исследования и патенты](sections/RESEARCH.ru.md) · [Медиа](sections/MEDIA_AND_JOURNAL.ru.md) · [Школа](sections/SCHOOL.ru.md) · [Экономика сознания](sections/GMS_AND_GFS.ru.md) · [Искусство, приборы, вещи](sections/ART_AND_GOODS.ru.md) · [Как мы зарабатываем](sections/HOW_ASRP_EARNS.ru.md) · [Партнёрам и меценатам](sections/PARTNERS_AND_PATRONS.ru.md) · [Технологии и ИИ](sections/TECHNOLOGY_AND_AI.ru.md) · [Память и хабы](sections/REPOSITORIES.ru.md)

[Главная страница](../README.ru.md) · [Все страницы](README.ru.md)

---

**Последнее обновление:** 2026-12-30 · [↑ Наверх](#экосистема-asrp--для-сопровождающих) · [EN](MAINTAINERS.md) · [RU](MAINTAINERS.ru.md)

**Поддержать:** если эта работа для вас ценна — [asrp.tech/ru/patrons](https://asrp.tech/ru/patrons)

<!-- page-nav:end -->
