**[English](CLAIM_CHECKS_AND_SCENARIOS.md) | Русский**

[← Экосистема ASRP](../../README.ru.md) · [Указатель документации](../README.ru.md) · [Хаб анализа рынков](../MARKET_ANALYSIS.ru.md)

<div align="center">

# Экосистема ASRP — анализ рынков: проверка заявлений и сценарии

</div>

> Сгенерировано скриптом [`tools/build_market_pages.py`](../../tools/build_market_pages.py) из [`data/`](data/). Вручную не редактировать. Дата обращения для каждой строки: 2026-12-07.

## Заявления репозитория, использованные как вводные

Это заявления проекта, не рыночные данные. Они получают идентификатор `C…`, чтобы скрипт мог сопоставить их со строками реестра.

| id | Файл | Заявление | Статус в репозитории |
|---|---|---|---|
| C01 | `docs/PATHS_TO_MONEY_PRODUCTS.md` | Global art market turnover ≈ $600 B / year | NOT VERIFIED (per the page's own evidence table) |
| C02 | `docs/VALUATION.md` | Global sleep economy: $400–600B (pillows, bedding, devices, pharma, food, services) | presented as sourced |
| C03 | `docs/VALUATION.md` | NFT market: peaked at $25B (2021), now ~$10B | presented as sourced |
| C04 | `docs/VALUATION.md` | NFT market: peaked at $25B (2021), now ~$10B | presented as sourced |
| C05 | `docs/VALUATION.md` | Lucid-dreaming research interest grows 5.6%/yr (Pepe, University of Leuven, cited in the 2023 paper) | presented as sourced |
| C06 | `docs/VALUATION.md` | Cocoa stock rose ~90% after the Banchenko-Market article (cocoa → lucid-dreaming induction link) | presented as sourced |
| C07 | `docs/VALUATION.md` | Base goal $50–250K — Kickstarter-class campaign as planned | model |
| C08 | `docs/valuation/data/store_model.json` | chocolate_19ch_80g: unit_price_usd 54.0, unit_price_eur 50.0 (80 g bar) | owner-stated |
| C09 | `docs/valuation/data/store_model.json` | daat_crystal: unit_price_usd 3500.0 | owner-stated |
| C10 | `docs/valuation/data/banchenko_market.json` | sleep_comfort_retail: tam_usd_b [30, 100] | judgement |
| C11 | `docs/valuation/data/banchenko_market.json` | sleep_comfort_retail: asrp_pct [0.01, 0.1] | judgement |
| C12 | `docs/valuation/data/banchenko_market.json` | nft_token_sales: tam_usd_m [500, 25000] | judgement |
| C13 | `docs/valuation/data/banchenko_market.json` | nft_token_sales: asrp_pct [0.01, 0.5] | judgement |
| C14 | `docs/VALUATION.md` | Media: ads + affiliate (ASRP.media, YouTube, TikTok) — base year $10–50K | model |
| C15 | `docs/VALUATION.md` | Education: Arcanum12th courses & certification — base year $20–100K | model |
| C16 | `docs/valuation/data/store_model.json` | scenarios: conservative 61440, base 190800, upside 595200 (total_usd_yr1) | model |
| C17 | `docs/PATHS_TO_MONEY_RESEARCH.md` | Boeing-class DoD reverse-engineering spend is tracked to ~$40 M / year on single technology lines | NOT VERIFIED (per the page's own evidence table) |
| C18 | `docs/valuation/data/banchenko_market.json` | lucid_dreaming_education: tam_usd_m [100, 500] | judgement |
| C19 | `docs/VALUATION.md` | NFT publication-token sales — base $5–20K | model |

## Проверка заявлений

Каждая строка сопоставляет заявление репозитория с цифрой из источника. Расхождения показаны, существующие документы не переписаны.

| id | Рынок | Показатель | Результат | Формула | Вводные | Примечание |
|---|---|---|---|---|---|---|
| D28 | Велнес-носимые устройства и кристаллы | Заявленная цена DAAT Crystal, кратность к цене Oura Ring 5 | **8.77 x** | `C09 / R5-032` | C09=3500; R5-032=399 | Только ценовое позиционирование; продукты не эквивалентны. |
| D30 | Оборонные НИОКР | «~$40 млн в год на одну технологическую линию» из репозитория к полному документированному финансированию AAWSAP | **1.82 x** | `C17 / (R6-005 + R6-006)` | C17=40; R6-005=10; R6-006=12 | Публичного источника цифры $40 млн не найдено; единственная документированная программа такого рода получила за всё время меньше, чем заявлено за год. |
| D44 | Арт-рынок | Цифра арт-рынка из репозитория, кратность к мировым продажам 2025 по Art Basel & UBS | **10.1 x** | `C01 / R8-001` | C01=600; R8-001=59.6 | docs/PATHS_TO_MONEY_PRODUCTS.md завышает рынок примерно в десять раз. |
| D50 | Экономика сна и осознанные сновидения | Диапазон «экономики сна» из репозитория к единственной найденной цифре с опубликованной методикой (сегмент GWI) | **3.33 x** | `C02.lo / R8-034` | C02.lo=400; R8-034=120.3 | Нижняя граница диапазона из репозитория к сегменту GWI. Цифра Statista $585 млрд есть только из вторых рук (SECONDARY). |
| D54 | NFT, токенизированные активы и выпуск токенов | «Сейчас ~$10 млрд» из репозитория к объёму продаж 2025 | **1.78 x** | `C04 / R9-005` | C04=10; R9-005=5.63 | Заявление примерно в 1,8 раза выше цифры 2025 года; оно близко к значениям 2024 года. |
| D59 | Электронная коммерция и краудфандинг | Базовый сценарий магазина из репозитория, кратность к среднему GMS активного продавца Etsy | **89.7 x** | `C16 / (R9-043 * 1e6 / (R9-047 * 1e6))` | C16=190800; R9-043=11916.9; R9-047=5.6 | Базовый сценарий первого года предполагает продажи примерно в 90 раз выше среднего активного продавца Etsy. |
| D60 | Электронная коммерция и краудфандинг | Сбор Oura на Kickstarter (2015), кратность к верхней границе базовой цели из репозитория | **2.60 x** | `R9-055 / C07.hi` | R9-055=650000; C07.hi=250000 | Один успешный пример, не распределение; статистику Kickstarter по категориям открыть не удалось. |
| S09 | Премиальный шоколад и какао | Заявленная цена шоколада за 100 г к цене To'ak Signature за 100 г | **0.61 x** | `(C08 / 80 * 100) / (R4-108 / 50 * 100)` | C08=54; R4-108=55 | Заявленная плитка EUR 50 / 80 г дешевле самого дорогого найденного коллекционного шоколада и намного дороже обычных премиальных плиток. |

## Сценарии (не факты)

В каждой строке есть хотя бы одно допущение (`A…`) или модельная вводная репозитория (`C…`). Результат — иллюстрация масштаба, не прогноз.

| id | Рынок | Показатель | Результат | Формула | Вводные | Примечание |
|---|---|---|---|---|---|---|
| S01 | Научное издательство | Выручка ASRP.science от APC по среднему OpenAPC при низком / базовом / высоком числе статей | **21,080 … 105,398 … 421,592 EUR per year** | `[A01.lo * R7-070 / R7-069, A01.base * R7-070 / R7-069, A01.hi * R7-070 / R7-069]` | A01.lo=10; R7-070=6.30452e+08; R7-069=299082; A01.base=50; A01.hi=200 | Верхняя граница по цене: средний APC платят индексируемым журналам; у неиндексируемого журнала ценовая сила не подтверждена. |
| S02 | Онлайн-образование | Выручка Arcanum12th от подписки при выручке Gaia на подписчика, низкое / базовое / высокое число участников | **54,817 … 219,269 … 1,096,346 USD per year** | `[A02.lo * R7-036 * 1e6 / R7-037, A02.base * R7-036 * 1e6 / R7-037, A02.hi * R7-036 * 1e6 / R7-037]` | A02.lo=500; R7-036=99; R7-037=903000; A02.base=2000; A02.hi=10000 | Gaia — ближайший публичный аналог; число участников — допущение. |
| S03 | Цифровые медиа и реклама | Партнёрская комиссия по ставке Amazon Associates для книг при низком / базовом / высоком объёме продаж | **450 … 4,500 … 22,500 USD per year** | `[A03.lo * R7-006 / 100, A03.base * R7-006 / 100, A03.hi * R7-006 / 100]` | A03.lo=10000; R7-006=4.5; A03.base=100000; A03.hi=500000 | Ставка — из официальной таблицы; объём приведённых продаж — допущение. |
| S04 | Экономика сна и осознанные сновидения | «Достижимый для ASRP» срез ритейла сна из репозитория, пересчёт по его же вводным (мин × мин, макс × макс) | **3,000,000 … 100,000,000 USD per year** | `[C10.lo * 1e9 * C11.lo / 100, C10.hi * 1e9 * C11.hi / 100]` | C10.lo=30; C11.lo=0.01; C10.hi=100; C11.hi=0.1 | Арифметика по JSON самого репозитория. Сравните с базовой строкой выручки медиа + партнёрки ($10–50 тыс.): расхождение на два–три порядка. |
| S05 | Экономика сна и осознанные сновидения | Те же проценты «достижимости», применённые к диапазону из источников (сегмент GWI … Mordor, средства для сна) | **4,910,000 … 120,300,000 USD per year** | `[R8-037 * 1e9 * C11.lo / 100, R8-034 * 1e9 * C11.hi / 100]` | R8-037=49.1; C11.lo=0.01; R8-034=120.3; C11.hi=0.1 | Проценты — суждение репозитория, не данные; показано лишь, чтобы раскрыть подразумеваемый масштаб. |
| S06 | NFT, токенизированные активы и выпуск токенов | Проценты «достижимости» NFT из репозитория, применённые к объёму продаж NFT за 2025 | **563,000 … 28,150,000 USD per year** | `[R9-005 * 1e9 * C13.lo / 100, R9-005 * 1e9 * C13.hi / 100]` | R9-005=5.63; C13.lo=0.01; C13.hi=0.5 | Объём продаж — стоимость сделок (аналог GMV), не выручка площадок; при комиссии OpenSea 1% пул выручки в сто раз меньше. |
| S07 | NFT, токенизированные активы и выпуск токенов | Пул комиссий площадок, следующий из объёма продаж NFT за 2025 при комиссии OpenSea | **56,300,000 USD per year** | `R9-005 * 1e9 * R9-013 / 100` | R9-005=5.63; R9-013=1 | Иллюстрация: текущая комиссия одной площадки применена к объёму всего рынка. |
| S08 | Электронная коммерция и краудфандинг | Чистые поступления по базовой цели краудфандинга из репозитория после комиссии Kickstarter | **47,500 … 237,500 USD** | `[C07.lo * (1 - R9-052 / 100), C07.hi * (1 - R9-052 / 100)]` | C07.lo=50000; R9-052=5; C07.hi=250000 | До комиссии за платежи, производства, доставки и налогов. Строка комиссии — SECONDARY. |

## Допущения сценариев

| id | Сценарий | Параметр | Низкое | Базовое | Высокое | Единица | Основание |
|---|---|---|---|---|---|---|---|
| A01 | ASRP.science APC revenue | paid articles per year | 10 | 50 | 200 | articles per year | ASSUMPTION — no paid article is evidenced in the repository |
| A02 | Arcanum12th subscription revenue | paying members | 500 | 2000 | 10000 | members | ASSUMPTION — paid enrolment count is not located (money_engine_financial_edges.json F003) |
| A03 | Affiliate revenue | partner sales driven by ASRP links per year | 10000 | 100000 | 500000 | USD per year | ASSUMPTION — no affiliate sales record in the repository |
| A04 | ASRPshop | active storefronts equivalent | 1 | 1 | 1 | sellers | ASSUMPTION — one seller compared with the average active seller |

## Компании из TARGET_MARKETS: текущее состояние

| Компания | Рынок | Факт с источником | Статус |
|---|---|---|---|
| UPSIDE Foods | Клеточное мясо и клеточное питание | First FDA pre-market consultation completed 16 Nov 2022 (FDA page does not name the firm); repeated layoffs in 2024; litigating state bans. ([источник](https://www.fda.gov/food/food-ingredients-packaging/human-food-made-cultured-animal-cells)) | **VERIFIED** |
| GOOD Meat (Eat Just) | Клеточное мясо и клеточное питание | One of three companies with consistently sustained sales in 2025; FDA consultation file 000001 response letter dated 2023-03-20. ([источник](https://gfi.org/wp-content/uploads/2026/04/GFI-2026-State-of-the-Industry-report-Cultivated-meat-seafood-and-ingredients.pdf)) | **VERIFIED** |
| BlueNalu | Клеточное мясо и клеточное питание | Raised $11M in 2025; accepted into the UK FSA regulatory sandbox; no product on sale. ([источник](https://gfi.org/wp-content/uploads/2026/04/GFI-2026-State-of-the-Industry-report-Cultivated-meat-seafood-and-ingredients.pdf)) | **VERIFIED** |
| Mosa Meat | Клеточное мясо и клеточное питание | Raised $17.6M in 2025 with Invest-NL participating. ([источник](https://gfi.org/wp-content/uploads/2026/04/GFI-2026-State-of-the-Industry-report-Cultivated-meat-seafood-and-ingredients.pdf)) | **VERIFIED** |
| Aleph Farms | Клеточное мясо и клеточное питание | Largest 2025 round ($29M); approval application pending in Thailand. ([источник](https://gfi.org/wp-content/uploads/2026/04/GFI-2026-State-of-the-Industry-report-Cultivated-meat-seafood-and-ingredients.pdf)) | **VERIFIED** |
| Meatly | Клеточное мясо и клеточное питание | UK clearance for cultivated chicken for pet food (July 2024); first retail sale 7 Feb 2025. ([источник](https://meatly.pet/meatly-approval/)) | **VERIFIED** |
| MIRAI Foods AG | Клеточное мясо и клеточное питание | Current status not established: miraifoods.com redirects to miraiint.com; no 2025-2026 news found. ([источник](https://en.wikipedia.org/wiki/Mirai_Foods)) | **UNKNOWN** |
| Syngenta Group | Агрохолдинги: семена, защита растений, биостимуляторы | $28.4B group sales in 2025; biologicals (incl. biostimulants) growing double-digit. ([источник](https://www.syngentagroup.com/sites/default/files/2026-03/260331-Syngenta-Group-FYR-Q4-EN_1e822b2f.pdf)) | **VERIFIED** |
| Bayer Crop Science | Агрохолдинги: семена, защита растений, биостимуляторы | EUR 21.6B division sales in 2025, the largest of the named targets. ([источник](https://www.chemeurope.com/en/news/1188215/)) | **SECONDARY** |
| Corteva Agriscience | Агрохолдинги: семена, защита растений, биостимуляторы | Announced on 1 Oct 2025 its intent to separate Seed and Crop Protection into two companies. ([источник](https://www.sec.gov/Archives/edgar/data/1755672/000175567226000004/ctva-20251231.htm)) | **SECONDARY** |
| Limagrain | Агрохолдинги: семена, защита растений, биостимуляторы | Farmer-owned cooperative; calls itself the 4th largest seed company in the world. 'Seed-fund supplier' in TARGET_MARKETS has no basis on the company site. ([источник](https://www.limagrain.com/en/news/key-figures-for-limagrain-s-2024-2025-financial-year-and-our-businesses)) | **VERIFIED** |
| AeroFarms | Вертикальные фермы | Filed Chapter 11 in 2023; Danville farm sold to AF NewCo (existing investors); Newark site turned into R&D. ([источник](https://agfundernews.com/aerofarms-emerges-from-ch-11-as-its-virginia-based-indoor-farm-nears-profitability)) | **SECONDARY** |
| Monterey Mushrooms | Грибы и микопротеин | Describes itself as 'a leading mushroom grower in North America'; 'vertical mushroom leader' is not the company's wording. ([источник](https://www.montereymushrooms.com/about-monterey-mushrooms)) | **VERIFIED** |
| Promyc (Naplasol, VEOS Group; ex-Mycorena) | Грибы и микопротеин | Mycorena went bankrupt in 2024 and was acquired by Naplasol (VEOS Group); Promyc is now made in Bree, Belgium. TARGET_MARKETS calls this a 'reorganisation'. ([источник](https://vegconomist.com/company-news/mycorena-acquired-by-naplasol-member-veos-group/)) | **SECONDARY** |
| MycoTechnology | Грибы и микопротеин | Current status not checked against a source in this work. | **UNKNOWN** |
| Cyanotech Corporation | Биореакторы: спирулина, хлорелла, микроводоросли | Operating in Hawaii; proposed a 400-for-1 reverse split in a Schedule 13E-3 going-private transaction (Jan 2026) and filed Form 15 on 2026-02-13, so it no longer files 10-K/10-Q with the SEC. ([источник](https://www.sec.gov/Archives/edgar/data/768408/000094787126000021/ss5794632_sc13e3.htm)) | **VERIFIED** |
| AlgaTechnologies (Algatech), Kibbutz Ketura, Israel | Биореакторы: спирулина, хлорелла, микроводоросли | Owned by Solabia Group since May 2019 (80% stake per Globes; 20% remainder not identified in the page text) - repository entry as an independent target is outdated; Algatech sells the AstaPure astaxanthin brand and microalgae ingredients. ([источник](https://en.globes.co.il/en/article-1001286782)) | **VERIFIED** |
| DIC Corporation / Earthrise Nutritionals, LLC | Биореакторы: спирулина, хлорелла, микроводоросли | Earthrise has been a wholly owned subsidiary of DIC since 2005; DIC says the DIC Group is the world's largest spirulina producer and that Earthrise operates the world's largest spirulina farm (company claim, no independent confirmation found). ([источник](https://www.earthrise.com/history)) | **VERIFIED** |
| Chr. Hansen (now Novonesis) | Пробиотики | Chr. Hansen no longer exists as an independent company: it combined with Novozymes into Novonesis (merger completed 29 Jan 2024 per search excerpt); chr-hansen.com sits behind a Cloudflare challenge (HTTP 403 to curl). ([источник](https://novonesis.com/en/news/combination-of-novozymes-and-chr-hansen-now-successfully-completed)) | **VERIFIED** |
| Danone | Пробиотики | Operates Activia and Actimel (Essential Dairy & Plant-Based); FY2025 sales EUR 27,283m. Activia (Bio) cited as growth driver in Japan. ([источник](https://www.danone.com/content/dam/corp/global/danonecom/investors/en-all-publications/2026/pressreleases/danonepr200226.pdf)) | **VERIFIED** |
| Nestlé Health Science | Пробиотики | NHS is being integrated into a single Nutrition business; NHS CEO leaving executive board 28 Feb 2026 (per press). ([источник](https://www.nestle.com/media/pressreleases/allpressreleases/full-year-results-2025)) | **VERIFIED** |
| Nestlé Health Science | БАД и нутриентные ингредиенты | Same as probiotics row: segment folded into integrated Nutrition business; Orgain and Pure Encapsulations cited as strong performers. ([источник](https://www.foodingredientsfirst.com/news/nestle-infant-formula-recall-results.html)) | **SECONDARY** |
| Abbott Laboratories (Nutrition) | БАД и нутриентные ингредиенты | Nutrition is one of four segments; FY2025 Nutrition net sales USD 8,451 m, approx flat vs 2024. ([источник](https://abbott.mediaroom.com/2026-01-22-Abbott-Reports-Fourth-Quarter-and-Full-Year-2025-Results-Issues-2026-Financial-Outlook)) | **VERIFIED** |
| dsm-firmenich | БАД и нутриентные ингредиенты | HNC segment net sales EUR 2,102 m in 2025; Animal Nutrition & Health being divested (discontinued ops). ([источник](https://annualreport.dsm-firmenich.com/2025/financial-statements/consolidated-financial-statements/notes/segment-information.html)) | **VERIFIED** |
| BASF Nutrition & Health | БАД и нутриентные ингредиенты | A division inside BASF's Nutrition & Care segment (not a standalone segment); sales to third parties EUR 1,744 m in 2025, -11.8%. ([источник](https://report.basf.com/2025/en/combined-managements-report/basf-groups-business-year/segments/nutrition-care.html)) | **VERIFIED** |
| Danone (Actimel/Activia) | Функциональные напитки для ЖКТ | Listed on danone.com as Essential Dairy & Plant-Based brands: Actimel, Activia. ([источник](https://www.danone.com/newsroom/press-releases/full-year-results-2025.html)) | **VERIFIED** |
| Glanbia Performance Nutrition | Спортивное питание | Glanbia's Performance Nutrition segment is still operating and reports FY2025 revenue and a margin cut by record whey costs; it sold non-core brands SlimFast and Body & Fit. ([источник](https://www.investegate.co.uk/announcement/rns/glanbia-cdi---glb/glanbia-full-year-2025-results/9445349)) | **VERIFIED** |
| Abbott Laboratories (Nutrition) | Спортивное питание | Abbott Nutrition is a large, mostly paediatric and adult medical/consumer nutrition business, shrinking in Q4 2025; it is not a sports-nutrition specialist. ([источник](https://abbott.mediaroom.com/2026-01-22-Abbott-Reports-Fourth-Quarter-and-Full-Year-2025-Results-Issues-2026-Financial-Outlook)) | **SECONDARY** |
| dsm-firmenich (Health, Nutrition & Care) | Спортивное питание | dsm-firmenich remains an ingredient supplier; HNC contains dietary supplements and early life nutrition; Animal Nutrition & Health is being divested (reported by search summary). ([источник](https://annualreport.dsm-firmenich.com/2025/financial-statements/consolidated-financial-statements/notes/net-sales-and-costs.html)) | **VERIFIED** |
| Cortical Labs | Нейротехнологии, нейроинтерфейсы и биогибридные вычисления | Operating; sells CL1 biological computer and Cortical Cloud access; took investment from Gobi Partners in March 2026 (amount not stated). ([источник](https://www.gobi.vc/news/gobi-partners-backs-cortical-labs-to-advance-thenext-frontier-of-biological-intelligence)) | **VERIFIED** |
| Koniku | Нейротехнологии, нейроинтерфейсы и биогибридные вычисления | Operating website selling "Biological Processing Units"; first product is a smell processor using living neurons on silicon; site states it does not ship human cells. ([источник](https://www.koniku.com)) | **VERIFIED** |
| Neurable | Нейротехнологии, нейроинтерфейсы и биогибридные вычисления | Operating; sells Neurable One EEG headphones ($499) and licenses Neurable AI; raised $35M Series A in Dec 2025 (press). ([источник](https://www.neurable.com)) | **VERIFIED** |
| Paradromics | Нейротехнологии, нейроинтерфейсы и биогибридные вычисления | FDA IDE granted Nov 2025 for Connect-One study of Connexus fully implantable BCI; first human implantation reported in 2026. ([источник](https://www.massdevice.com/paradromics-fda-green-light-bci-study/)) | **SECONDARY** |
| DARPA | Оборонные НИОКР | Programme owner of BETR; repository claims DARPA BAA portal access is 'already active' (not evidenced). ([источник](https://www.darpa.mil/research/programs/bioelectronics-for-tissue-regeneration)) | **SECONDARY** |
| Boeing | Оборонные НИОКР | Repository names Boeing as a 'DoD reverse-engineering spend' engagement track; no source found. | **UNKNOWN** |
| Gaia | Онлайн-образование | Listed conscious-media streaming company; FY2025 revenue $99.0m, 903,000 members. ([источник](https://www.boardroomalpha.com/sec/gaia-8-k-2026-03-02-0001193125-26-085353/gaia-ex99_1.htm)) | **VERIFIED** |

## Заявления репозитория: опровергнуто или не подтверждено

| id | Рынок | Что проверялось | Итог | Пояснение |
|---|---|---|---|---|
| R1-G10 | Грибы и микопротеин | TARGET_MARKETS: Promyc 'rebranded after 2024 reorganisation' | **CONTRADICTED** | It was a bankruptcy followed by acquisition by Naplasol (VEOS Group), not a reorganisation. |
| R1-G11 | Клеточное мясо и клеточное питание | TARGET_MARKETS: UPSIDE Foods 'FDA-cleared' | **UNCONFIRMED** | FDA completed a pre-market consultation; the agency does not use 'cleared'. USDA grant of inspection not checked. |
| R2-G03 | Биореакторы: спирулина, хлорелла, микроводоросли | Independent confirmation that Earthrise operates the world's largest spirulina farm | **UNCONFIRMED** | Repository claim rests on company self-description only. The earthrise.com pages carry no clear publication date in extracted text. |
| R2-G24 | Препараты плазмы крови и гемостаз | Repository claim: Cortical Labs "active negotiations" via Blood Plasma Study | **UNCONFIRMED** | TARGET_MARKETS.md already labels it NOT VERIFIED; this agent found nothing to change that. |
| R2-G25 | Биореакторы: спирулина, хлорелла, микроводоросли | Repository claim: AlgaTech listed as independent target | **CONTRADICTED** | Algatech is Solabia-owned (since 2019); outreach would go to the Solabia group. Source: https://en.globes.co.il/en/article-1001286782 |
| R3-G07 | Пробиотики | IPA 2024 global supplements figure (USD 9.3 bn) as printed | **UNCONFIRMED** | NutraIngredients 2024 article gives 9.4 bn for 2023; 2026 article gives US 2.6 bn/APAC 3.7 bn; 9.3 bn total not found on page text |
| R3-G15 | Функциональные напитки для ЖКТ | FDA statement that a drink 'for ulcers/IBD' is a drug claim | **UNCONFIRMED** | FDA page gives general rule (only a drug can claim to treat disease; same line for foods) but no ulcer/IBD example opened; 21 CFR 101.93 not opened |
| R3-G19 | Фарма и биопроизводство | Repo claim: scar-resorption ointments / oncology adjunct / process optimisation as feasible ASRP entries | **UNCONFIRMED** | TARGET_MARKETS.md itself says each requires case-by-case IRB/regulatory design. |
| R3-G20 | Пробиотики | Repo claim: Chr. Hansen website responds 000 | **CONTRADICTED** | Minor: the site exists behind Cloudflare; but the company has merged into Novonesis. |
| R3-G21 | Функциональные напитки для ЖКТ | Repo claim: initial partner overlap with Nestlé Health Science and Danone for gut-healing beverages | **UNCONFIRMED** | Both companies exist and sell relevant products (Danone Actimel/Activia confirmed); NHS is being merged into Nutrition. |
| R4-G01 | Премиальный шоколад и какао | REPO CLAIM docs/VALUATION.md line 330: 'Cocoa stock rose ~90% after the Banchenko-Market article (cocoa -> lucid-dreaming induction link)' | **UNCONFIRMED** | 'Cocoa stock' is undefined (price? a listed stock?). Primary sources attribute the 2023-24 price rise to production shortfalls (weather in West Africa, disease, aged trees) and demand (grindings, seasonal); none mentions the article or lucid dreaming. The price changes between any pair of months must be computed from the monthly rows; no article publication… |
| R4-G02 | Спортивное питание | REPO CLAIM: marketing of 'improved protein absorption, accelerated recovery' | **UNCONFIRMED** | No authorised EU health claim on protein absorption or recovery found in the original 2012 annex; later amendments and EFSA opinions not checked. FDA allows structure/function claims with notification within 30 days and disclaimer (figures file). |
| R4-G15 | Персонализированное питание | REPO/brief lead: Nestlé's Persona shutdown | **UNCONFIRMED** | Found 2019 acquisition by Nestlé and a 2024 article on Bayer closing Care/of; nothing on Persona shutdown. |
| R5-G01 | Нейротехнологии, нейроинтерфейсы и биогибридные вычисления | Repo claim: Cortical Labs "active negotiations" | **UNCONFIRMED** | TARGET_MARKETS itself flags NOT VERIFIED. |
| R5-G02 | Нейротехнологии, нейроинтерфейсы и биогибридные вычисления | Repo claim: Koniku "biohybrid neural-silicon systems" | **UNCONFIRMED** | Page says living neurons on silicon as processors (smell processor); "Does Not Ship Human Cells or Neurons"; site says new website coming soon. Partly consistent; not "gut-brain axis". |
| R6-G01 | Оборонные НИОКР | Repo claim: 'Boeing-class DoD reverse-engineering spend ~$40M/year on single technology lines (per congressional disclosure patterns); subcontractor can target ~$2M/year' | **UNCONFIRMED** | No public budget line or congressional disclosure for 'UAP reverse engineering' found. Documented AAWSAP money: $10M (FY08) and $12M (FY10) [R6-005, R6-006]; the $22M total is the press figure (sum not stated in the briefing). |
| R6-G02 | Оборонные НИОКР | Premise check: existence of UAP reverse-engineering programs to be funded | **CONTRADICTED** | Secondary only: AARO says it found no evidence of reverse-engineered technology and that described programs do not exist (see player row for AARO). Statutory/budget classification statement about AARO funding not found. |
| R6-G03 | Оборонные НИОКР | Repo claim: DARPA BAA proposal-portal access 'already active' | **UNCONFIRMED** | BETR itself was a 2019 solicitation; BAA process for an ASRP-type applicant not evidenced. |
| R6-G10 | Заживление ран (военное и гражданское) | Repo claim: military wound-healing entry via DARPA BAA | **UNCONFIRMED** | BETR solicitation of 2019 found; no current open DARPA wound-healing BAA verified. CDMRP Military Burn line $10.0M FY2026 is a separate congressionally directed programme. |
| R7-G22 | — | Repository claim check: docs/TARGET_MARKETS.md | **UNCONFIRMED** | Player list built from brief leads instead. |
| R7-G23 | — | Repository claim check: ASRP stated price streams (courses $9-499, subs $5-50/mo, certs $29-99) | **UNCONFIRMED** | No ASRP source quoted. |
| R8-G01 | Экономика сна и осознанные сновидения | REPO CLAIM (i) "Global sleep economy: $400-600B" (docs/VALUATION.md line 327) | **UNCONFIRMED** | $585B (Statista, 2024, via Sleep Foundation) sits inside $400-600B but is SECONDARY, paywalled method, and covers a far broader definition than GWI measured sleep spending ($120.3B). No primary source gives $400-600B. Repository lists "pillows, bedding, devices, pharma, food, services" - no source for that scope. |
| R8-G02 | Экономика сна и осознанные сновидения | REPO CLAIM (ii) "Lucid-dreaming research interest grows 5.6%/yr (Pepe, University of Leuven, cited in the 2023 paper)" | **UNCONFIRMED** | Origin located (SECONDARY): 5.60 is annual growth of Scopus document counts 1966-2019 (306 articles), i.e. publication output, not "interest", and 1966-2019 average. The repository phrase "cited in the 2023 paper" could not be checked. Own PubMed count series (rows) shows counts 11 (2019), 29 (2020), 23 (2025): not a smooth 5.6%. |
| R8-G03 | Экономика сна и осознанные сновидения | REPO CLAIM (iii) "MIT/Harvard/Montreal essay: marketers targeting dreams; TDI test 5/18 subjects dreamed the product" | **CONTRADICTED** | Part 1 confirmed: Aeon essay says "Advertisers have begun invading our sleep" and cites AMA New York 2021 study "of more than 400 marketers ... 77 per cent of them aim to deploy dream-tech for advertising in the next three years". Part 2 CONTRADICTED as stated: the essay (full text) contains no 5/18 result and no experiment results at all. The 5-of-18 figur… |
| R8-G04 | Арт-рынок | REPO CLAIM "Global art market turnover ~ $600 B / year" (docs/PATHS_TO_MONEY_PRODUCTS.md) | **CONTRADICTED** | Art Basel & UBS Art Market Report 2026: "Total sales rose 4% year-on-year to an estimated $59.6 billion" in 2025 - one tenth of the repository value. No Arts Economics edition gives ~$600B; likely a decimal error. $600B-scale figures are the whole luxury/collectables or other scopes, not found in source. |
| R9-G01 | NFT, токенизированные активы и выпуск токенов | REPO CLAIM docs/VALUATION.md: "NFT market: peaked at $25B (2021), now ~$10B" | **CONTRADICTED** | Mixed. "$25B 2021" is supported only by DappRadar organic trading volume ($25.1B, R9-006), a trading-volume definition; CryptoSlam sales volume shows 2021 $15.7B and a 2022 peak of $23.7B (R9-001,002); DappRadar later printed 2022 as $57.2B (R9-008). So the peak year and size depend on source/definition. "Now ~$10B": 2025 is about $5.6B on CryptoSlam sales… |
| R9-G02 | Электронная коммерция и краудфандинг | REPO CLAIM docs/VALUATION.md: median raise ~$30-150K of 15-25 comparable hardware/medtech campaigns; base goal $50-250K | **UNCONFIRMED** | Kickstarter distribution of successful Technology projects by amount raised could not be read. Only one in-scope data point: Oura (health wearable) raised $650,000 per its own history page (R9-055) which exceeds the claimed median band. Benchmark itself is not visible. |
