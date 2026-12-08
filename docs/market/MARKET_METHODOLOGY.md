**English | [Русский](MARKET_METHODOLOGY.ru.md)**

[← ASRP Ecosystem](../../README.md) · [Documentation index](../README.md) · [Market analysis hub](../MARKET_ANALYSIS.md)

<div align="center">

# ASRP Ecosystem — Market Analysis: Methodology and Comparability Rules

</div>

## 1. The evidence rule

A figure is in this analysis only if it was fetched from a real source during this work (retrieval dates 2026-12-07 and 2026-12-08, recorded per row), and the sentence or table cell that prints it is stored verbatim in [`data/MARKET_SOURCE_CACHE.csv`](data/MARKET_SOURCE_CACHE.csv) together with the URL, the page or section, the source date and the retrieval date. Model memory is not a source. Figures that already stand in this repository ([Target markets](../TARGET_MARKETS.md), [Valuation](../VALUATION.md), `docs/valuation/data/`) are the project's statements; they enter the analysis only as claims to be checked ([`data/MARKET_REPO_CLAIMS.csv`](data/MARKET_REPO_CLAIMS.csv)), never as market data.

When a source would not open (HTTP 403, paywall, bot wall), the figure is either recorded as SECONDARY from a press copy or search excerpt that did open, or it is left out and logged in [`data/MARKET_GAPS.csv`](data/MARKET_GAPS.csv). No approximate value is substituted. A gap is an acceptable result; an invented number is not.

## 2. Registers

| File | One row is | Key columns |
|---|---|---|
| [`MARKET_REGISTRY.csv`](data/MARKET_REGISTRY.csv) | a market | group (vertical / ecosystem), depth tier, ASRP component, where the repository names it, anchor row |
| [`MARKET_SOURCE_CACHE.csv`](data/MARKET_SOURCE_CACHE.csv) | a figure or a regulatory fact | value, value as printed, unit, period, basis, scope, URL, locator, source date, retrieval date, verbatim quote, access mode, status |
| [`MARKET_PLAYERS.csv`](data/MARKET_PLAYERS.csv) | a key player in a market | role, whether TARGET_MARKETS names it, one sourced fact, quote, status |
| [`MARKET_GAPS.csv`](data/MARKET_GAPS.csv) | something sought and not established | what was sought, what was tried and how it failed, result |
| [`MARKET_VIEWS.csv`](data/MARKET_VIEWS.csv) | a sourced position on a market held by a named party | stance (bull / bear / mixed), who holds it, a neutral one-sentence statement, verbatim quote, status |
| [`MARKET_SECONDARY_RECHECK.csv`](data/MARKET_SECONDARY_RECHECK.csv) | a SECONDARY figure row that could not be confirmed in its primary source | what was tried and how it failed |
| [`MARKET_REPO_CLAIMS.csv`](data/MARKET_REPO_CLAIMS.csv) | a figure the repository itself states | file, quote, value |
| [`MARKET_SCENARIO_ASSUMPTIONS.csv`](data/MARKET_SCENARIO_ASSUMPTIONS.csv) | an assumption used by a scenario | low / base / high, basis |
| [`MARKET_DERIVED.csv`](data/MARKET_DERIVED.csv) | a computed figure | formula over register ids, inputs, result, statuses of the inputs |
| [`MARKET_VERIFICATION_LOG.csv`](data/MARKET_VERIFICATION_LOG.csv) | one independent re-check of a VERIFIED row or of an opposing view (two rounds) | verdict, action taken, URL actually read, evidence |
| [`MARKET_TRANSLATIONS_RU.csv`](data/MARKET_TRANSLATIONS_RU.csv) | a Russian rendering of a descriptive cell | id, field, text (quotes are never translated) |

## 3. Status vocabulary

The vocabulary is the one used by the ASRP.art market section (its `MARKET_METHODOLOGY.md`, §6).

