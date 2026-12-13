**[English](README.md) | Русский**

[← Экосистема ASRP](../../README.ru.md) · [Оглавление документации](../README.ru.md) · [Уголок знаний](../../knowledge/README.md)

# Виды знаний: на что опираются страницы этого репозитория

Собрано `tools/build_knowledge_views.py` по [`knowledge/`](../../knowledge/README.md) (уголок `ecosystem-map`, на 2026-12-11); руками не править. Уголок записывает, что говорит каждая страница, на что она опирается и как независимый проверяющий оценил каждую запись. Он никогда не говорит, работает ли экосистема. Видимость: публичный хаб: open-записи и выводы других уголков показаны только идентификаторами.

**Как читать.** `proven` — страница действительно это говорит (запись подтвердил проверяющий, который её не писал); `stated` — запись подтверждена, но опирается на пересказ; `open` — проверяющий отклонил запись: это зацепка, цитировать нельзя. Уровни E0–E4 оценивают само утверждение; в этом уголке нет ничего выше E1.

<picture><source media="(max-width: 600px)" srcset="../assets/hub/evidence-ledger-mobile.ru.svg"><img src="../assets/hub/evidence-ledger.ru.svg" alt="Три проверки утверждений этого репозитория"></picture>

<details><summary>Описание рисунка</summary>

Три проверки утверждений этого репозитория. 1. Как страницы сами оценивают свои утверждения: 102 оценённых утверждений: VERIFIED 8, STATED 41, NOT VERIFIED 43, другая оценка 10. 2. Рыночная работа репозитория сверила его цифры с внешними реестрами: 39 проверок: согласуется 3, не подтверждено 16, опровергнуто 13, несопоставимо 4, не проверено 3. 3. Независимый проверяющий прочитал каждую запись уголка: 235 выводов: proven 120, stated 100, open 15.

</details>

