**English | [Русский](README.ru.md)**

[← ASRP Ecosystem](../README.md)

<div align="center">

# ASRP Ecosystem — Documentation Index

</div>

Detail pages behind the [front-page README](../README.md). Statuses and figures are as of 2026-Q2 unless a date is given, and are stated by the project. Every page has a Russian twin (`*.ru.md`).

---

## Pages

| | Page |
|---|---|
| <img src="assets/icons/ecosystem.svg" width="30" alt=""> | [Ecosystem map and component status](ECOSYSTEM.md)<br>About, strategic thesis, core clusters, ecosystem map, component status, GMS meta-cluster, research repositories |
| <img src="assets/icons/research.svg" width="30" alt=""> | [Research, patents and accreditations](RESEARCH_AND_IP.md)<br>Scientific whitepapers, research and patents portfolio, accreditations and credentials, epochs timeline |
| <img src="assets/icons/team.svg" width="30" alt=""> | [Leadership team](TEAM.md)<br>Leadership team |
| <img src="assets/icons/legal.svg" width="30" alt=""> | [Legal entities and registry verification](LEGAL_ENTITIES.md)<br>Florida LLC, Kazakhstan LLP, ownership / UBO disclaimer |
| <img src="assets/icons/money.svg" width="30" alt=""> | [Paths to money: research tracks](PATHS_TO_MONEY_RESEARCH.md)<br>UAP reverse engineering, blood plasma / hyperbolic biomed, agricultural study, GFS |
| <img src="assets/icons/products.svg" width="30" alt=""> | [Paths to money: products and platforms](PATHS_TO_MONEY_PRODUCTS.md)<br>ASRP.art, ASRP.drift, ASRP.media, Arcanum12th, cross-promotion pattern, ASRP.dance, ASRP.fashion, DAAT Crystals, GMS → Banchenko-Market |
| <img src="assets/icons/money.svg" width="30" alt=""> | [Potential valuation and funding forecast](VALUATION.md)<br>headline: measured $1.95M grand (repos $1.81M + web $141K) · human-team $2.62M · base $4–6M / upside $10–22M, subsystem map incl. sibling repositories, methodologies, annual revenue model, tender pipeline, crowdfunding forecast, uplift ladder, frontier options, caveats, sources |
| <img src="assets/icons/track.svg" width="30" alt=""> | [Track record and case studies](TRACK_RECORD.md)<br>Track record and case studies (nine cases) |
| <img src="assets/icons/outreach.svg" width="30" alt=""> | [Outreach dynamics](OUTREACH.md)<br>Engagement strategy, NSWC IHD, Cortical Labs, Stanford / Nolan Lab, investor outreach log |
| <img src="assets/icons/funding.svg" width="30" alt=""> | [Funding sources and patrons](FUNDING.md)<br>Funding sources, funding stack, current patrons, support |
| <img src="assets/icons/media.svg" width="30" alt=""> | [Media strategy and distribution channels](MEDIA_AND_CHANNELS.md)<br>Frequency ladder, media strategy, distribution channels, press mentions |
| <img src="assets/icons/markets.svg" width="30" alt=""> | [Target markets and outreach targets](TARGET_MARKETS.md)<br>Target markets and outreach |
| <img src="assets/icons/markets.svg" width="30" alt=""> | [Market analysis](MARKET_ANALYSIS.md)<br>hub with the entry points below, 30 per-market pages; all figures from external sources |
| | ↳ [Findings](market/FINDINGS.md) · sixteen findings, each with the register ids behind it |
| | ↳ [Beyond market size](market/BEYOND_MARKET_SIZE.md) · demand, platform rules and channels, audiences, capital, legal risk, scheduled events to 2030 |
| | ↳ [Target verticals (index)](market/VERTICALS.md) · 14 vertical markets, one row each, linked to its page |
| | ↳ [Ecosystem directions (index)](market/ECOSYSTEM_DIRECTIONS.md) · 16 ecosystem-direction markets, one row each, linked to its page |
| | ↳ [Direction debates](market/DIRECTION_DEBATES.md) · arguments for and against each direction, side by side, with register ids |
| | ↳ [Product segments](market/PRODUCT_SEGMENTS.md) · each product beside adjacent buyers, channels, price points and missing data |
| | ↳ [Valuation reconciliation](market/VALUATION_RECONCILIATION.md) · market-facing assumptions of the valuation beside the evidence registers |
| | ↳ [Methodology](market/MARKET_METHODOLOGY.md) · evidence rule, status vocabulary, rebuild steps |
| | ↳ [Data registers](market/data/README.md) · register files: what a row is, row counts, key columns |
| | ↳ [Folder map](market/README.md) · the pages of the folder in groups |
| <img src="assets/icons/roadmap.svg" width="30" alt=""> | [Product and R&D rollout](ROADMAP.md)<br>Product and R&D rollout |
| <img src="assets/icons/products.svg" width="30" alt=""> | [Interactive money engine](assets/interactive/money-engine/index.html) · [TZ](MONEY_ENGINE_TZ.md)<br>Evidence-linked WebGL graph: school, consent, neurodata, publications, media, products, graduates, UAP, temporal engineering, grants, contracts and separate financial statuses |
| <img src="assets/icons/report.svg" width="30" alt=""> | [Agents sweep — repository recommendations](RECOMMENDATIONS.md)<br>per-repo findings, fixes and their valuation impact (17 repos, priorities) |
| <img src="assets/icons/terms.svg" width="30" alt=""> | [Partnerships, contacts and terms](PARTNERSHIPS_AND_TERMS.md)<br>Partnerships and contacts, important notes, license |

