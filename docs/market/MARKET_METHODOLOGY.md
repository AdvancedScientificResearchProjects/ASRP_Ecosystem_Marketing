**English | [Русский](MARKET_METHODOLOGY.ru.md)** <!-- nav:start -->

[ASRP ecosystem](../../README.md) → [For partners and patrons](../sections/PARTNERS_AND_PATRONS.md) → [Market analysis hub](../MARKET_ANALYSIS.md) → **Methodology**

<div align="center">

# ASRP Ecosystem — Market Analysis: Methodology and Comparability Rules

</div>

<picture><source media="(max-width: 600px)" srcset="../assets/sections/header-market-market-methodology-mobile.en.svg"><img src="../assets/sections/header-market-market-methodology.en.svg" width="100%" alt="The period and unit are known. Before comparing the figures, we also need to establish what each figure covers."></picture>

*The period and unit are known. Before comparing the figures, we also need to establish what each figure covers.*

This page states the rules of the analysis: the evidence rule, the register files, the status vocabulary and the steps that rebuild every page. It is for reviewers who want to check how a figure reached a page. Each register file is described in [data/README.md](data/README.md).

**On this page**

- [1. The evidence rule](#1-the-evidence-rule)
- [2. Registers](#2-registers)
- [3. Status vocabulary](#3-status-vocabulary)
- [4. What must not be compared](#4-what-must-not-be-compared)
- [5. Facts and scenarios](#5-facts-and-scenarios)
- [6. Depth](#6-depth)
- [7. Reproducing](#7-reproducing)
- [8. Known limits](#8-known-limits)

<!-- nav:end -->

## 1. The evidence rule

A figure is in this analysis only if it was fetched from a real source during this work (retrieval dates 2026-12-07 and 2026-12-08, recorded per row), and the sentence or table cell that prints it is stored verbatim in [`data/MARKET_SOURCE_CACHE.csv`](data/MARKET_SOURCE_CACHE.csv) together with the URL, the page or section, the source date and the retrieval date. Model memory is not a source. Figures that already stand in this repository ([Target markets](../TARGET_MARKETS.md), [Valuation](../VALUATION.md), `docs/valuation/data/`) are the project's statements; they enter the analysis only as claims to be checked ([`data/MARKET_REPO_CLAIMS.csv`](data/MARKET_REPO_CLAIMS.csv)), never as market data.

When a source would not open (HTTP 403, paywall, bot wall), the figure is either recorded as SECONDARY from a press copy or search excerpt that did open, or it is left out and logged in [`data/MARKET_GAPS.csv`](data/MARKET_GAPS.csv). No approximate value is substituted. A gap is an acceptable result; an invented number is not.

## 2. Registers

[`MARKET_REGISTRY.csv`](data/MARKET_REGISTRY.csv)

- *One row is:* a market
- *Key columns:* group (vertical / ecosystem), depth tier, ASRP component, where the repository names it, anchor row

[`MARKET_SOURCE_CACHE.csv`](data/MARKET_SOURCE_CACHE.csv)

- *One row is:* a figure or a regulatory fact
- *Key columns:* value, value as printed, unit, period, basis, scope, URL, locator, source date, retrieval date, verbatim quote, access mode, status

[`MARKET_COMPANY_ACCOUNTS.csv`](data/MARKET_COMPANY_ACCOUNTS.csv)

- *One row is:* a company financial figure read from the SEC XBRL data
- *Key columns:* same columns as the figure register

[`MARKET_PLAYERS.csv`](data/MARKET_PLAYERS.csv)

- *One row is:* a key player in a market
- *Key columns:* role, whether TARGET_MARKETS names it, one sourced fact, quote, status

[`MARKET_GAPS.csv`](data/MARKET_GAPS.csv)

- *One row is:* something sought and not established
- *Key columns:* what was sought, what was tried and how it failed, result

[`MARKET_VIEWS.csv`](data/MARKET_VIEWS.csv)

- *One row is:* a sourced position on a market held by a named party
- *Key columns:* stance (bull / bear / mixed), who holds it, a neutral one-sentence statement, verbatim quote, status

[`MARKET_SECONDARY_RECHECK.csv`](data/MARKET_SECONDARY_RECHECK.csv)

- *One row is:* a SECONDARY figure row that could not be confirmed in its primary source
- *Key columns:* what was tried and how it failed

[`MARKET_REPO_CLAIMS.csv`](data/MARKET_REPO_CLAIMS.csv)

- *One row is:* a figure the repository itself states
- *Key columns:* file, quote, value, market, result of its check

[`MARKET_SCENARIO_ASSUMPTIONS.csv`](data/MARKET_SCENARIO_ASSUMPTIONS.csv)

- *One row is:* an assumption used by a scenario
- *Key columns:* low / base / high, basis

[`MARKET_DERIVED.csv`](data/MARKET_DERIVED.csv)

- *One row is:* a computed figure
- *Key columns:* formula over register ids, inputs, result, statuses of the inputs

[`MARKET_VERIFICATION_LOG.csv`](data/MARKET_VERIFICATION_LOG.csv)

- *One row is:* one independent re-check of a VERIFIED row or of an opposing view (two rounds)
- *Key columns:* verdict, action taken, URL actually read, evidence

[`MARKET_TRANSLATIONS_RU.csv`](data/MARKET_TRANSLATIONS_RU.csv)

- *One row is:* a Russian rendering of a descriptive cell
- *Key columns:* id, field, text (quotes are never translated)

### Tag columns

Four registers carry controlled tag columns so that scripts can count what free text would otherwise have to be read for. A tag only restates what the row's own verbatim quote and recorded fields (source type, locator, entity, basis, scope) already say; when they do not settle it, the tag takes its neutral value. `tools/market_data.py` rejects any value outside the vocabulary and any reference to a row that does not exist. The tags are counted in the [cross-market evidence matrix](data/MARKET_MATRIX.csv); they are not shown in the page tables.

`MARKET_SOURCE_CACHE.csv`, `MARKET_VIEWS.csv` · Column: `event_type`

- *Values:* `enforcement_order`, `settlement`, `warning_letter`, `rule`, `approval`, `court_ruling`, `insolvency`, `none`
- *Rule:* Set only when the quote, source type or locator shows that the row records such an event: an agency order or judgment, a settlement, an FDA (or similar) warning letter, the text of a statute, regulation, rulebook, final or proposed rule or published regulator guidance, a regulator's authorisation of a product, study or trading venue, a court ruling, a bankruptcy, Chapter 11 or administration. Rows are tagged, not events: one order quoted in two rows is two rows. Default `none`.

`MARKET_SOURCE_CACHE.csv` · Column: `level`

- *Values:* `market`, `segment`, `company`, `programme`, `product`, `other`
- *Rule:* What the number describes, read from entity, basis and scope. `market`: a market, sector or industry total (including a sub-market sized by an agency or association, a commodity price, a national statistic). `segment`: a reporting segment, division, business area or product category of one company. `company`: a whole company or group (revenue, profit, funding, valuation, customers). `programme`: a public programme, budget line or grant scheme and its rules. `product`: one product, service plan, campaign or price list item. `other`: regulatory text, study results, surveys, publication counts, or anything unclear. Default `other`.

`MARKET_PLAYERS.csv` · Column: `outcome`, `outcome_row`

- *Values:* `profitable`, `loss_making`, `bankrupt_or_ch11`, `acquired`, `restructuring`, `write_down`, `wound_down`, `operating_no_accounts`, `acquisition_agreed`, `unknown`
- *Rule:* A value other than `unknown` only when a register row with a verbatim quote states it for the same entity; `outcome_row` names that row (a figure row, a derived row, the player's own row, another player row of the same entity, or a row of the company accounts register). The player's free-text `fact` alone is not enough. `operating_no_accounts`: the row's evidence shows the company operating, and no profit or loss figure for it is in the registers; it is not a statement that the company files no accounts. `acquisition_agreed`: an acquisition or squeeze-out has been announced and no register row shows it completed. Profit or loss means a stated net or operating result (EBITDA is not used). Where several apply, the first in this order is recorded: `bankrupt_or_ch11`, `wound_down`, `acquired`, `loss_making`, `write_down`, `restructuring`, `profitable`. Default `unknown` with an empty `outcome_row`.

`MARKET_REPO_CLAIMS.csv` · Column: `market_id`, `check_result`, `check_rows`, `notes`

- *Values:* `market_id`: registry ids separated by `;`, or `n/a` with the reason in `notes`; `check_result`: `contradicted`, `unconfirmed`, `consistent`, `not_comparable`, `not_checked`
- *Rule:* `market_id` is the market of the derived rows that use the claim, otherwise the market the claim names; `n/a` for the project's own revenue lines that are not set against any market row. `check_result` is copied from what the derived rows, the gap rows and the hub's *Discrepancies* section already state; no new judgement is made, and a claim those do not settle is `not_checked`. `check_rows` lists the derived, scenario, figure and gap rows that carry the check (required unless `not_checked`).

### Company accounts register

[`MARKET_COMPANY_ACCOUNTS.csv`](data/MARKET_COMPANY_ACCOUNTS.csv) holds 1,413 company financial figures for 85 filers, counted by the SEC company number (CIK) in the source URL (US-listed companies, annual reports on Form 10-K or 10-K/A): revenue, gross profit, operating income (loss), research and development, selling, marketing, advertising and general expenses, impairment charges, and cash paid for business acquisitions. It has the same columns, vocabularies and row checks as `MARKET_SOURCE_CACHE.csv`; ids are unique across both files.

It is separate because it is bulk data. Each value was taken from the regulator's structured data (the SEC XBRL company-facts page of the filer, `data.sec.gov/api/xbrl/companyfacts/`), not from the text of the filing, so the `source_locator` gives the XBRL tag, period, form and accession number, and the `quote` is the JSON entry as the SEC prints it. The generated market pages and the matrix are still built from the main register only; the file is read by `tools/market_data.py` (row checks, id uniqueness, and the check that an `outcome_row` which names one of its rows exists), by `tools/market_audit.py` (the digits of its rows are accepted for the number check of the hub and of the argument pages) and by `tools/gen_market_figures.py` (its ids are counted on the figures, not listed in the manifest). Player outcomes point to its rows (43 of the players register's `outcome_row` values), and the hub, the findings, the direction debates, the product segments, the valuation page and the market pages cite its rows.

How each row was re-read: on 2026-12-08 the company-facts page was opened in a browser and the entry (tag, start and end date, form, accession number) was found and its raw value compared with the row; the row's value in USD million is that raw value divided by one million; the page was also checked for later-filed entries for the same period with a different value. Only rows with the verdict CONFIRMED are in the register, with status VERIFIED. Before this step the `metric` and `scope` wording was compared with the tag, and 221 rows were reworded to say what the tag says (for example `SellingExpense` is "selling expense", not "sales and marketing expense"; `AssetImpairmentCharges` is "asset impairment charges"); no duplicates (same filer, metric and period twice) and no segment or non-consolidated tags were found.

Left out: two rows whose browser re-read found a later-filed value for the same period that differs from the 10-K value (R20-463, Haemonetics, asset impairment charge, fiscal year to 2026-03-28: 86.5 million in the 10-K, 9.3 million in later 10-Q entries; R20-1066, Monster Beverage, goodwill impairment loss, 2024: 86.3 million in the 10-K, 0 in later 10-Q entries); the 53 collected rows that were not read from XBRL, which stay in the main register.

What is in the register now: 1,351 rows with ids `R20-…` and 62 with ids `R32-…` (32 filers); the notes of the `R32` rows say the value was read from the company-facts page in a browser and re-read by a second researcher on 2026-12-08. No row with an `R29` id is in this register, and no row of either register has an `R29` id and a company-facts URL; the files hold no record of XBRL rows from the `R29` collector waiting for a browser re-read.

### Second reading in a browser

[`MARKET_VERIFICATION_LOG.csv`](data/MARKET_VERIFICATION_LOG.csv) holds 2,600 rows, one independent re-check each of a row marked VERIFIED or of an opposing view; no id occurs twice. By verdict: CONFIRMED 1,824; CONFIRMED_WITH_CORRECTION 428; SOURCE_UNREACHABLE 299; NOT_PRIMARY 33; VALUE_MISMATCH 9; SCOPE_MISMATCH 4; QUOTE_NOT_FOUND 3.

The `action` column shows what followed each verdict. A confirmed row was kept: CONFIRMED, 1,789 kept as VERIFIED, 11 kept as SECONDARY, 3 kept as PUBLIC BUT OLD, 21 removed because the figure was a duplicate or unrelated to its market (the action says which); CONFIRMED_WITH_CORRECTION, 421 kept as VERIFIED with the corrected fields named in the action, 1 kept as PUBLIC BUT OLD with corrections, 4 kept as SECONDARY, 2 removed. A row whose value, scope or quote did not match was removed from the register: of the 16 rows with VALUE_MISMATCH, SCOPE_MISMATCH or QUOTE_NOT_FOUND, 13 were removed and 3 were kept after a correction or a browser re-read that confirmed it. A row whose source could not be opened (SOURCE_UNREACHABLE) was read again in a browser: of the 299, the action records a browser re-read for 288; 276 were then kept as VERIFIED (220 confirmed as they stood, 56 with a correction), 7 were downgraded to SECONDARY because the browser could not open the source either, and 5 were removed because the browser showed a mismatch; of the other 11, 5 were downgraded to SECONDARY, 4 removed as duplicates and 2 kept as SECONDARY. A row that was not the originator's own page (NOT_PRIMARY) was downgraded to SECONDARY (32 of 33; the other was kept as SECONDARY). No action in the log names THIRD-PARTY ESTIMATE as the status given to an unreachable row.

## 3. Status vocabulary

The vocabulary is the one used by the ASRP.art market section (its `MARKET_METHODOLOGY.md`, §6).

- **VERIFIED** — A primary or official source (statistics, company filing or the organisation's own page, regulator, a report by an association or non-profit that publishes its method) was opened and the quote read in it — and an independent verifier re-opened the source and found the quote, the value, the unit and the scope consistent.
- **SECONDARY** — Press, an aggregator, a mirror or distributor copy of a company release, or a search-engine excerpt of an official page that blocked retrieval.
- **THIRD-PARTY ESTIMATE** — A market-size or forecast figure from a paid research agency, consultancy or bank. The page was opened and the quote read, but the method is not public. Also used when an official body merely relays such a figure.
- **PUBLIC BUT OLD** — A primary source, but the data are from 2022 or earlier and nothing newer was found.
- **DERIVED — COMPATIBLE DENOMINATOR** — Computed by `tools/market_derive.py` from rows that share source and scope. In `MARKET_DERIVED.csv` this is `kind = DERIVED`.
- **NOT DISCLOSED** — The company's official material was checked and the metric is not published. No value.
- **NOT COMPARABLE** — Numbers that must not be set against each other (see §4). Used in the text, not as a row status.
- **CONTRACTUAL** — Terms that hold only under a contract. Not used in this edition.
- **UNKNOWN** — Sought and not found or not openable. No value; listed among the gaps.

**Independent verification.** Every row marked VERIFIED, in both research rounds, was re-checked by a separate verifier that re-opened the source and tried to refute the row; so was every row of the opposing-views register. Rows that failed were removed or downgraded; rows that passed with a corrected field carry the correction. Every verdict is in [`MARKET_VERIFICATION_LOG.csv`](data/MARKET_VERIFICATION_LOG.csv). SECONDARY and THIRD-PARTY ESTIMATE figure rows were not re-verified: their status already says that the number is not established. In the second round a separate pass tried to confirm each round-one SECONDARY row in its primary source; rows confirmed were raised to VERIFIED and then re-checked like any other, and the rest are listed with what was tried in [`MARKET_SECONDARY_RECHECK.csv`](data/MARKET_SECONDARY_RECHECK.csv). Statuses in `MARKET_PLAYERS.csv` (qualitative facts about companies) were assigned by the researchers and were not part of the independent re-check.

**Opposing views.** `MARKET_VIEWS.csv` holds positions, not facts about the market: what a regulator, a review, an industry body or a company says about where a market is going or whether a product class works. A view is recorded with the party that holds it, a verbatim quote and a neutral one-sentence statement that contains no number absent from the quote. The pages show optimistic and sceptical positions side by side and do not adjudicate; weighing them is done only under *Implications*, which is judgement. Which positions were recorded was the researchers' choice, so the register is not a survey of opinion, and a market with a single stance means only that one was found.

## 4. What must not be compared

| Basis of a number | What it is / Never |
|---|---|
| **Market size estimate** | Someone's estimate of annual sales in a defined market<br>**Never:** average two agencies; mix base years |
| **Company or segment revenue** | What one company booked; the segment is usually wider than the market in question<br>**Never:** divide by a market estimate and call it market share |
| **GMV / traded volume** | Value of goods or contracts passing through a platform<br>**Never:** read as revenue (Shopify's revenue is about 3% of its GMV, row D56) |
| **Funding raised / investment flow** | Capital put into companies<br>**Never:** read as sales or as market size |
| **Budget** | Money appropriated to a programme<br>**Never:** read as contracts available to a newcomer |
| **Production volume, counts, prices** | Physical or unit data<br>**Never:** convert into a market value without a sourced price |
| **Forecast** | A projection<br>**Never:** treat as a fact |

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
# validate the registers
python3 tools/market_data.py
# recompute MARKET_DERIVED.csv
python3 tools/market_derive.py
# regenerate docs/assets/market/*.svg
#   and *.png
python3 tools/gen_market_figures.py
# phone variants of the figures
#   (same data)
python3 tools/gen_mobile_figures.py
# regenerate the market pages and hub
#   tables
python3 tools/build_market_pages.py
# rebuild data/MARKET_MATRIX.csv (the
#   cross-market evidence matrix)
python3 tools/market_matrix.py
# <picture> markup on the pages
python3 tools/mobile_pictures.py
# every number in the narrative and on
#   figures maps to a register row
python3 tools/market_audit.py
# phone-width check,
#   docs/qa/mobile_audit.md
python3 tools/mobile_audit.py
# includes tests/test_market.py
python3 -m unittest discover -s tests
```

The outputs are the [cross-market evidence matrix](data/MARKET_MATRIX.csv), one page per market in `docs/market/markets/` (listed in the two indexes, [Target verticals](VERTICALS.md) and [Ecosystem directions](ECOSYSTEM_DIRECTIONS.md)), the generated tables of the [hub](../MARKET_ANALYSIS.md), the figures in `docs/assets/market/`, and the [data README](data/README.md), which describes every register file and how to rebuild it.

## 8. Known limits

- Sources were read by automated fetch. Several official sites refuse it (census.gov, the US defence budget and DARPA sites, kickstarter.com, the NFT trackers, many investor-relations pages and newswires). A refusal was left alone: the figure stays SECONDARY, or becomes a gap, although a primary document exists.
- The web-search allowance ran out during the first round; the second round returned to the affected markets, and what is still missing is listed as gaps.
- Two company accounts (Marlow Foods, ZOE) are scanned filings read by OCR, and some long quotes from sec.gov were read in fragments; the rows say so.
- Live pages (prices, platform dashboards, PubMed counts, crypto market data) are snapshots of their retrieval date and will drift.
- Research agencies do not publish their methods; their figures are shown as ranges and never used as the base of a scenario without saying so.

<!-- nav-footer:start -->

---

**Related:** [Market analysis hub](../MARKET_ANALYSIS.md) · [Folder map](README.md) · [Sixteen findings](FINDINGS.md) · [Beyond market size](BEYOND_MARKET_SIZE.md) · [Methodology](MARKET_METHODOLOGY.md) · [Direction debates](DIRECTION_DEBATES.md) · [Product segments](PRODUCT_SEGMENTS.md) · [Valuation reconciliation](VALUATION_RECONCILIATION.md) · [Data registers](data/README.md)

[↑ Back to top](#)

**Last updated:** 2026-12-30 · [EN](MARKET_METHODOLOGY.md) · [RU](MARKET_METHODOLOGY.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- nav-footer:end -->