**Содержание:** [Карта доказательств по страницам](#1-карта-доказательств-по-страницам) · [Слабые несущие опоры](#2-слабые-несущие-опоры) · [Противоречия](#3-противоречия) · [Опора на собственные работы](#4-опора-на-собственные-работы) · [Пробелы: источники, на которые опираются многие, но никто не опознал](#5-пробелы-источники-на-которые-опираются-многие-но-никто-не-опознал) · [Связи с уголками исследований и кода](#6-связи-с-уголками-исследований-и-кода) · [Устаревшее](#7-устаревшее) · [Лента статусов](#8-лента-статусов) · [Публичный бриф: что можно сказать наружу](#9-публичный-бриф-что-можно-сказать-наружу)

## 1. Карта доказательств по страницам

- [`docs/market/CLAIM_CHECKS_AND_SCENARIOS.md`](../../docs/market/CLAIM_CHECKS_AND_SCENARIOS.ru.md) — Выводов 29 · E0 2 · E1 27 · E2–E4 0 · proven 4 · stated 23 · open 2 · core 6
- [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md) — Выводов 40 · E0 27 · E1 13 · E2–E4 0 · proven 31 · stated 6 · open 3 · core 7
- [`docs/market/FINDINGS.md`](../../docs/market/FINDINGS.ru.md) — Выводов 25 · E0 1 · E1 24 · E2–E4 0 · proven 0 · stated 24 · open 1 · core 8
- [`docs/market/data/MARKET_REPO_CLAIMS.csv`](../../docs/market/data/MARKET_REPO_CLAIMS.csv) — Выводов 12 · E0 0 · E1 12 · E2–E4 0 · proven 3 · stated 9 · open 0 · core 8
- [`docs/MEDIA_AND_CHANNELS.md`](../../docs/MEDIA_AND_CHANNELS.ru.md) — Выводов 22 · E0 15 · E1 7 · E2–E4 0 · proven 21 · stated 0 · open 1 · core 8
- [`README.md`](../../README.ru.md) — Выводов 15 · E0 5 · E1 10 · E2–E4 0 · proven 15 · stated 0 · open 0 · core 8
- [`docs/RESEARCH_AND_IP.md`](../../docs/RESEARCH_AND_IP.ru.md) — Выводов 37 · E0 25 · E1 12 · E2–E4 0 · proven 23 · stated 13 · open 1 · core 8
- [`docs/TRACK_RECORD.md`](../../docs/TRACK_RECORD.ru.md) — Выводов 23 · E0 19 · E1 4 · E2–E4 0 · proven 13 · stated 6 · open 4 · core 7
- [`whitepaper/README.md`](../../whitepaper/README.ru.md) — Выводов 32 · E0 13 · E1 19 · E2–E4 0 · proven 10 · stated 19 · open 3 · core 6

Денежных страниц (оценка, финансирование, пути к деньгам) в таблице нет: денежные утверждения в уголок не вносятся.

## 2. Слабые несущие опоры

Страницы, чья запись документа опирается на вывод, отклонённый проверяющим (`open`). Страница может быть права, но эта опора — нет.

Нет.

Прошедшие проверку утверждения хаба, где не меньше половины выводов — пересказы (`basis: study-text`): утверждение держится на том, что страница говорит об исследовании, а не на самом исследовании.

- `c-study-stages-stronger-than-studies` — Пересказов / выводов 4 / 4
- `c-uap-line-beyond-checks` — Пересказов / выводов 3 / 5
- `c-grounded-in-own-publications` — Пересказов / выводов 2 / 4
- `c-gmsgfs-paper-dates-shared-doi-osf` — Пересказов / выводов 4 / 4
- `c-market-work-contradicts-own-figures` — Пересказов / выводов 7 / 7
- `c-presented-as-sourced-does-not-hold` — Пересказов / выводов 8 / 9
- `c-40m-claim-graded-two-ways` — Пересказов / выводов 3 / 4
- `c-market-pages-grade-outside-figures` — Пересказов / выводов 4 / 4

## 3. Противоречия

Прошедшие проверку утверждения о расхождениях и внутренних противоречиях:

- `c-verified-defined-two-ways`: Репозиторий определяет VERIFIED двумя способами: легенда README говорит «проверено автоматическим запросом», а подробные страницы — «подтверждено автоматическим запросом или файлом в репозитории»; строка README о графе оценена как VERIFIED по подсчёту файла.
- `c-darpa-tesla-stated-and-graded`: Страница экосистемы утверждает, что организация имеет доступ к порталу заявок DARPA BAA и аккредитацию Tesla Business Program, тогда как README и страница исследований и IP оценивают оба пункта как NOT VERIFIED и говорят, что пункт DARPA — доступ к порталу, а не награда; рыночные страницы не находят публичного источника для «уже активен».
- `c-cortical-labs-talks-graded-differently`: Страница достижений представляет переговоры с Cortical Labs как продолжающиеся после публикации в LinkedIn, а страница медиа говорит, что контакт открылся через LinkedIn; README оценивает свои внешние контакты как NOT VERIFIED и говорит, что ни один не является партнёрством или договором, а проверка утверждений находит переговоры неподтверждёнными.
- `c-40m-claim-graded-two-ways`: Утверждение репозитория «~$40 млн в год на технологическую линию» о расходах Минобороны США на обратную разработку оценено как неподтверждённое в таблице утверждений, в описании цифры и в файле утверждений, но как опровергнутое в одной записи о пробелах, ссылающейся на вторичное заявление AARO, что таких программ нет.
- `c-reach-figures-small-against-ladder`: Лестница на странице медиа говорит о примерно 1 млн зрителей YouTube-ролика, тогда как цифры каналов, которые печатают страница медиа и README с оценкой STATED, малы: YouTube @ASRPtech — 447 подписчиков и 27 тыс. просмотров всего, TikTok @asrp.tech — 6 014 подписчиков, остальные напечатанные каналы TikTok и YouTube — меньше 400.

Open-утверждения (не цитировать): `c-track-record-proof-graded-stated`, `c-pages-contradict-themselves`.

Выводы, где страница расходится сама с собой или со своим двойником (подтверждённые записи):

- `mcs-c17-vs-gap-r11` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Одно и то же утверждение «~$40 млн в год» в таблице утверждений и описании рисунка (C17) - «unconfirmed», а в пробеле R11-G02 - CONTRADICTED со ссылкой на вторичное заявление AARO об отсутствии такой программы.
- `eco-patents-vs-filings` (docs/ECOSYSTEM.md): Одна и та же страница называет позиции Kazpatent то «заявками» (строка 25: 6 Kazpatent filings), то «патентами» (строка 40: 6 KZ patents). Заявка - не выданный патент.
- `eco-en-ru-divergence` (docs/ECOSYSTEM.md): Три фрагмента (строки 35, 99, 146) помечены как расходящиеся между английским и русским текстами; в чём расхождение, страница не говорит, проверка репозитория помечает это NOT VERIFIED (не устранено).
- `med-ladder-vs-channel` (docs/MEDIA_AND_CHANNELS.md): Две цифры на одной странице расходятся: лестница показывает около 1 млн зрителей на YouTube-ролик, а перечень каналов - YouTube @ASRPtech с 447 подписчиками, 22 видео и 27 тыс. просмотров в сумме; страница не уточняет, что лестница - цель, а не измерение.
- `med-one-system-vs-gaps` (docs/MEDIA_AND_CHANNELS.md): Страница противоречит себе о покрытии: строка 39 говорит о присутствии каждого проекта на каждом канале, строка 187 перечисляет проекты, чьи каналы ещё не запущены.
- `med-press-item7-diverge` (docs/MEDIA_AND_CHANNELS.md): Пункт 7 прессы различается в двух языках: EN «The exchange - how it works and how you earn on it», RU «Биржа - виды площадок и как на них зарабатывать»; репозиторий оценивает как NOT VERIFIED.
- `rd-legend-vs-graph` (README.md): Легенда определяет VERIFIED как автозапрос, но строка графа оценена VERIFIED по подсчёту файла; страницы определяют VERIFIED шире (запрос или файл репозитория).
- `rip-kazpatent-vs-us-copyright` (docs/RESEARCH_AND_IP.md): Страница говорит, что все патенты поданы через Казпатент, но пункт 7 той же таблицы - регистрация авторского права США, не заявка в Казпатент и не патент.
- `rip-stage-en-ru-differ` (docs/RESEARCH_AND_IP.md): Английские и русские строки расходятся в двух стадиях: по-английски GFS «Formal exam done → Substantive exam», Inspira-X «Formal exam done → Substantive pending»; по-русски GFS «ответ на формальную экспертизу отправлен», Inspira-X «Ожидает».
- `rip-timeline-gfs-2024-vs-number-2025` (docs/RESEARCH_AND_IP.md): Хронология страницы датирует подачу GFS в Казпатент 27 ноя 2024, а номер заявки GFS - KZ 2025/1096.1, и заявки Fractal и Biophotonic с соседними номерами (2025/1095.1, 2025/1097.1) датированы 8 ноя 2025.

Open-записи (отклонены проверяющим, не цитировать): `mcs-affiliate-record-vs-case`, `wp-stanford-oxford-two-papers`.

Цифры, которые рыночная работа самого репозитория нашла опровергнутыми внешними реестрами (подтверждённые записи):

- `mcs-d44-art-market` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Цифра репозитория об арт-рынке в 10.1 раза больше мировых продаж Art Basel & UBS (59.6); страница говорит, что документ завышает рынок примерно вдесятеро.
- `mcs-d54-nft-now` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): «Сейчас ~$10 млрд» для NFT в 1.78 раза больше объёма продаж 2025; страница говорит, что она близка скорее к значениям 2024.
- `mcs-d93-aawsap-understated` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Текст репозитория говорит «AAWSAP ~$10M/2yr», а текст AARO даёт $22 млн в двух ассигнованиях, в 2.20 раза больше цифры репозитория.
- `mcs-company-mycorena` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Mycorena обанкротилась в 2024 и была приобретена Naplasol (VEOS Group); TARGET_MARKETS называет это «реорганизацией».
- `mcs-company-algatech` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Algatech принадлежит Solabia Group с мая 2019; запись репозитория о ней как о самостоятельной цели устарела.
- `mcs-company-chr-hansen` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Chr. Hansen больше не существует как самостоятельная компания: объединилась с Novozymes в Novonesis (завершено 29 янв 2024).
- `mcs-gap-uap-programs` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Предпосылка о существовании программ обратной разработки НЛО, которые можно финансировать, опровергнута лишь вторичными данными: AARO говорит, что не нашла свидетельств обратно разработанных технологий и что описанные программы не существуют.
- `mcs-gap-tdi-experiment` (docs/market/CLAIM_CHECKS_AND_SCENARIOS.md): Утверждение репозитория о «тесте TDI: 5 из 18 испытуемых видели продукт во сне» авторов MIT/Harvard/Montreal опровергнуто в такой формулировке: в эссе нет результата 5/18, а 5 из 18 - предтест производителя пива к Super Bowl 2021 по вторичному источнику.
- `mfd-owner-changes` (docs/market/FINDINGS.md): Шесть компаний из TARGET_MARKETS теперь имеют иного владельца или статус, чем даёт репозиторий: Mycorena обанкротилась и куплена, AlgaTech принадлежит Solabia с 2019, Chr. Hansen слилась в Novonesis, Cyanotech уходит с биржи, Corteva делится на две, AeroFarms прошла Chapter 11.
- `mfd-art-market-tenth` (docs/market/FINDINGS.md): Цифра репозитория об арт-рынке около $600 млрд завышена в 10.1 раза по сравнению с $59.6 млрд, которые Art Basel & UBS дают для мировых продаж искусства и антиквариата в 2025.
- `mfd-nft-now-half` (docs/market/FINDINGS.md): «Сейчас ~$10 млрд» репозитория для рынка NFT примерно в 1.8 раза больше объёма CryptoSlam за 2025 ($5.63 млрд) и соответствует 2024, а не 2025; все цифры из прессы и описывают торговый объём, а не выручку площадок.
- `mrc-c01-contradicted` (docs/market/data/MARKET_REPO_CLAIMS.csv): C01: Репозиторий утверждает оборот мирового арт-рынка около $600 млрд в год; реестр находит у Art Basel & UBS $59.6 млрд за 2025, так что утверждение примерно в десять раз завышено.
- `mrc-c04-contradicted` (docs/market/data/MARKET_REPO_CLAIMS.csv): C04: «Сейчас ~$10 млрд» для рынка NFT опровергнуто: объём 2025 около $5.63 млрд, а $10 млрд соответствует 2024, а не 2025.

