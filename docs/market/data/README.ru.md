**[English](README.md) | Русский** <!-- nav:start -->

[Экосистема ASRP](../../../README.ru.md) → [Партнёрам и меценатам](../../sections/PARTNERS_AND_PATRONS.ru.md) → [Хаб анализа рынков](../../MARKET_ANALYSIS.ru.md) → **Реестры данных**

<div align="center">

# Экосистема ASRP — анализ рынков: реестры данных

</div>

<picture><source media="(max-width: 600px)" srcset="../../assets/sections/header-market-data-readme-mobile.ru.svg"><img src="../../assets/sections/header-market-data-readme.ru.svg" width="100%" alt="В реестре у каждого значения указаны единица измерения, период, источник и статус проверки."></picture>

*В реестре у каждого значения указаны единица измерения, период, источник и статус проверки.*

На этой странице описан каждый файл реестра: что такое одна строка, сколько их, ключевые столбцы, какой скрипт его пишет и как всё пересобрать. Страница для тех, кто хочет прочитать или пересобрать данные.

> Сгенерировано скриптом [`tools/build_market_pages.py`](../../../tools/build_market_pages.py) из [`data/`](./). Вручную не редактировать. Дата обращения записана в каждой строке (2026-12-07 и 2026-12-08).

**На этой странице**