## Related material

| | Material |
|---|---|
| <img src="assets/icons/whitepaper.svg" width="30" alt=""> | [whitepaper/README.md](../whitepaper/README.md)<br>complete publication list, abstracts, authors, external scientific references |
| <img src="assets/icons/graph.svg" width="30" alt=""> | [graph/README.md](../graph/README.md) · [graph/MONEY_FLOW.md](../graph/MONEY_FLOW.md)<br>interactive graph, its data and generator; money-flow notes |
| <img src="assets/icons/archive.svg" width="30" alt=""> | [archive/](../archive/README_2026-11-17_pre-marketing-update.md)<br>earlier README version, kept for the record |

## Visual assets

`assets/banner/`, `assets/infographics/` and `assets/icons/` are generated by [`tools/build_visuals.py`](../tools/build_visuals.py) and are not edited by hand. The banner is a generated illustration, not a product screenshot; figures on the infographic are copied from [ECOSYSTEM.md](ECOSYSTEM.md). Diagrams in `assets/diagrams/` are generated by [`tools/build_diagrams.py`](../tools/build_diagrams.py) as separate English and Russian files; the original PNG versions are kept in [`../assets/diagrams/`](../assets/diagrams/).

## Reading on a phone

The repository is laid out to be read on a phone as well as on a desktop.

- **Figures.** Every figure has a portrait twin drawn for a narrow screen (`NAME-mobile.en.svg`, `NAME-mobile.ru.svg`, with PNG copies). Pages offer it on screens up to 600 px wide through `<picture>`; wider screens get the original. The twins are drawn from the same data as the originals by [`tools/gen_mobile_figures.py`](../tools/gen_mobile_figures.py), and [`tools/mobile_pictures.py`](../tools/mobile_pictures.py) writes the `<picture>` markup.
- **Tables.** Tables are kept to two or three columns, or written as lists of short entries, so that nothing scrolls sideways.
- **Check.** [`tools/mobile_audit.py`](../tools/mobile_audit.py) lays every page out at 390 px in a local approximation of GitHub's rendering and reports tables and code blocks that scroll sideways and pictures whose text is too small; the result is in [`qa/mobile_audit.md`](qa/mobile_audit.md). [`VALUATION.md`](VALUATION.md) is kept as it was: its wide tables and its figures are the originals (the README shows the phone twins of those figures).
- **Folded lists.** On the market pages the long lists of register entries (figures, key players, opposing views, data gaps) show their first five entries and fold the rest; tap the line that starts "Remaining" to open it. The browser's find-in-page does not search a folded list until it is opened.