## 4. Опора на собственные работы

Выводы, ссылающиеся на внешние работы, где каждая из этих работ связана с ASRP (наши утверждения на наших же публикациях). По страницам; идентификаторы — в `knowledge/findings/`.

- [`docs/market/CLAIM_CHECKS_AND_SCENARIOS.md`](../../docs/market/CLAIM_CHECKS_AND_SCENARIOS.ru.md) — Выводов со ссылками на работы 23 · Только работы ASRP 11
- [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md) — Выводов со ссылками на работы 6 · Только работы ASRP 5
- [`docs/market/FINDINGS.md`](../../docs/market/FINDINGS.ru.md) — Выводов со ссылками на работы 24 · Только работы ASRP 18
- [`docs/market/data/MARKET_REPO_CLAIMS.csv`](../../docs/market/data/MARKET_REPO_CLAIMS.csv) — Выводов со ссылками на работы 5 · Только работы ASRP 0
- [`docs/RESEARCH_AND_IP.md`](../../docs/RESEARCH_AND_IP.ru.md) — Выводов со ссылками на работы 14 · Только работы ASRP 7
- [`docs/TRACK_RECORD.md`](../../docs/TRACK_RECORD.ru.md) — Выводов со ссылками на работы 7 · Только работы ASRP 7
- [`whitepaper/README.md`](../../whitepaper/README.ru.md) — Выводов со ссылками на работы 21 · Только работы ASRP 17

## 5. Пробелы: источники, на которые опираются многие, но никто не опознал

Источники, на которые ссылаются два вывода и больше, но личность которых не подтверждена (`resolution` не `resolved`).