| Status | Meaning here |
|---|---|
| **VERIFIED** | A primary or official source (statistics, company filing or the organisation's own page, regulator, a report by an association or non-profit that publishes its method) was opened and the quote read in it — and an independent verifier re-opened the source and found the quote, the value, the unit and the scope consistent. |
| **SECONDARY** | Press, an aggregator, a mirror or distributor copy of a company release, or a search-engine excerpt of an official page that blocked retrieval. |
| **THIRD-PARTY ESTIMATE** | A market-size or forecast figure from a paid research agency, consultancy or bank. The page was opened and the quote read, but the method is not public. Also used when an official body merely relays such a figure. |
| **PUBLIC BUT OLD** | A primary source, but the data are from 2022 or earlier and nothing newer was found. |
| **DERIVED — COMPATIBLE DENOMINATOR** | Computed by `tools/market_derive.py` from rows that share source and scope. In `MARKET_DERIVED.csv` this is `kind = DERIVED`. |
| **NOT DISCLOSED** | The company's official material was checked and the metric is not published. No value. |
| **NOT COMPARABLE** | Numbers that must not be set against each other (see §4). Used in the text, not as a row status. |
| **CONTRACTUAL** | Terms that hold only under a contract. Not used in this edition. |
| **UNKNOWN** | Sought and not found or not openable. No value; listed among the gaps. |

**Independent verification.** Every row marked VERIFIED, in both research rounds, was re-checked by a separate verifier that re-opened the source and tried to refute the row; so was every row of the opposing-views register. Rows that failed were removed or downgraded; rows that passed with a corrected field carry the correction. Every verdict is in [`MARKET_VERIFICATION_LOG.csv`](data/MARKET_VERIFICATION_LOG.csv). SECONDARY and THIRD-PARTY ESTIMATE figure rows were not re-verified: their status already says that the number is not established. In the second round a separate pass tried to confirm each round-one SECONDARY row in its primary source; rows confirmed were raised to VERIFIED and then re-checked like any other, and the rest are listed with what was tried in [`MARKET_SECONDARY_RECHECK.csv`](data/MARKET_SECONDARY_RECHECK.csv). Statuses in `MARKET_PLAYERS.csv` (qualitative facts about companies) were assigned by the researchers and were not part of the independent re-check.

**Opposing views.** `MARKET_VIEWS.csv` holds positions, not facts about the market: what a regulator, a review, an industry body or a company says about where a market is going or whether a product class works. A view is recorded with the party that holds it, a verbatim quote and a neutral one-sentence statement that contains no number absent from the quote. The pages show optimistic and sceptical positions side by side and do not adjudicate; weighing them is done only under *Implications*, which is judgement. Which positions were recorded was the researchers' choice, so the register is not a survey of opinion, and a market with a single stance means only that one was found.

## 4. What must not be compared

| Basis of a number | What it is | Never |
|---|---|---|
| **Market size estimate** | Someone's estimate of annual sales in a defined market | average two agencies; mix base years |
| **Company or segment revenue** | What one company booked; the segment is usually wider than the market in question | divide by a market estimate and call it market share |
| **GMV / traded volume** | Value of goods or contracts passing through a platform | read as revenue (Shopify's revenue is about 3% of its GMV, row D56) |
| **Funding raised / investment flow** | Capital put into companies | read as sales or as market size |
| **Budget** | Money appropriated to a programme | read as contracts available to a newcomer |
| **Production volume, counts, prices** | Physical or unit data | convert into a market value without a sourced price |
| **Forecast** | A projection | treat as a fact |

Overlapping categories are never added: the online channel of the art market sits inside dealer and auction sales; sectors of the wellness economy overlap with health care and food; "probiotics" as all products and "probiotic supplements" are different scopes; the same company can appear in two markets (Abbott, dsm-firmenich, Herbalife) and its revenue is not counted twice.

When two agencies size the same market, both are kept and the spread is computed (rows `D07`–`D19`, `D49`). A spread above about 2× means the two definitions differ, and neither figure is used as a TAM.

## 5. Facts and scenarios

Three kinds of derived rows are kept apart in [`MARKET_DERIVED.csv`](data/MARKET_DERIVED.csv) and on the pages:

- **DERIVED** — arithmetic on sourced rows (shares, changes, spreads);
- **CLAIM CHECK** — a repository claim set against a sourced row;
- **SCENARIO** — anything that uses an assumption (`A…`) or a repository model input (`C…`). TAM / SAM / SOM statements and all "implications for ASRP" are scenarios or judgement and are labelled as such.

A serviceable market (SAM) is computed only where a sourced filter exists, and an obtainable revenue (SOM) only where there is a sourced unit price and an explicit volume assumption. For the B2B verticals (licensing a growth-modulation technology to producers) neither exists yet — there is no price, no pilot and no independent validation — so SAM and SOM are stated as **not computable** rather than guessed.

## 6. Depth

Depth follows two things: how close the market is to a product ASRP actually states it sells or plans to sell next, and how much primary data is public. Markets marked *core* carry company filings, regulatory routes and at least two independent size estimates where they exist; markets marked *context* carry the frame only. The work ran in two rounds: the first built the registers, the second returned to every market for primary filings behind press-relayed figures, regulatory and eligibility rules, price comparables, the Russian-language market and opposing views.

## 7. Reproducing

```
python3 tools/market_data.py            # validate the registers
python3 tools/market_derive.py          # recompute MARKET_DERIVED.csv
python3 tools/gen_market_figures.py     # regenerate docs/assets/market/*.svg and *.png
python3 tools/build_market_pages.py     # regenerate the market pages and hub tables
python3 tools/market_audit.py           # every number in the narrative and on figures maps to a register row
python3 -m unittest discover -s tests   # includes tests/test_market.py
```

## 8. Known limits

- Sources were read by automated fetch. Several official sites refuse it (census.gov, the US defence budget and DARPA sites, kickstarter.com, the NFT trackers, many investor-relations pages and newswires). A refusal was left alone: the figure stays SECONDARY, or becomes a gap, although a primary document exists.
- The web-search allowance ran out during the first round; the second round returned to the affected markets, and what is still missing is listed as gaps.
- Two company accounts (Marlow Foods, ZOE) are scanned filings read by OCR, and some long quotes from sec.gov were read in fragments; the rows say so.
- Live pages (prices, platform dashboards, PubMed counts, crypto market data) are snapshots of their retrieval date and will drift.
- Research agencies do not publish their methods; their figures are shown as ranges and never used as the base of a scenario without saying so.
