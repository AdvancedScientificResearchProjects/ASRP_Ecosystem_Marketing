**[English](README.md) | Русский** <!-- nav:start -->

[← Экосистема ASRP](../../../README.ru.md) · [Указатель документации](../../README.ru.md) · [Хаб анализа рынков](../../MARKET_ANALYSIS.ru.md) · **Реестры данных**

<div align="center">

# Экосистема ASRP — анализ рынков: реестры данных

</div>

На этой странице описан каждый файл реестра: что такое одна строка, сколько их, ключевые столбцы, какой скрипт его пишет и как всё пересобрать. Страница для тех, кто хочет прочитать или пересобрать данные.

> Сгенерировано скриптом [`tools/build_market_pages.py`](../../../tools/build_market_pages.py) из [`data/`](./). Вручную не редактировать. Дата обращения записана в каждой строке (2026-12-07 и 2026-12-08).

**На этой странице**

- [Файлы реестров](#файлы-реестров)
- [Как пересобрать](#как-пересобрать)

<!-- nav:end -->

## Файлы реестров

Число строк посчитано при сборке страницы. Описания «одна строка — это» и «ключевые столбцы» взяты из таблицы «Реестры» на странице [методологии](../MARKET_METHODOLOGY.ru.md).

| Файл | Одна строка — это | Строк | Ключевые столбцы | Кто пишет файл |
|---|---|---|---|---|
| [`MARKET_REGISTRY.csv`](MARKET_REGISTRY.csv) | рынок | 30 | группа (вертикаль / экосистема), уровень глубины, компонент ASRP, где репозиторий его называет, опорная строка | вручную; проверяется `tools/market_data.py` |
| [`MARKET_SOURCE_CACHE.csv`](MARKET_SOURCE_CACHE.csv) | цифра или регуляторный факт | 2801 | значение, значение как напечатано, единица, период, база, охват, URL, локатор, дата источника, дата получения, дословная цитата, способ доступа, статус | `tools/market_data.py --ingest` (из локальной папки черновиков), затем скрипты слияния из неё |
| [`MARKET_COMPANY_ACCOUNTS.csv`](MARKET_COMPANY_ACCOUNTS.csv) | финансовый показатель компании из данных SEC XBRL | 1413 | те же столбцы, что в реестре цифр | скрипта в `tools/` нет; собран из данных SEC XBRL company-facts (см. методологию) |
| [`MARKET_PLAYERS.csv`](MARKET_PLAYERS.csv) | ключевой игрок на рынке | 420 | роль, называет ли его TARGET_MARKETS, один подтверждённый источником факт, цитата, статус | `tools/market_data.py --ingest`, затем скрипты слияния в локальной папке черновиков |
| [`MARKET_GAPS.csv`](MARKET_GAPS.csv) | то, что искали и не установили | 393 | что искали, что пробовали и как не удалось, результат | `tools/market_data.py --ingest`, затем скрипты слияния в локальной папке черновиков |
| [`MARKET_VIEWS.csv`](MARKET_VIEWS.csv) | подтверждённая источником позиция по рынку, которую занимает названная сторона | 175 | позиция (bull / bear / mixed), кто её занимает, нейтральное утверждение в одно предложение, дословная цитата, статус | скрипты слияния в локальной папке черновиков (не в git) |
| [`MARKET_SECONDARY_RECHECK.csv`](MARKET_SECONDARY_RECHECK.csv) | строка цифры SECONDARY, которую не удалось подтвердить в первичном источнике | 270 | что пробовали и как не удалось | скрипты слияния в локальной папке черновиков (не в git) |
| [`MARKET_REPO_CLAIMS.csv`](MARKET_REPO_CLAIMS.csv) | цифра, которую сам репозиторий приводит | 19 | файл, цитата, значение, рынок, результат проверки | вручную; проверяется `tools/market_data.py` |
| [`MARKET_SCENARIO_ASSUMPTIONS.csv`](MARKET_SCENARIO_ASSUMPTIONS.csv) | допущение, используемое сценарием | 4 | low / base / high, основание | вручную; читается `tools/market_derive.py` |
| [`MARKET_DERIVED.csv`](MARKET_DERIVED.csv) | вычисленная цифра | 129 | формула над идентификаторами реестров, входные данные, результат, статусы входных данных | `tools/market_derive.py` |
| [`MARKET_MATRIX.csv`](MARKET_MATRIX.csv) | рынок: счётчики и идентификаторы из других реестров | 30 | market_id, размер и статус опорной строки, число цифр по статусам, пробелы, игроки, события, заявления | `tools/market_matrix.py` |
| [`MARKET_VERIFICATION_LOG.csv`](MARKET_VERIFICATION_LOG.csv) | одна независимая повторная проверка строки VERIFIED или противоположной точки зрения (два раунда) | 2600 | вердикт, предпринятое действие, фактически прочитанный URL, доказательство | скрипты слияния в локальной папке черновиков (не в git) |
| [`MARKET_TRANSLATIONS_RU.csv`](MARKET_TRANSLATIONS_RU.csv) | русское представление описательной ячейки | 1828 | id, поле, текст (цитаты никогда не переводятся) | скрипты слияния в локальной папке черновиков (не в git) |
| [`MARKET_NARRATIVE.json`](MARKET_NARRATIVE.json) | рынок: абзацы «факты» и «выводы» на английском и русском | 30 | id рынка, язык (`en` / `ru`), `facts`, `implications` | вручную; проверяется `tools/market_audit.py`, читается `tools/build_market_pages.py` |

## Как пересобрать

Команды взяты из раздела «Воспроизведение» страницы [методологии](../MARKET_METHODOLOGY.ru.md#7-воспроизведение); их выполняют из корня репозитория.

```
python3 tools/market_data.py            # validate the registers
python3 tools/market_derive.py          # recompute MARKET_DERIVED.csv
python3 tools/gen_market_figures.py     # regenerate docs/assets/market/*.svg and *.png
python3 tools/build_market_pages.py     # regenerate the market pages and hub tables
python3 tools/market_matrix.py          # rebuild data/MARKET_MATRIX.csv (the cross-market evidence matrix)
python3 tools/market_audit.py           # every number in the narrative and on figures maps to a register row
python3 -m unittest discover -s tests   # includes tests/test_market.py
```

Сводная матрица `MARKET_MATRIX.csv` пересобирается отдельно: `python3 tools/market_matrix.py`.

Эта страница тоже генерируется: `python3 tools/build_market_pages.py`.

<!-- nav-footer:start -->

---

**Связанные страницы:** [Хаб анализа рынков](../../MARKET_ANALYSIS.ru.md) · [Карта папки](../README.ru.md) · [Шестнадцать выводов](../FINDINGS.ru.md) · [За пределами размера рынка](../BEYOND_MARKET_SIZE.ru.md) · [Методология](../MARKET_METHODOLOGY.ru.md) · [Дебаты по направлениям](../DIRECTION_DEBATES.ru.md) · [Сегменты продуктов](../PRODUCT_SEGMENTS.ru.md) · [Оценка стоимости и реестры](../VALUATION_RECONCILIATION.ru.md) · [Реестры данных](README.ru.md)

[↑ Наверх](#)

<!-- nav-footer:end -->