- `paper-gmsgfs-whitepaper` Technological transformations, formation of GMS and GFS - right-brain technologies ... Banchenko-Market (preprint, extended preprint, article) — Вид article · Выводов ссылается 18 · Опознание probable
- `ext-nft-volume-trackers-market-repo` CryptoSlam and DappRadar NFT volume series (rows R9-001...R9-010) — Вид dataset · Выводов ссылается 7 · Опознание probable
- `ext-company-filings` Company filings and press on TARGET_MARKETS companies — Вид web · Выводов ссылается 6 · Опознание probable
- `paper-dream-sync-iimj` Application of the Banchenko Dream Synchronization Mnemonics Method for Joint Synchronization of Dream Elements — Вид article · Выводов ссылается 4 · Опознание probable
- `paper-econ-banchenko-market-whitepaper-readme` Funding for Fundamental Science Research Based on Blockchain Technologies - Banchenko-Market — Вид article · Выводов ссылается 4 · Опознание probable
- `ext-aawsap-funding` AARO historical record and AAWSAP funding documents — Вид report · Выводов ссылается 3 · Опознание probable
- `ext-art-basel-ubs-2026-market-repo` Art Basel & UBS Art Market Report 2026 (Arts Economics), global sales 2025 — Вид report · Выводов ссылается 3 · Опознание probable
- `ext-gwi-sleep-segment-market-findings` Global Wellness Institute, Global Wellness Economy Monitor 2026, 'senses, spaces, and sleep' segment — Вид report · Выводов ссылается 3 · Опознание probable
- `ext-gwi-sleep-segment-market-repo` Global Wellness Institute, Global Wellness Economy Monitor 2026, 'senses, spaces, and sleep' segment — Вид report · Выводов ссылается 3 · Опознание probable
- `ext-nft-volume-trackers-market-findings` CryptoSlam and DappRadar NFT volume series — Вид dataset · Выводов ссылается 3 · Опознание probable
- `ext-pepe-2020-lucid-scopus` Research output on lucid dreaming research from 1966 to 2019: Bibliometric and network analyses on lucid dreaming — Вид article · Выводов ссылается 3 · Опознание probable
- `ext-world-bank-cocoa` World Bank commodity price data and commentary (cocoa) — Вид dataset · Выводов ссылается 3 · Опознание probable
- `paper-econ-banchenko-market` Funding for Fundamental Science Research Based on Blockchain Technologies - Banchenko-Market — Вид article · Выводов ссылается 3 · Опознание probable
- `ext-art-basel-ubs-2026` Art Basel & UBS Art Market Report 2026 — Вид report · Выводов ссылается 2 · Опознание probable
- `ext-art-basel-ubs-2026-market-findings` Art Basel & UBS Art Market Report 2026 (Arts Economics) — Вид report · Выводов ссылается 2 · Опознание probable
- `ext-darpa-dso-baa` DARPA Defense Sciences Office, Office-wide BAA HR001126S0015 (proposal eligibility) — Вид web · Выводов ссылается 2 · Опознание probable
- `ext-gwi-sleep-segment` Global Wellness Institute, Global Wellness Economy Monitor 2026 — Вид report · Выводов ссылается 2 · Опознание probable
- `ext-nft-volume-trackers` CryptoSlam and DappRadar NFT volume series — Вид dataset · Выводов ссылается 2 · Опознание probable
- `kz-2025-1096-1-gfs-application` Kazpatent application KZ 2025/1096.1 (GFS - Global Forecasting System) — Вид patent-application · Выводов ссылается 2 · Опознание probable
- `kz-2025-1096-1-gfs-application-research-and` Kazpatent application KZ 2025/1096.1 (GFS - Global Forecasting System) — Вид patent-application · Выводов ссылается 2 · Опознание probable

## 6. Связи с уголками исследований и кода

Уголки исследований, на которые ссылаются эти страницы (цель, связь, вывод здесь):