- [Файлы реестров](#файлы-реестров)
- [Как пересобрать](#как-пересобрать)

<!-- nav:end -->

## Файлы реестров

Число строк посчитано при сборке страницы. Описания «одна строка — это» и «ключевые столбцы» взяты из раздела «Реестры» на странице [методологии](../MARKET_METHODOLOGY.ru.md).

- [`MARKET_REGISTRY.csv`](MARKET_REGISTRY.csv) · *Строк:* 30<br>*Одна строка — это:* рынок<br>*Ключевые столбцы:* группа (вертикаль / экосистема), уровень глубины, компонент ASRP, где репозиторий его называет, опорная строка<br>*Кто пишет файл:* вручную; проверяется `tools/market_data.py`
- [`MARKET_SOURCE_CACHE.csv`](MARKET_SOURCE_CACHE.csv) · *Строк:* 2801<br>*Одна строка — это:* цифра или регуляторный факт<br>*Ключевые столбцы:* значение, значение как напечатано, единица, период, база, охват, URL, локатор, дата источника, дата получения, дословная цитата, способ доступа, статус<br>*Кто пишет файл:* `tools/market_data.py --ingest` (из локальной папки черновиков), затем скрипты слияния из неё
- [`MARKET_COMPANY_ACCOUNTS.csv`](MARKET_COMPANY_ACCOUNTS.csv) · *Строк:* 1413<br>*Одна строка — это:* финансовый показатель компании из данных SEC XBRL<br>*Ключевые столбцы:* те же столбцы, что в реестре цифр<br>*Кто пишет файл:* скрипта в `tools/` нет; собран из данных SEC XBRL company-facts (см. методологию)
- [`MARKET_PLAYERS.csv`](MARKET_PLAYERS.csv) · *Строк:* 420<br>*Одна строка — это:* ключевой игрок на рынке<br>*Ключевые столбцы:* роль, называет ли его TARGET_MARKETS, один подтверждённый источником факт, цитата, статус<br>*Кто пишет файл:* `tools/market_data.py --ingest`, затем скрипты слияния в локальной папке черновиков
- [`MARKET_GAPS.csv`](MARKET_GAPS.csv) · *Строк:* 393<br>*Одна строка — это:* то, что искали и не установили<br>*Ключевые столбцы:* что искали, что пробовали и как не удалось, результат<br>*Кто пишет файл:* `tools/market_data.py --ingest`, затем скрипты слияния в локальной папке черновиков
- [`MARKET_VIEWS.csv`](MARKET_VIEWS.csv) · *Строк:* 175<br>*Одна строка — это:* подтверждённая источником позиция по рынку, которую занимает названная сторона<br>*Ключевые столбцы:* позиция (bull / bear / mixed), кто её занимает, нейтральное утверждение в одно предложение, дословная цитата, статус<br>*Кто пишет файл:* скрипты слияния в локальной папке черновиков (не в git)
- [`MARKET_SECONDARY_RECHECK.csv`](MARKET_SECONDARY_RECHECK.csv) · *Строк:* 270<br>*Одна строка — это:* строка цифры SECONDARY, которую не удалось подтвердить в первичном источнике<br>*Ключевые столбцы:* что пробовали и как не удалось<br>*Кто пишет файл:* скрипты слияния в локальной папке черновиков (не в git)
- [`MARKET_REPO_CLAIMS.csv`](MARKET_REPO_CLAIMS.csv) · *Строк:* 19<br>*Одна строка — это:* цифра, которую сам репозиторий приводит<br>*Ключевые столбцы:* файл, цитата, значение, рынок, результат проверки<br>*Кто пишет файл:* вручную; проверяется `tools/market_data.py`
- [`MARKET_SCENARIO_ASSUMPTIONS.csv`](MARKET_SCENARIO_ASSUMPTIONS.csv) · *Строк:* 4<br>*Одна строка — это:* допущение, используемое сценарием<br>*Ключевые столбцы:* low / base / high, основание<br>*Кто пишет файл:* вручную; читается `tools/market_derive.py`
- [`MARKET_DERIVED.csv`](MARKET_DERIVED.csv) · *Строк:* 129<br>*Одна строка — это:* вычисленная цифра<br>*Ключевые столбцы:* формула над идентификаторами реестров, входные данные, результат, статусы входных данных<br>*Кто пишет файл:* `tools/market_derive.py`
- [`MARKET_MATRIX.csv`](MARKET_MATRIX.csv) · *Строк:* 30<br>*Одна строка — это:* рынок: счётчики и идентификаторы из других реестров<br>*Ключевые столбцы:* market_id, размер и статус опорной строки, число цифр по статусам, пробелы, игроки, события, заявления<br>*Кто пишет файл:* `tools/market_matrix.py`
- [`MARKET_VERIFICATION_LOG.csv`](MARKET_VERIFICATION_LOG.csv) · *Строк:* 2600<br>*Одна строка — это:* одна независимая повторная проверка строки VERIFIED или противоположной точки зрения (два раунда)<br>*Ключевые столбцы:* вердикт, предпринятое действие, фактически прочитанный URL, доказательство<br>*Кто пишет файл:* скрипты слияния в локальной папке черновиков (не в git)
- [`MARKET_TRANSLATIONS_RU.csv`](MARKET_TRANSLATIONS_RU.csv) · *Строк:* 4645<br>*Одна строка — это:* русское представление описательной ячейки<br>*Ключевые столбцы:* id, поле, текст (цитаты никогда не переводятся)<br>*Кто пишет файл:* скрипты слияния в локальной папке черновиков (не в git)
- [`MARKET_NARRATIVE.json`](MARKET_NARRATIVE.json) · *Строк:* 30<br>*Одна строка — это:* рынок: абзацы «факты» и «выводы» на английском и русском<br>*Ключевые столбцы:* id рынка, язык (`en` / `ru`), `facts`, `implications`<br>*Кто пишет файл:* вручную; проверяется `tools/market_audit.py`, читается `tools/build_market_pages.py`

## Как пересобрать

Команды взяты из раздела «Воспроизведение» страницы [методологии](../MARKET_METHODOLOGY.ru.md#7-воспроизведение); их выполняют из корня репозитория.

```
# validate the registers
python3 tools/market_data.py
# recompute MARKET_DERIVED.csv
python3 tools/market_derive.py
# regenerate docs/assets/market/*.svg
#   and *.png
python3 tools/gen_market_figures.py
# мобильные версии рисунков
#   (те же данные)
python3 tools/gen_mobile_figures.py
# regenerate the market pages and hub
#   tables
python3 tools/build_market_pages.py
# rebuild data/MARKET_MATRIX.csv (the
#   cross-market evidence matrix)
python3 tools/market_matrix.py
# разметка <picture> на страницах
python3 tools/mobile_pictures.py
# every number in the narrative and on
#   figures maps to a register row
python3 tools/market_audit.py
# проверка ширины на телефоне,
#   docs/qa/mobile_audit.md
python3 tools/mobile_audit.py
# includes tests/test_market.py
python3 -m unittest discover -s tests
```

Эта страница тоже генерируется: `python3 tools/build_market_pages.py`.

<!-- nav-footer:start -->

---

**Связанные страницы:** [Хаб анализа рынков](../../MARKET_ANALYSIS.ru.md) · [Карта папки](../README.ru.md) · [Шестнадцать выводов](../FINDINGS.ru.md) · [За пределами размера рынка](../BEYOND_MARKET_SIZE.ru.md) · [Методология](../MARKET_METHODOLOGY.ru.md) · [Дебаты по направлениям](../DIRECTION_DEBATES.ru.md) · [Сегменты продуктов](../PRODUCT_SEGMENTS.ru.md) · [Оценка стоимости и реестры](../VALUATION_RECONCILIATION.ru.md) · [Реестры данных](README.ru.md)

[↑ Наверх](#)

**Последнее обновление:** 2026-12-30 · [EN](README.md) · [RU](README.ru.md)

**Поддержать:** если эта работа для вас ценна — [asrp.tech/ru/patrons](https://asrp.tech/ru/patrons)

<!-- nav-footer:end -->
