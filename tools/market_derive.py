#!/usr/bin/env python3
"""Derived market figures, claim checks and scenarios — computed, never typed.

    python3 tools/market_derive.py      rebuild docs/market/data/MARKET_DERIVED.csv

Every output row is a formula over rows of MARKET_SOURCE_CACHE.csv (ids R…), repository claims
(MARKET_REPO_CLAIMS.csv, ids C…; `.lo` / `.hi` for ranges) and scenario assumptions
(MARKET_SCENARIO_ASSUMPTIONS.csv, ids A…; `.lo` / `.base` / `.hi`). The formula is stored next to the
result. A spec whose input row is missing (removed after verification) is skipped and reported.

kind     DERIVED     arithmetic on sourced rows that share source and scope
         CLAIM CHECK a repository claim set against sourced rows (the claim is not market data)
         SCENARIO    uses at least one assumption or repository model input; not a fact
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market_data as md  # noqa: E402

COLS = ["id", "market_id", "kind", "label_en", "label_ru", "formula", "inputs", "value", "unit", "input_statuses",
        "note_en", "note_ru"]
PINK = {"2023-08": "R4-058", "2023-12": "R4-062", "2024-04": "R4-066", "2024-12": "R4-074", "2025-01": "R4-075",
        "2026-03": "R4-089", "2026-11": "R4-097"}

# (id, market, kind, label_en, label_ru, formula, unit, note_en, note_ru)
SPECS = [
    # --- cultured meat -------------------------------------------------------------------------
    ("D01", "cultured_meat", "DERIVED", "Change in private investment, 2025 vs 2024", "Изменение частных инвестиций, 2025 к 2024",
     "(R1-001 / R1-002 - 1) * 100", "%",
     "Same GFI series (GFI analysis of Net Zero Insights data). GFI prints 2024 as $139 million here and as $144 million in another text (R26-079), so the change is -46.8% or -48.7%.",
     "Один ряд GFI (анализ GFI данных Net Zero Insights). GFI печатает 2024 год как $139 млн здесь и как $144 млн в другом тексте (R26-079), поэтому изменение составляет -46,8% или -48,7%."),
    ("D02", "cultured_meat", "DERIVED", "Cultivated meat share of all alternative-protein investment, 2025",
     "Доля клеточного мяса во всех инвестициях в альтернативные белки, 2025",
     "R1-001 / R1-004 * 100", "%", "Same GFI report; GFI itself says 'less than one-tenth'.", "Тот же отчёт GFI; сам GFI пишет «менее одной десятой»."),
    ("D03", "cultured_meat", "DERIVED", "Change in number of dedicated companies, 2025 vs 2024", "Изменение числа профильных компаний, 2025 к 2024",
     "R1-005 - R1-006", "companies", "GFI database counts.", "Подсчёт по базе GFI."),
    ("D04", "mushrooms_mycoprotein", "DERIVED", "Specialty mushrooms as share of US mushroom crop value, 2025-26",
     "Доля экзотических грибов в стоимости урожая грибов США, 2025-26", "R1-029 / R1-026 * 100", "%", "Same USDA NASS report.", "Тот же отчёт USDA NASS."),
    # --- microalgae ----------------------------------------------------------------------------
    ("D05", "microalgae", "DERIVED", "Astaxanthin share of Cyanotech net sales", "Доля астаксантина в чистых продажах Cyanotech",
     "(R2-002 + R2-004) / R2-001 * 100", "%", "One company's product table (10-K); not a market share.", "Продуктовая таблица одной компании (10-K); не доля рынка."),
    ("D06", "microalgae", "DERIVED", "Spirulina share of Cyanotech net sales", "Доля спирулины в чистых продажах Cyanotech",
     "(R2-003 + R2-005) / R2-001 * 100", "%", "One company's product table (10-K); not a market share.", "Продуктовая таблица одной компании (10-K); не доля рынка."),
    ("D07", "microalgae", "DERIVED", "Spread between agency estimates of the astaxanthin market, 2025 (max / min)",
     "Разброс оценок агентств рынка астаксантина, 2025 (макс / мин)", "R2-017 / R2-015", "x", "Mordor vs Global Market Insights; definitions differ.", "Mordor и Global Market Insights; определения различаются."),
    # --- plasma, yeast, aquaculture ------------------------------------------------------------
    ("D08", "blood_plasma_biomed", "DERIVED", "Immunoglobulins as share of CSL Behring revenue", "Доля иммуноглобулинов в выручке CSL Behring",
     "R2-042 / R2-041 * 100", "%", "Same CSL filing.", "Тот же отчёт CSL."),
    ("D09", "blood_plasma_biomed", "DERIVED", "Spread between agency estimates of the plasma fractionation market, 2025 (max / min)",
     "Разброс оценок агентств рынка фракционирования плазмы, 2025 (макс / мин)", "R2-052 / R2-054", "x", "Mordor vs Global Market Insights.", "Mordor и Global Market Insights."),
    ("D10", "blood_plasma_biomed", "DERIVED", "EU share of plasma collected for fractionation, 2024 (lower bound)",
     "Доля ЕС в сборе плазмы для фракционирования, 2024 (нижняя граница)", "R2-050 / R2-049 * 100", "%", "Same Marketing Research Bureau source; 'over 10' of '~90' million litres.", "Один источник (Marketing Research Bureau); «более 10» из «~90» млн литров."),
    ("D11", "fermentation_yeast", "DERIVED", "ABF Ingredients adjusted operating margin", "Скорректированная операционная маржа ABF Ingredients",
     "R2-022 / R2-021 * 100", "%", "Same ABF segment table; segment is wider than yeast.", "Одна сегментная таблица ABF; сегмент шире дрожжей."),
    ("D12", "aquaculture_caviar", "DERIVED", "Kaluga Queen caviar sales volume as share of the CIC global sales-volume estimate, 2025",
     "Объём продаж икры Kaluga Queen как доля оценки CIC мирового объёма продаж, 2025", "R15-046 / 1000 / R15-039 * 100", "%",
     "Both figures come from the company's HKEX listing document; the global total is a commissioned consultant estimate (THIRD-PARTY ESTIMATE).",
     "Обе цифры из листингового документа компании на HKEX; мировой итог — оценка консультанта по заказу компании (THIRD-PARTY ESTIMATE)."),
    # --- nutrition -----------------------------------------------------------------------------
    ("D13", "dietary_supplements", "DERIVED", "Spread between agency estimates of the dietary supplements market, 2025 (max / min)",
     "Разброс оценок агентств рынка БАД, 2025 (макс / мин)", "R3-010 / R3-012", "x", "Grand View vs Precedence.", "Grand View и Precedence."),
    ("D14", "pharma", "DERIVED", "Spread between agency estimates of the scar-treatment market, 2025 (max / min)",
     "Разброс оценок агентств рынка лечения рубцов, 2025 (макс / мин)", "R3-007 / R3-004", "x",
     "Mordor vs Grand View: an 8-fold gap means the two measure different things; neither is usable as a TAM.",
     "Mordor и Grand View: восьмикратный разрыв означает, что они измеряют разное; ни одна не годится как TAM."),
    ("D15", "gut_health_beverages", "DERIVED", "Spread between agency estimates of the kombucha market, 2025 (max / min)",
     "Разброс оценок агентств рынка комбучи, 2025 (макс / мин)", "R3-036 / R3-037", "x", "Grand View vs Mordor.", "Grand View и Mordor."),
    ("D16", "probiotics", "DERIVED", "Danone Essential Dairy & Plant-Based share of group sales", "Доля Essential Dairy & Plant-Based в продажах Danone",
     "R3-024 / R3-023 * 100", "%", "Same Danone release; the segment is far wider than probiotics.", "Тот же релиз Danone; сегмент гораздо шире пробиотиков."),
    ("D17", "sports_nutrition", "DERIVED", "Spread between agency estimates of the sports nutrition market, 2025 (max / min)",
     "Разброс оценок агентств рынка спортивного питания, 2025 (макс / мин)", "R4-015 / R4-018", "x", "Grand View vs Mordor.", "Grand View и Mordor."),
    ("D18", "sports_nutrition", "DERIVED", "Performance Nutrition share of Glanbia wholly-owned revenue", "Доля Performance Nutrition в выручке Glanbia",
     "R4-001 / R4-005 * 100", "%", "Same Glanbia results.", "Те же результаты Glanbia."),
    ("D19", "premium_chocolate", "DERIVED", "Spread between agency estimates of the premium chocolate market, 2025 (max / min)",
     "Разброс оценок агентств рынка премиального шоколада, 2025 (макс / мин)", "R4-110 / R4-113", "x", "Grand View vs Mordor.", "Grand View и Mordor."),
    ("D20", "premium_chocolate", "DERIVED", "To'ak Signature bar price per 100 g", "Цена плитки To'ak Signature за 100 г",
     "R4-108 / 50 * 100", "USD per 100 g", "50 g bar as printed on the shop page.", "Плитка 50 г, как указано на странице магазина."),
    # --- cocoa ---------------------------------------------------------------------------------
    ("D21", "premium_chocolate", "DERIVED", "Cocoa price change, Aug 2023 → Dec 2023", "Изменение цены какао, авг. 2023 → дек. 2023",
     "(R4-062 / R4-058 - 1) * 100", "%", "World Bank Pink Sheet monthly averages.", "Среднемесячные цены World Bank Pink Sheet."),
    ("D22", "premium_chocolate", "DERIVED", "Cocoa price change, Aug 2023 → Apr 2024", "Изменение цены какао, авг. 2023 → апр. 2024",
     "(R4-066 / R4-058 - 1) * 100", "%", "World Bank Pink Sheet monthly averages.", "Среднемесячные цены World Bank Pink Sheet."),
    ("D23", "premium_chocolate", "DERIVED", "Cocoa price change, Aug 2023 → Jan 2025 (series peak)", "Изменение цены какао, авг. 2023 → янв. 2025 (пик ряда)",
     "(R4-075 / R4-058 - 1) * 100", "%", "World Bank Pink Sheet monthly averages.", "Среднемесячные цены World Bank Pink Sheet."),
    ("D24", "premium_chocolate", "DERIVED", "Cocoa price change, Aug 2023 → Nov 2026 (latest)", "Изменение цены какао, авг. 2023 → нояб. 2026 (последнее)",
     "(R4-097 / R4-058 - 1) * 100", "%", "World Bank Pink Sheet monthly averages.", "Среднемесячные цены World Bank Pink Sheet."),
    ("D25", "premium_chocolate", "DERIVED", "Cocoa price change, Jan 2025 peak → Mar 2026 trough", "Изменение цены какао, пик янв. 2025 → минимум марта 2026",
     "(R4-089 / R4-075 - 1) * 100", "%", "World Bank Pink Sheet monthly averages.", "Среднемесячные цены World Bank Pink Sheet."),
    # --- neuro, wearables ----------------------------------------------------------------------
    ("D26", "neurotech_bci", "DERIVED", "Grand View invasive-BCI addressable market (2025) as a multiple of the MarketsandMarkets BCI market (2024)",
     "Адресуемый рынок инвазивных BCI по Grand View (2025), кратность к рынку BCI по MarketsandMarkets (2024)", "R5-012 * 1000 / R5-006", "x",
     "The largest and the smallest agency BCI figures in the register: Grand View 'invasive BCI total addressable market' for 2025 (USD billion) "
     "vs MarketsandMarkets BCI market for 2024 (USD million, converted). Different years, different definitions (an addressable market vs revenue): "
     "not a spread between two estimates of one quantity. The ratio shows that 'BCI market' is not one quantity.",
     "Наибольшая и наименьшая оценки BCI агентств в реестре: Grand View «полный адресуемый рынок инвазивных BCI» на 2025 год (млрд USD) "
     "и MarketsandMarkets «рынок BCI» на 2024 год (млн USD, пересчитано). Разные годы и разные определения (адресуемый рынок и выручка): "
     "это не разброс двух оценок одной величины. Отношение показывает, что «рынок BCI» — не одна величина."),
    ("D27", "cognitive_wearables_crystals", "DERIVED", "Garmin Fitness segment growth, FY2025 vs FY2024 (recomputed)", "Рост сегмента Fitness Garmin, 2025 к 2024 (пересчёт)",
     "(R5-027 / R5-028 - 1) * 100", "%", "Recomputed from the two segment rows; Garmin prints 33%.", "Пересчитано по двум строкам сегмента; Garmin указывает 33%."),
    ("D28", "cognitive_wearables_crystals", "CLAIM CHECK", "DAAT Crystal stated price as a multiple of the Oura Ring 5 price",
     "Заявленная цена DAAT Crystal, кратность к цене Oura Ring 5", "C09 / R5-032", "x",
     "Price positioning only; the products are not equivalent.", "Только ценовое позиционирование; продукты не эквивалентны."),
    # --- defense, wound care, forecasting ------------------------------------------------------
    ("D29", "defense_rd", "DERIVED", "Documented AAWSAP funding, FY2008 + FY2010", "Документированное финансирование AAWSAP, 2008 + 2010 ф. г.",
     "R6-005 + R6-006", "USD million", "Two fiscal-year amounts of one programme (DIA document).", "Две суммы одной программы за разные финансовые годы (документ DIA)."),
    ("D30", "defense_rd", "CLAIM CHECK", "Repository's '~$40 M / year per technology line' vs the whole documented AAWSAP funding",
     "«~$40 млн в год на одну технологическую линию» из репозитория к полному документированному финансированию AAWSAP",
     "C17 / (R6-005 + R6-006)", "x", "No public source for the $40 M figure was found; the only documented programme of this kind received less in total than the claim states per year.",
     "Публичного источника цифры $40 млн не найдено; единственная документированная программа такого рода получила за всё время меньше, чем заявлено за год."),
    ("D31", "wound_care", "DERIVED", "Advanced Wound Management share of Smith+Nephew revenue", "Доля Advanced Wound Management в выручке Smith+Nephew",
     "R6-008 / R6-012 * 100", "%", "Same annual report.", "Тот же годовой отчёт."),
    ("D32", "wound_care", "DERIVED", "Advanced Wound Care share of Convatec revenue", "Доля Advanced Wound Care в выручке Convatec",
     "R6-015 / R6-017 * 100", "%", "Same annual report.", "Тот же годовой отчёт."),
    ("D33", "wound_care", "DERIVED", "Organogenesis 2026 guidance midpoint vs 2025 net product revenue", "Середина прогноза Organogenesis на 2026 к выручке 2025",
     "((R6-019.lo + R6-019.hi) / 2 / R6-018 - 1) * 100", "%", "Company guidance vs its own prior year (press copies of the releases).", "Прогноз компании к её же прошлому году (по перепечаткам релизов)."),
    ("D34", "wound_care", "DERIVED", "MiMedx 2026 guidance midpoint vs 2025 net sales", "Середина прогноза MiMedx на 2026 к продажам 2025",
     "((R6-021.lo + R6-021.hi) / 2 / R6-020 - 1) * 100", "%", "Company guidance vs its own prior year (press copies of the releases).", "Прогноз компании к её же прошлому году (по перепечаткам релизов)."),
    ("D35", "forecasting_prediction", "DERIVED", "Kalshi fee revenue as share of its traded volume, 2025", "Комиссионная выручка Kalshi как доля её объёма торгов, 2025",
     "R6-028 / 22900 * 100", "%", "Both numbers are in one sentence of the KPMG source ($263.5M on $22.9B); secondhand.", "Обе цифры — в одной фразе источника KPMG ($263,5 млн при $22,9 млрд); из вторых рук."),
    # --- education, publishing, media ----------------------------------------------------------
    ("D36", "education_online", "DERIVED", "Coursera Consumer segment share of revenue", "Доля сегмента Consumer в выручке Coursera",
     "R7-024 / R7-023 * 100", "%", "Same 10-K.", "Тот же 10-K."),
    ("D37", "education_online", "DERIVED", "Gaia revenue per member per year", "Выручка Gaia на одного подписчика в год",
     "R7-036 * 1e6 / R7-037", "USD", "FY2025 revenue over year-end members (same 10-K); an approximation of ARPU.", "Выручка 2025 к числу подписчиков на конец года (тот же 10-K); приближение ARPU."),
    ("D38", "education_online", "DERIVED", "Thinkific revenue as share of creators' GMV", "Выручка Thinkific как доля GMV авторов",
     "R7-033 / R7-034 * 100", "%", "Platform revenue vs creators' sales, same company release (read in a mirror copy). Revenue is not GMV.", "Выручка платформы к продажам авторов, один релиз компании (прочитан в зеркальной копии). Выручка — не GMV."),
    ("D39", "scholarly_publishing", "DERIVED", "Share of DOAJ journals that charge no APC", "Доля журналов DOAJ без платы за публикацию (APC)",
     "R7-056 / R7-055 * 100", "%", "DOAJ API counts, same day.", "Подсчёты API DOAJ за один день."),
    ("D40", "scholarly_publishing", "DERIVED", "Average APC actually paid in the OpenAPC dataset", "Средний фактически уплаченный APC по набору OpenAPC",
     "R7-070 / R7-069", "EUR per article", "Institution-reported payments, cumulative dataset; skewed to European institutions.", "Платежи, сообщённые институтами, накопленный набор; смещён к европейским организациям."),
    ("D41", "scholarly_publishing", "DERIVED", "Research segment share of Springer Nature revenue", "Доля сегмента Research в выручке Springer Nature",
     "R7-051 / R7-050 * 100", "%", "Same annual report.", "Тот же годовой отчёт."),
    ("D42", "digital_media_ads", "DERIVED", "YouTube ads share of Google advertising revenue", "Доля рекламы YouTube в рекламной выручке Google",
     "R7-014 / R7-016 * 100", "%", "Same Alphabet 10-K.", "Тот же 10-K Alphabet."),
    ("D43", "digital_media_ads", "DERIVED", "Digital video share of US internet advertising revenue", "Доля цифрового видео в интернет-рекламе США",
     "R7-009 / R7-007 * 100", "%", "Same IAB/PwC report.", "Тот же отчёт IAB/PwC."),
    # --- art, wellness, sleep ------------------------------------------------------------------
    ("D44", "art_market", "CLAIM CHECK", "Repository's art-market figure as a multiple of Art Basel & UBS global sales 2025",
     "Цифра арт-рынка из репозитория, кратность к мировым продажам 2025 по Art Basel & UBS", "C01 / R8-001", "x",
     "docs/PATHS_TO_MONEY_PRODUCTS.md overstates the market about tenfold.", "docs/PATHS_TO_MONEY_PRODUCTS.md завышает рынок примерно в десять раз."),
    ("D45", "art_market", "DERIVED", "Online-only sales as share of global art sales", "Доля онлайн-продаж в мировых продажах искусства",
     "R8-006 / R8-001 * 100", "%", "Same report; online-only is an overlapping channel, not a third sector.", "Тот же отчёт; онлайн — пересекающийся канал, а не третий сектор."),
    ("D46", "wellness_corporate", "DERIVED", "Workplace wellness as share of the wellness economy", "Доля корпоративного велнеса в экономике велнеса",
     "R8-018 / (R8-013 * 1000) * 100", "%", "Same GWI Monitor.", "Тот же отчёт GWI."),
    ("D47", "wellness_corporate", "DERIVED", "Mental wellness as share of the wellness economy", "Доля ментального велнеса в экономике велнеса",
     "R8-015 / (R8-013 * 1000) * 100", "%", "Same GWI Monitor.", "Тот же отчёт GWI."),
    ("D48", "sleep_dream_economy", "DERIVED", "'Senses, spaces, and sleep' as share of the mental wellness sector", "Доля сегмента «ощущения, пространства и сон» в секторе ментального велнеса",
     "R8-034 / R8-015 * 100", "%", "Same GWI Monitor. The segment is wider than sleep.", "Тот же отчёт GWI. Сегмент шире, чем сон."),
    ("D49", "sleep_dream_economy", "DERIVED", "Spread between agency estimates of the sleep-aids market, 2025 (max / min)", "Разброс оценок агентств рынка средств для сна, 2025 (макс / мин)",
     "R8-040 / R8-037", "x", "Mordor vs Grand View; definitions differ.", "Mordor и Grand View; определения различаются."),
    ("D50", "sleep_dream_economy", "CLAIM CHECK", "Repository's sleep-economy range vs the only method-publishing figure found (GWI segment)",
     "Диапазон «экономики сна» из репозитория к единственной найденной цифре с опубликованной методикой (сегмент GWI)",
     "C02.lo / R8-034", "x", "Lower end of the repository range over the GWI segment. A $585B figure exists only in a Sleep Foundation article that attributes it to Statista by a link; the linked Statista page does not show it (R8-035, SECONDARY; R19-001).",
     "Нижняя граница диапазона из репозитория к сегменту GWI. Цифра $585 млрд есть только в статье Sleep Foundation, которая приписывает её Statista ссылкой; на связанной странице Statista её нет (R8-035, SECONDARY; R19-001)."),
    ("D51", "sleep_dream_economy", "DERIVED", "PubMed records matching 'lucid dream*': compound annual growth 2010 → 2025", "Записи PubMed по запросу «lucid dream*»: среднегодовой рост 2010 → 2025",
     "((R8-073 / R8-058) ** (1 / 15) - 1) * 100", "% per year", "Counts are tiny (single to low double digits per year), so the rate is unstable.", "Числа очень малы (единицы — десятки в год), темп неустойчив."),
    ("D52", "sleep_dream_economy", "DERIVED", "PubMed records matching 'lucid dream*', 2021–2025 total", "Записи PubMed по запросу «lucid dream*», всего за 2021–2025",
     "R8-069 + R8-070 + R8-071 + R8-072 + R8-073", "records", "Five calendar years.", "Пять календарных лет."),
    # --- tokens --------------------------------------------------------------------------------
    ("D53", "tokens_nft_crypto", "DERIVED", "NFT sales volume, 2025 vs 2022 peak (CryptoSlam series)", "Объём продаж NFT, 2025 к пику 2022 (ряд CryptoSlam)",
     "(R9-005 / R9-002 - 1) * 100", "%", "One series (CryptoSlam via press).", "Один ряд (CryptoSlam по прессе)."),
    ("D54", "tokens_nft_crypto", "CLAIM CHECK", "Repository's 'now ~$10B' NFT figure vs 2025 sales volume", "«Сейчас ~$10 млрд» из репозитория к объёму продаж 2025",
     "C04 / R9-005", "x", "The claim is about 1.8 times the 2025 figure; it is close to the 2024 values instead.", "Заявление примерно в 1,8 раза выше цифры 2025 года; оно близко к значениям 2024 года."),
    ("D55", "tokens_nft_crypto", "DERIVED", "QRL market capitalisation as share of total crypto market capitalisation", "Капитализация QRL как доля общей капитализации крипторынка",
     "R9-024 / R9-025 * 100", "%", "Same CoinGecko snapshot.", "Один снимок CoinGecko."),
    # --- commerce ------------------------------------------------------------------------------
    ("D56", "ecommerce_crowdfunding", "DERIVED", "Shopify revenue as share of GMV", "Выручка Shopify как доля GMV",
     "R9-041 / R9-039 * 100", "%", "Same 10-K. Shows why GMV must not be read as revenue.", "Тот же 10-K. Показывает, почему GMV нельзя читать как выручку."),
    ("D57", "ecommerce_crowdfunding", "DERIVED", "Shopify GMV growth, 2025 vs 2024", "Рост GMV Shopify, 2025 к 2024",
     "(R9-039 / R9-040 - 1) * 100", "%", "Same 10-K.", "Тот же 10-K."),
    ("D58", "ecommerce_crowdfunding", "DERIVED", "Etsy GMS per active seller per year", "GMS Etsy на одного активного продавца в год",
     "R9-043 * 1e6 / (R9-047 * 1e6)", "USD", "Consolidated GMS over Etsy-marketplace active sellers (same 10-K; slightly different perimeters).", "Консолидированный GMS к активным продавцам площадки Etsy (тот же 10-K; периметры слегка различаются)."),
    ("D59", "ecommerce_crowdfunding", "CLAIM CHECK", "Repository's base store scenario as a multiple of average Etsy GMS per active seller",
     "Базовый сценарий магазина из репозитория, кратность к среднему GMS активного продавца Etsy", "C16 / (R9-043 * 1e6 / (R9-047 * 1e6))", "x",
     "The base year-1 store scenario assumes sales about 90 times an average active Etsy seller.", "Базовый сценарий первого года предполагает продажи примерно в 90 раз выше среднего активного продавца Etsy."),
    ("D60", "ecommerce_crowdfunding", "CLAIM CHECK", "Oura's 2015 Kickstarter raise as a multiple of the upper end of the repository's base goal",
     "Сбор Oura на Kickstarter (2015), кратность к верхней границе базовой цели из репозитория", "R9-055 / C07.hi", "x",
     "One successful comparable, not a distribution; the Kickstarter statistics by category could not be opened.", "Один успешный пример, не распределение; статистику Kickstarter по категориям открыть не удалось."),
    # --- round 2 --------------------------------------------------------------------------------
    ("D61", "vertical_farming", "DERIVED", "Spread between two agency estimates of the vertical-farming market, 2025",
     "Разброс двух оценок агентств рынка вертикальных ферм, 2025", "R10-024 / R10-022", "x",
     "Same year, two agencies; definitions not harmonised.", "Один год, два агентства; определения не согласованы."),
    ("D62", "agri_inputs", "DERIVED", "Spread between two agency estimates of the biostimulants market, 2025",
     "Разброс двух оценок агентств рынка биостимуляторов, 2025", "R10-009 / R10-012", "x",
     "Same year, two agencies; definitions not harmonised.", "Один год, два агентства; определения не согласованы."),
    ("D63", "wellness_corporate", "DERIVED", "ZOE group revenue change, year to Aug 2025 vs year to Aug 2024",
     "Изменение выручки группы ZOE: год по август 2025 к году по август 2024", "(R12-023 - R12-024) / R12-024 * 100", "%",
     "Same statutory accounts, same definition.", "Одна и та же отчётность, одно определение."),
    ("D64", "cognitive_wearables_crystals", "DERIVED", "Oura revenue growth, fiscal 2025 vs fiscal 2024",
     "Рост выручки Oura: 2025 ф. г. к 2024 ф. г.", "(R12-014 - R12-015) / R12-015 * 100", "%",
     "Both from the same S-1/A registration statement.", "Обе цифры из одной регистрационной формы S-1/A."),
    ("D65", "cognitive_wearables_crystals", "DERIVED", "Oura membership revenue as share of total revenue, fiscal 2025",
     "Доля выручки от подписки в выручке Oura, 2025 ф. г.", "R12-018 / R12-014 * 100", "%",
     "Same filing, same year.", "Одна отчётность, один год."),
    ("D66", "cognitive_wearables_crystals", "CLAIM CHECK", "DAAT Crystal stated price as a multiple of the Sens.ai headset price",
     "Заявленная цена DAAT Crystal, кратность к цене гарнитуры Sens.ai", "C09 / R12-004", "x",
     "List prices of different products; not like-for-like.", "Прайсовые цены разных продуктов; не сопоставимые один к одному."),
    ("D67", "cognitive_wearables_crystals", "CLAIM CHECK", "DAAT Crystal stated price as a multiple of the Healy Pro 'from' price",
     "Заявленная цена DAAT Crystal, кратность к цене «от» Healy Pro", "C09 / R12-007", "x",
     "Healy is a frequency device sold with wellness positioning; not like-for-like.", "Healy — частотное устройство с велнес-позиционированием; не сопоставимо один к одному."),
    ("D68", "ecommerce_crowdfunding", "CLAIM CHECK", "Neuroon's Kickstarter raise as a multiple of the upper end of the repository's base goal",
     "Сбор Neuroon на Kickstarter, кратность к верхней границе базовой цели из репозитория", "R12-039 / C07.hi", "x",
     "One campaign, not a distribution; delivery came about two years after the campaign closed.", "Одна кампания, не распределение; поставка — примерно через два года после закрытия кампании."),
    ("D69", "mushrooms_mycoprotein", "DERIVED", "Marlow Foods (Quorn) operating margin, 2025",
     "Операционная маржа Marlow Foods (Quorn), 2025", "R10-054 / R10-052 * 100", "%",
     "Same statutory accounts (scanned filing, read by OCR).", "Одна отчётность (сканированный документ, прочитан через OCR)."),
    ("D70", "aquaculture_caviar", "DERIVED", "CIC global caviar sales volume, 2025 as a multiple of 2020",
     "Мировой объём продаж икры по CIC: 2025 год, кратность к 2020", "R15-039 / R15-040", "x",
     "Same consultant series printed in the HKEX listing document.", "Один ряд консультанта из листингового документа на HKEX."),
    ("D71", "digital_media_ads", "DERIVED", "Internet services as share of the Russian advertising market, 2025 (AKAR)",
     "Доля интернет-сервисов в российском рекламном рынке, 2025 (АКАР)", "R14-002 / R14-001 * 100", "%",
     "Same AKAR table, same year.", "Одна таблица АКАР, один год."),
    ("D72", "wound_care", "DERIVED", "Wound Care as share of Mölnlycke group revenue, 2025",
     "Доля Wound Care в выручке группы Mölnlycke, 2025", "R11-023 / R11-024 * 100", "%",
     "Same annual report segment table.", "Одна сегментная таблица годового отчёта."),
    ("D73", "pharma", "DERIVED", "Capitalised cost of a new drug including failures as a multiple of the development-only cost",
     "Капитализированная стоимость нового препарата с учётом неудач, кратность к стоимости одной разработки", "R13-021 / R13-019", "x",
     "Same study, same dollar year.", "Одно исследование, один год цен."),
    ("D74", "defense_rd", "DERIVED", "SBIR/STTR Phase I plus Phase II award limits without waiver",
     "Сумма лимитов SBIR/STTR фаз I и II без исключения SBA", "(R11-001 + R11-002) / 1e6", "USD million",
     "Upper bound per project under the standard limits; eligibility requires majority US ownership (see the ownership row).",
     "Верхняя граница на проект при стандартных лимитах; для участия требуется контрольная собственность граждан или резидентов США (см. строку о собственности)."),
    # --- scenarios -----------------------------------------------------------------------------
    ("S01", "scholarly_publishing", "SCENARIO", "ASRP.science APC revenue at the OpenAPC average, low / base / high article counts",
     "Выручка ASRP.science от APC по среднему OpenAPC при низком / базовом / высоком числе статей",
     "[A01.lo * R7-070 / R7-069, A01.base * R7-070 / R7-069, A01.hi * R7-070 / R7-069]", "EUR per year",
     "Upper bound on price: the average is paid to indexed journals; a non-indexed journal has no evidenced pricing power.",
     "Верхняя граница по цене: средний APC платят индексируемым журналам; у неиндексируемого журнала ценовая сила не подтверждена."),
    ("S02", "education_online", "SCENARIO", "Arcanum12th subscription revenue at Gaia's revenue per member, low / base / high member counts",
     "Выручка Arcanum12th от подписки при выручке Gaia на подписчика, низкое / базовое / высокое число участников",
     "[A02.lo * R7-036 * 1e6 / R7-037, A02.base * R7-036 * 1e6 / R7-037, A02.hi * R7-036 * 1e6 / R7-037]", "USD per year",
     "Gaia is the closest listed comparable; member counts are assumptions.", "Gaia — ближайший публичный аналог; число участников — допущение."),
    ("S03", "digital_media_ads", "SCENARIO", "Affiliate commission at the Amazon Associates books rate, low / base / high driven sales",
     "Партнёрская комиссия по ставке Amazon Associates для книг при низком / базовом / высоком объёме продаж",
     "[A03.lo * R7-006 / 100, A03.base * R7-006 / 100, A03.hi * R7-006 / 100]", "USD per year",
     "Rate is from the official table; the driven sales volume is an assumption.", "Ставка — из официальной таблицы; объём приведённых продаж — допущение."),
    ("S04", "sleep_dream_economy", "SCENARIO", "Repository 'ASRP-reachable' sleep-retail slice recomputed on its own inputs (low × low, high × high)",
     "«Достижимый для ASRP» срез ритейла сна из репозитория, пересчёт по его же вводным (мин × мин, макс × макс)",
     "[C10.lo * 1e9 * C11.lo / 100, C10.hi * 1e9 * C11.hi / 100]", "USD per year",
     "Arithmetic on the repository's own JSON. Compare with the repository's base revenue line for media + affiliate ($10–50K): the two differ by two to three orders of magnitude.",
     "Арифметика по JSON самого репозитория. Сравните с базовой строкой выручки медиа + партнёрки ($10–50 тыс.): расхождение на два–три порядка."),
    ("S05", "sleep_dream_economy", "SCENARIO", "Same reachable percentages applied to the sourced range (GWI segment … Mordor sleep aids)",
     "Те же проценты «достижимости», применённые к диапазону из источников (сегмент GWI … Mordor, средства для сна)",
     "[R8-037 * 1e9 * C11.lo / 100, R8-034 * 1e9 * C11.hi / 100]", "USD per year",
     "The percentages are the repository's judgement, not evidence; shown only to expose the scale they imply.", "Проценты — суждение репозитория, не данные; показано лишь, чтобы раскрыть подразумеваемый масштаб."),
    ("S06", "tokens_nft_crypto", "SCENARIO", "Repository NFT 'reachable' percentages applied to 2025 NFT sales volume",
     "Проценты «достижимости» NFT из репозитория, применённые к объёму продаж NFT за 2025",
     "[R9-005 * 1e9 * C13.lo / 100, R9-005 * 1e9 * C13.hi / 100]", "USD per year",
     "Sales volume is traded value (GMV-like), not marketplace revenue; at OpenSea's 1% fee the revenue pool is a hundredth of it.",
     "Объём продаж — стоимость сделок (аналог GMV), не выручка площадок; при комиссии OpenSea 1% пул выручки в сто раз меньше."),
    ("S07", "tokens_nft_crypto", "SCENARIO", "Marketplace fee pool implied by 2025 NFT sales volume at OpenSea's fee",
     "Пул комиссий площадок, следующий из объёма продаж NFT за 2025 при комиссии OpenSea",
     "R9-005 * 1e9 * R9-013 / 100", "USD per year", "Illustrative: applies one marketplace's current fee to the whole market's volume.", "Иллюстрация: текущая комиссия одной площадки применена к объёму всего рынка."),
    ("S08", "ecommerce_crowdfunding", "SCENARIO", "Net proceeds of the repository's base crowdfunding goal after the Kickstarter platform fee",
     "Чистые поступления по базовой цели краудфандинга из репозитория после комиссии Kickstarter",
     "[C07.lo * (1 - R9-052 / 100), C07.hi * (1 - R9-052 / 100)]", "USD", "Before payment processing, production, fulfilment and tax. The fee row is SECONDARY.", "До комиссии за платежи, производства, доставки и налогов. Строка комиссии — SECONDARY."),
    ("S09", "premium_chocolate", "CLAIM CHECK", "Stated chocolate price per 100 g vs To'ak Signature per 100 g",
     "Заявленная цена шоколада за 100 г к цене To'ak Signature за 100 г", "(C08 / 80 * 100) / (R4-108 / 50 * 100)", "x",
     "The stated EUR 50 / 80 g bar sits below the most expensive collector chocolate found and far above ordinary premium bars.", "Заявленная плитка EUR 50 / 80 г дешевле самого дорогого найденного коллекционного шоколада и намного дороже обычных премиальных плиток."),
]


def _env():
    v, st = {}, {}
    for i, r in md.figures().items():
        st[i] = r["status"]
        n = md.num(r)
        if n is not None:
            v[i] = n
        for k, c in ((".lo", "value_low"), (".hi", "value_high")):
            try:
                v[i + k] = float(r[c])
            except (TypeError, ValueError):
                pass
    for r in md.load("MARKET_REPO_CLAIMS.csv"):
        st[r["id"]] = "REPOSITORY CLAIM"
        for k, c in (("", "value"), (".lo", "value_low"), (".hi", "value_high")):
            if r[c] != "":
                v[r["id"] + k] = float(r[c])
    for r in md.load("MARKET_SCENARIO_ASSUMPTIONS.csv"):
        st[r["id"]] = "ASSUMPTION"
        for k, c in ((".lo", "value_low"), (".base", "value_base"), (".hi", "value_high")):
            v[r["id"] + k] = float(r[c])
    return v, st


TOKEN = re.compile(r"\b([RCA]\d{0,2}-?\d+(?:\.(?:lo|hi|base))?)\b")


def fmt(x):
    if isinstance(x, list):
        return " … ".join(fmt(i) for i in x)
    ax = abs(x)
    if ax >= 1000:
        return "{:,.0f}".format(x)
    if ax >= 100:
        return "%.0f" % x
    if ax >= 10:
        return "%.1f" % x
    return "%.2f" % x


def build():
    v, st = _env()
    out, skipped = [], []
    for sid, market, kind, len_, lru, formula, unit, nen, nru in SPECS:
        toks = TOKEN.findall(formula)
        missing = [t for t in toks if t not in v]
        if missing:
            skipped.append((sid, missing))
            continue
        expr = TOKEN.sub(lambda m: "v[%r]" % m.group(1), formula)
        val = eval(expr, {"__builtins__": {}}, {"v": v})  # formulas are the literals above
        inputs = "; ".join("%s=%s" % (t, ("%g" % v[t])) for t in dict.fromkeys(toks))
        stat = "; ".join(sorted({st[t.split(".")[0]] for t in toks}))
        out.append(dict(id=sid, market_id=market, kind=kind, label_en=len_, label_ru=lru, formula=formula, inputs=inputs,
                        value=fmt(val), unit=unit, input_statuses=stat, note_en=nen, note_ru=nru))
    md.save("MARKET_DERIVED.csv", COLS, out)
    for sid, missing in skipped:
        print("SKIPPED %s: missing input %s" % (sid, ", ".join(missing)))
    print("derived rows: %d (skipped %d)" % (len(out), len(skipped)))
    return out


if __name__ == "__main__":
    build()