- `asrp-drift:p-central-role` — Связь same_topic · Вывод здесь `eco-drift-neurointegration`
- `banchenko-dream-research:t-main` — Связь explains · Вывод здесь `rip-dream-sync-paper`
- `banchenko-dream-research:t-main` — Связь explains · Вывод здесь `wp-row-6-dream-sync`
- `hyperbolic-agricultural:p-no-rct-data` — Связь disputed_by · Вывод здесь `eco-agri-field-trials`
- `hyperbolic-agricultural:t-main` — Связь disputed_by · Вывод здесь `tr-agri-day4`
- `hyperbolic-blood-plasma:p-direct-measurement-absent` — Связь qualifies · Вывод здесь `eco-plasma-published`
- `hyperbolic-blood-plasma:t-main` — Связь disputed_by · Вывод здесь `tr-plasma-reproduced`
- `hyperbolic-daat-crystal:t-main` — Связь same_topic · Вывод здесь `eco-daat-study-recruitment`
- `hyperbolic-daat-crystal:t-main` — Связь qualifies · Вывод здесь `tr-daat-bank-pilot`
- `hyperbolic-saccharomyces:p-status-preliminary` — Связь qualifies · Вывод здесь `eco-yeast-osf`
- `inspira-x:p-1` — Связь qualifies · Вывод здесь `eco-inspira-spec`
- `inspira-x:t-main` — Связь disputed_by · Вывод здесь `wp-row-1-inspira-x`
- `research-hub:c-asrp-doi-misattribution-recurring` — Связь disputed_by · Вывод здесь `rip-drift-iimj-publication`
- `research-hub:c-asrp-doi-misattribution-recurring` — Связь disputed_by · Вывод здесь `rip-gmsgfs-doi-osf`
- `research-hub:c-asrp-doi-misattribution-recurring` — Связь disputed_by · Вывод здесь `wp-gmsgfs-doi`
- `research-hub:c-asrp-names-reused-for-different-things` — Связь qualifies · Вывод здесь `mfd-cocoa-cause-not-article`
- `research-hub:c-asrp-names-reused-for-different-things` — Связь qualifies · Вывод здесь `mrc-c06-unconfirmed`
- `research-hub:c-asrp-names-reused-for-different-things` — Связь qualifies · Вывод здесь `wp-row-7-econ`
- `research-hub:c-asrp-science-self-published-not-independent-validation` — Связь disputed_by · Вывод здесь `eco-science-peer-review`
- `research-hub:c-asrp-science-self-published-not-independent-validation` — Связь qualifies · Вывод здесь `mfd-journal-entry-routes`
- `research-hub:c-asrp-science-self-published-not-independent-validation` — Связь disputed_by · Вывод здесь `wp-row-1-inspira-x`
- `research-hub:c-asrp-self-published-work-is-not-independent-validation` — Связь qualifies · Вывод здесь [`docs/MEDIA_AND_CHANNELS.md`](../../docs/MEDIA_AND_CHANNELS.ru.md)
- `research-hub:c-asrp-self-published-work-is-not-independent-validation` — Связь qualifies · Вывод здесь `rd-publications`
- `research-hub:c-asrp-self-published-work-is-not-independent-validation` — Связь qualifies · Вывод здесь `rip-peer-reviewed-family`
- `research-hub:c-bci-review-vendor-specs-not-measured` — Связь qualifies · Вывод здесь `wp-row-2-bci`
- `research-hub:c-biosensor-input-to-gfs-not-implemented` — Связь disputed_by · Вывод здесь `eco-bot-lead-biosensor`
- `research-hub:c-dream-market-not-deployed` — Связь disputed_by · Вывод здесь `eco-exchange-marketplace`
- `research-hub:c-dream-market-not-deployed` — Связь disputed_by · Вывод здесь `med-funnel`
- `research-hub:c-dream-market-not-deployed` — Связь qualifies · Вывод здесь `mrc-c12-not-checked`
- `research-hub:c-dream-market-not-deployed` — Связь disputed_by · Вывод здесь `wp-mental-object`
- `research-hub:c-dreams-forecast-events-unproven` — Связь disputed_by · Вывод здесь `tr-gfs-nuclear-flag`
- `research-hub:c-ecosystem-dataflows-asserted-not-documented` — Связь disputed_by · Вывод здесь `eco-data-pipeline`
- `research-hub:c-ecosystem-patents-applications-not-granted` — Связь qualifies · Вывод здесь `eco-patents-vs-filings`
- `research-hub:c-ecosystem-patents-applications-not-granted` — Связь qualifies · Вывод здесь `rd-ip-counts`
- `research-hub:c-ecosystem-patents-applications-not-granted` — Связь qualifies · Вывод здесь `rip-all-filed-through-kazpatent`
- `research-hub:c-eeg-states-of-consciousness-measurable` — Связь qualifies · Вывод здесь `wp-abstract-transfer`
- `research-hub:c-expectancy-and-placebo-explain-crystal-and-biofield-effects` — Связь same_topic · Вывод здесь `mrc-c09-unconfirmed`
- `research-hub:c-expectancy-and-placebo-explain-crystal-and-biofield-effects` — Связь qualifies · Вывод здесь `tr-daat-not-revenue`
- `research-hub:c-forecasting-paper-regression-null` — Связь qualifies · Вывод здесь `wp-row-5-forecasting`
- `research-hub:c-gfs-no-forecast-accuracy-shown` — Связь disputed_by · Вывод здесь `tr-gfs-nuclear-flag`
- `research-hub:c-gfs-paper2-doi-and-attribution` — Связь same_topic · Вывод здесь `wp-row-5-forecasting`
- `research-hub:c-gfs-patent-applicants-individuals-not-llp` — Связь qualifies · Вывод здесь `rip-inventors-individuals`
- `research-hub:c-gfs-patent-row-is-template-boilerplate` — Связь qualifies · Вывод здесь `rip-app-gfs`
- `research-hub:c-gms-design-only-no-code` — Связь disputed_by · Вывод здесь `eco-gms-binds`
- `research-hub:c-gms-gfs-single-shared-whitepaper` — Связь explains · Вывод здесь `rip-gmsgfs-paper-facts`
- `research-hub:c-gms-gfs-single-shared-whitepaper` — Связь explains · Вывод здесь `wp-two-linked-papers`
- `research-hub:c-grivtsova-alpha-method-weak-design` — Связь qualifies · Вывод здесь `wp-row-4-grivtsova`
- `research-hub:c-hfield-shifts-kinetics-across-substrates` — Связь qualifies · Вывод здесь `tr-nci-contact`
- `research-hub:c-kapusta-rating-substrate-not-implemented` — Связь disputed_by · Вывод здесь `eco-kapusta-rating`
- `research-hub:c-kletetschka-3d-time-as-asrp-theoretical-support` — Связь qualifies · Вывод здесь `wp-external-3d-time`
- `research-hub:c-no-independent-replication-all-in-house` — Связь same_topic · Вывод здесь `mcs-gap-cortical-labs`
- `research-hub:c-no-independent-replication-all-in-house` — Связь disputed_by · Вывод здесь `tr-plasma-reproduced`
- `research-hub:c-patent-application-is-not-validation` — Связь supports · Вывод здесь [`README.md`](../../README.ru.md)
- `research-hub:c-patent-application-is-not-validation` — Связь qualifies · Вывод здесь `rip-ip-counts`
- `research-hub:c-patent-exam-stage-substantive-examination` — Связь same_topic · Вывод здесь `rip-app-fractal`
- `research-hub:c-preregistration-did-not-fix-analysis-before-data` — Связь qualifies · Вывод здесь `rip-osf-yeast-prereg`
- `research-hub:c-whitepaper-implementation-claims-vs-no-code` — Связь qualifies · Вывод здесь `wp-row-3-gmsgfs`
- `research-hub:t-hub-reports` — Связь qualifies · Вывод здесь `wp-family-published-works`
- `uap-reverse-engineering:p-no-validation` — Связь qualifies · Вывод здесь `eco-uap-nda`
- `uap-reverse-engineering:t-main` — Связь qualifies · Вывод здесь `tr-doe-first-reader`

Отчёты по коду, которые касаются этих страниц:

- `art-tech-core:cap-art-catalog-and-purchase` — Связь undecided · Вывод здесь [`docs/market/data/MARKET_REPO_CLAIMS.csv`](../../docs/market/data/MARKET_REPO_CLAIMS.csv)
- `art-tech-core:cap-tech-card-payments-live` — Связь undecided · Вывод здесь [`docs/market/FINDINGS.md`](../../docs/market/FINDINGS.ru.md)
- `art-tech-core:cap-tech-card-payments-live` — Связь undecided · Вывод здесь [`docs/market/data/MARKET_REPO_CLAIMS.csv`](../../docs/market/data/MARKET_REPO_CLAIMS.csv)
- `gfs-gms-exchange:cap-exchange-venue` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `gfs-gms-exchange:cap-exchange-venue` — Связь contradicted_by · Вывод здесь [`docs/MEDIA_AND_CHANNELS.md`](../../docs/MEDIA_AND_CHANNELS.ru.md)
- `gfs-gms-exchange:cap-gfs-accuracy-validation` — Связь undecided · Вывод здесь [`README.md`](../../README.ru.md)
- `gfs-gms-exchange:cap-gfs-biosensor-input` — Связь contradicted_by · Вывод здесь [`README.md`](../../README.ru.md)
- `gfs-gms-exchange:cap-gfs-biosensor-input` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `gfs-gms-exchange:cap-gfs-prediction-store` — Связь undecided · Вывод здесь [`docs/TRACK_RECORD.md`](../../docs/TRACK_RECORD.ru.md)
- `gfs-gms-exchange:st-gfs-engine-real` — Связь confirmed_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `gfs-gms-exchange:st-gfs-no-accuracy` — Связь contradicted_by · Вывод здесь [`docs/TRACK_RECORD.md`](../../docs/TRACK_RECORD.ru.md)
- `gfs-gms-exchange:st-gfs-no-prediction-record` — Связь undecided · Вывод здесь [`docs/TRACK_RECORD.md`](../../docs/TRACK_RECORD.ru.md)
- `gfs-gms-exchange:st-gms-design-on-paper` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `gfs-gms-exchange:st-gms-design-on-paper` — Связь confirmed_by · Вывод здесь [`whitepaper/README.md`](../../whitepaper/README.ru.md)
- `gfs-gms-exchange:st-gms-whitepaper-implemented` — Связь undecided · Вывод здесь [`docs/RESEARCH_AND_IP.md`](../../docs/RESEARCH_AND_IP.ru.md)
- `gfs-gms-exchange:st-gms-whitepaper-implemented` — Связь contradicted_by · Вывод здесь [`whitepaper/README.md`](../../whitepaper/README.ru.md)
- `gfs-gms-exchange:st-kapusta-rating` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `media-science:cap-media-nfts-sales` — Связь undecided · Вывод здесь [`docs/TRACK_RECORD.md`](../../docs/TRACK_RECORD.ru.md)
- `media-science:cap-media-paid-access` — Связь undecided · Вывод здесь [`docs/MEDIA_AND_CHANNELS.md`](../../docs/MEDIA_AND_CHANNELS.ru.md)
- `media-science:cap-media-public-site` — Связь confirmed_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `media-science:cap-science-doi-registration` — Связь undecided · Вывод здесь [`whitepaper/README.md`](../../whitepaper/README.ru.md)
- `media-science:cap-science-paid-access-tech` — Связь undecided · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `media-science:cap-science-paid-access-tech` — Связь undecided · Вывод здесь [`docs/market/CLAIM_CHECKS_AND_SCENARIOS.md`](../../docs/market/CLAIM_CHECKS_AND_SCENARIOS.ru.md)
- `media-science:cap-shared-tech-oidc-identity` — Связь undecided · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `media-science:st-science-issn-absent` — Связь confirmed_by · Вывод здесь [`docs/market/CLAIM_CHECKS_AND_SCENARIOS.md`](../../docs/market/CLAIM_CHECKS_AND_SCENARIOS.ru.md)
- `media-science:st-science-issn-absent` — Связь confirmed_by · Вывод здесь [`docs/market/FINDINGS.md`](../../docs/market/FINDINGS.ru.md)
- `media-science:st-science-peer-reviewed` — Связь undecided · Вывод здесь [`README.md`](../../README.ru.md)
- `media-science:st-science-peer-reviewed` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `media-science:st-science-peer-reviewed` — Связь contradicted_by · Вывод здесь [`docs/MEDIA_AND_CHANNELS.md`](../../docs/MEDIA_AND_CHANNELS.ru.md)
- `media-science:st-science-peer-reviewed` — Связь contradicted_by · Вывод здесь [`docs/RESEARCH_AND_IP.md`](../../docs/RESEARCH_AND_IP.ru.md)
- `media-science:st-science-peer-reviewed` — Связь contradicted_by · Вывод здесь [`whitepaper/README.md`](../../whitepaper/README.ru.md)
- `media-science:st-science-self-published-doi-own-prefix` — Связь contradicted_by · Вывод здесь [`docs/RESEARCH_AND_IP.md`](../../docs/RESEARCH_AND_IP.ru.md)
- `media-science:st-science-self-published-doi-own-prefix` — Связь confirmed_by · Вывод здесь [`docs/market/FINDINGS.md`](../../docs/market/FINDINGS.ru.md)
- `media-science:st-science-self-published-doi-own-prefix` — Связь contradicted_by · Вывод здесь [`whitepaper/README.md`](../../whitepaper/README.ru.md)
- `school:cap-school-biosensor-data` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `school:cap-school-payments-one-time` — Связь undecided · Вывод здесь [`docs/market/CLAIM_CHECKS_AND_SCENARIOS.md`](../../docs/market/CLAIM_CHECKS_AND_SCENARIOS.ru.md)
- `school:cap-school-telegram-bot` — Связь undecided · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `school:cap-school-telegram-bot` — Связь undecided · Вывод здесь [`docs/MEDIA_AND_CHANNELS.md`](../../docs/MEDIA_AND_CHANNELS.ru.md)
- `school:st-school-biosensor-gfs-flow` — Связь contradicted_by · Вывод здесь [`docs/ECOSYSTEM.md`](../../docs/ECOSYSTEM.ru.md)
- `school:st-school-bot-data-powers-studies` — Связь undecided · Вывод здесь [`README.md`](../../README.ru.md)

## 7. Устаревшее

Выводов, проверенных более 365 дней до 2026-12-11: 0.

Собственные оценки страниц (`repo_check`) несут даты проверки 2026-11-17, 2026-12-08; самая ранняя — за 24 дн. до этой сборки уголка.

## 8. Лента статусов

Изменения статусов записей между сборками: [changes.ru.md](changes.ru.md).

## 9. Публичный бриф: что можно сказать наружу

Прошедшие проверку утверждения о репозитории в целом, простыми словами. Каждое сверено с выводами минимум двух страниц. Они описывают страницы, а не мир.

**Одна идея на нескольких страницах**

- README, страница экосистемы и страница исследований и IP оценивают утверждения репозитория по одной шкале из трёх слов (VERIFIED, STATED, NOT VERIFIED; дата проверки 17 ноября 2026 г.), а четыре страницы (экосистема, медиа, исследования и IP, достижения) начинаются словами о том, что их статусы и цифры заявлены проектом и независимо не перепроверены. (`c-three-grade-evidence-scale`)
- В README, на странице экосистемы и на странице медиа репозиторий представляет ASRP одной связанной системой: образование, наука, медиа, R&D и коммерция, усиливающие друг друга, соединены конвейером данных и выручки и выводятся к публике через одну воронку контента. (`c-one-cross-linked-system`)

**Страницы по-разному оценивают одно**

- Репозиторий определяет VERIFIED двумя способами: легенда README говорит «проверено автоматическим запросом», а подробные страницы — «подтверждено автоматическим запросом или файлом в репозитории»; строка README о графе оценена как VERIFIED по подсчёту файла. (`c-verified-defined-two-ways`)
- Страница экосистемы утверждает, что организация имеет доступ к порталу заявок DARPA BAA и аккредитацию Tesla Business Program, тогда как README и страница исследований и IP оценивают оба пункта как NOT VERIFIED и говорят, что пункт DARPA — доступ к порталу, а не награда; рыночные страницы не находят публичного источника для «уже активен». (`c-darpa-tesla-stated-and-graded`)
- Страница достижений представляет переговоры с Cortical Labs как продолжающиеся после публикации в LinkedIn, а страница медиа говорит, что контакт открылся через LinkedIn; README оценивает свои внешние контакты как NOT VERIFIED и говорит, что ни один не является партнёрством или договором, а проверка утверждений находит переговоры неподтверждёнными. (`c-cortical-labs-talks-graded-differently`)
- Утверждение репозитория «~$40 млн в год на технологическую линию» о расходах Минобороны США на обратную разработку оценено как неподтверждённое в таблице утверждений, в описании цифры и в файле утверждений, но как опровергнутое в одной записи о пробелах, ссылающейся на вторичное заявление AARO, что таких программ нет. (`c-40m-claim-graded-two-ways`)
- Лестница на странице медиа говорит о примерно 1 млн зрителей YouTube-ролика, тогда как цифры каналов, которые печатают страница медиа и README с оценкой STATED, малы: YouTube @ASRPtech — 447 подписчиков и 27 тыс. просмотров всего, TikTok @asrp.tech — 6 014 подписчиков, остальные напечатанные каналы TikTok и YouTube — меньше 400. (`c-reach-figures-small-against-ladder`)

**Страница сильнее записи исследования**

- Страница экосистемы относит GMS и ASRP.exchange к Active Development, что она определяет как рабочие прототипы, защиту IP или активные пилоты, причём GMS связывает GFS, Arcanum12th, ASRP.exchange, ASRP.art и Kapusta.money; воронка медиа называет торговлю состояниями сознания на ASRP.exchange, а страница белой книги определяет рынок Mental Object; исследовательский хаб фиксирует GMS и биржу как проект на бумаге, а рейтинг Kapusta — как только описанный, и проверенные отчёты по коду не находят кода GMS или биржи. (`c-gms-exchange-listed-active-design-only`)
- Страница экосистемы называет ASRP.science рецензируемым журналом, страница исследований и IP говорит, что бизнес-модель и наука описаны в семействе рецензируемых публикаций, а страница белой книги оценивает статью Inspira-X как «journal-published»; исследовательский хаб фиксирует статьи ASRP Science как самоизданные под собственным префиксом DOI и не являющиеся независимой проверкой, а проверенный отчёт по коду находит процесс внутренней проверки сотрудниками без внешних рецензентов. (`c-science-journal-framing-beyond-record`)
- Страница экосистемы и страница достижений представляют исследования гиперболического поля продвинутыми: плазма крови с «опубликованными лабораторными результатами» и воспроизведённым протоколом, сельскохозяйственное исследование на этапе «полевых испытаний (день 4+)» с двойным слепым сигналом дня 4; уголки исследований не фиксируют прямого измерения свёртывания для плазмы и данных рандомизированного испытания для сельскохозяйственного исследования, а исследовательский хаб не находит независимого воспроизведения. (`c-study-stages-stronger-than-studies`)
- Страница достижений говорит, что ранний сигнал GFS совпал с последующими публичными событиями, а страница экосистемы описывает GFS как анализ снов и биосенсорных данных, дающий прогнозы для продажи клиентам B2G и B2B; исследовательский хаб не фиксирует агрегированной точности прогнозов GFS «сон — событие», а проверенный отчёт по коду не находит измерения точности на пути обработки снов. (`c-gfs-forecast-match-without-accuracy`)
- README называет обратную разработку НЛО направлением исследований, страница экосистемы указывает исследование НЛО с материалами уровня NDA для оборонных клиентов, а страница достижений называет первого федерального читателя и преемственность от государственных программ по аппаратам (оценено NOT VERIFIED); собственная проверка утверждений репозитория находит предпосылку, что такие программы существуют и могут финансироваться, опровергнутой — только по вторичным данным. (`c-uap-line-beyond-checks`)

**Расходятся формулировки**

- Три страницы фиксируют расхождение английского и русского текстов: страница экосистемы отмечает три места, не говоря как они различаются, страница исследований и IP даёт разные стадии экспертизы для двух заявок и предупреждает об этом, а страница медиа даёт пункту прессы 7 две разные темы. (`c-en-ru-versions-differ`)

**На что опираются страницы**

- Репозиторий основывает свою экосистему, модель монетизации и науку на публикациях собственной группы: страница белой книги называет семейство работ основной команды и две связанные статьи основой экономической модели, а страница исследований и IP называет их рецензируемыми; исследовательский хаб фиксирует собственные статьи ASRP как не являющиеся независимой проверкой. (`c-grounded-in-own-publications`)
- Три страницы повторяют одну картину публикаций (восемь канонических работ, семь названы журнальными статьями, всё опубликовано, кроме технического отчёта о BCI, который «вскоре» станет журнальной статьёй); README и страница исследований и IP оценивают эти утверждения как STATED (VERIFIED только число строк в собственном списке репозитория), ResearchGate отказал автоматической проверке, а PDF в репозитории не хранятся. (`c-publication-list-stated-not-opened`)
- Рыночные страницы оценивают собственные внешние цифры, а не принимают их целиком: состояния компаний — VERIFIED 109, SECONDARY 17 и UNKNOWN 6; размеры рынков от агентств, расходящиеся до 8,54 раза, не используются как TAM; цифра стоимости GFI считается одним утверждением, а не двумя; а реестр игроков фиксирует исход менее чем для половины строк, которые не являются выборкой отрасли. (`c-market-pages-grade-outside-figures`)

**Цифры, сверенные с внешними источниками**

- Страница исследований и IP и страница белой книги дают статье о GMS/GFS одну историю (препринт октября 2024 г., расширенный препринт, статья в Journal of Investment Banking and Finance, январь 2025 г.), а страница белой книги даёт ей DOI с префиксом OSF 10.17605/OSF.IO/P9KHU; исследовательский хаб относит указание DOI проекта OSF как DOI белой книги к повторяющимся ошибкам ASRP с DOI. (`c-gmsgfs-paper-dates-shared-doi-osf`)
- Собственная рыночная работа репозитория сопоставляет его цифры с источниками и на трёх страницах находит две опровергнутыми: цифра арт-рынка около $600 млрд примерно в десять раз выше $59,6 млрд, которые Art Basel & UBS дают за 2025 г., а NFT «сейчас ~$10 млрд» соответствует 2024, а не 2025 г.; из 19 проверенных утверждений репозитория 2 опровергнуты, 6 не подтверждены, 2 согласуются и 9 не проверялись. (`c-market-work-contradicts-own-figures`)
- Из пяти цифр, которые репозиторий подаёт как подкреплённые источниками, его собственные проверки находят согласующимися только две (пик NFT 2021 г. в одном определении; рост 5,6% в год как рост публикаций, а не спроса); диапазон экономики сна и рост какао после статьи о Banchenko-Market не подтверждены, а цифра NFT «сейчас» опровергнута. (`c-presented-as-sourced-does-not-hold`)

**Страницы сами ограничивают себя**

- Несколько страниц сами ограничивают свои утверждения: README не заявляет аудированной выручки, подписанных клиентов, клинических или регуляторных утверждений и предупреждает, что подробные страницы местами сильнее показанных данных; страница исследований и IP говорит, что пункт DARPA — не награда; страница достижений называет пункты DAAT сигналами пилотного уровня, а не стадией выручки. (`c-pages-limit-their-own-claims`)

Open-утверждения (не цитировать): `c-verified-means-reachable`, `c-integration-graded-not-verified`, `c-biodata-flow-beyond-research-and-code`, `c-track-record-proof-graded-stated`, `c-pages-contradict-themselves`, `c-ip-items-filings-not-patents`, `c-rejection-history-without-record`, `c-target-company-entries-outdated`.
