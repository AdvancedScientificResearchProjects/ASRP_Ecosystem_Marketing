**English | [Русский](VALUATION.ru.md)**

[ASRP ecosystem](../README.md) → [For partners and patrons](sections/PARTNERS_AND_PATRONS.md) → **Potential Valuation & Funding Forecast — v2**

# Potential Valuation & Funding Forecast — v2

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="assets/sections/header-valuation-mobile.en.svg"><img src="assets/sections/header-valuation.en.svg" width="100%" alt="The first step marks the baseline valuation. Dashed steps show scenarios including securing rights to AION and a first paid pilot."></picture>

*The first step marks the baseline valuation. Dashed steps show scenarios including securing rights to AION and a first paid pilot.*

<picture><source media="(max-width: 600px)" srcset="assets/sections/facts-valuation-mobile.en.svg"><img src="assets/sections/facts-valuation.en.svg" width="100%" alt="In short. A model: potential, not a price; 4 lenses: four different questions; Data: open, in files; Sources: listed at the end"></picture>

**On this page:** [Headline — what the ecosystem may be worth](#headline--what-the-ecosystem-may-be-worth) · [Money engine — 8 contours of revenue generation](#money-engine--8-contours-of-revenue-generation) · [Scope, standard of value and how to read the ranges](#scope-standard-of-value-and-how-to-read-the-ranges) · [How this valuation was produced](#how-this-valuation-was-produced) · [Methodologies applied](#methodologies-applied) · [Subsystem valuation map](#subsystem-valuation-map) · [Measured repository-by-repository valuation](#measured-repository-by-repository-valuation) · [Web properties (asrp.tech, asrp.science, asrp.media, arcanum12th.education)](#web-properties-asrptech-asrpscience-asrpmedia-arcanum12theducation) · [Aggregate scenarios](#aggregate-scenarios) · [Potential annual revenue (model, not statements)](#potential-annual-revenue-model-not-statements) · [Funding participation forecast — tenders, DARPA, Tesla, foundations](#funding-participation-forecast--tenders-darpa-tesla-foundations) · [Consciousness Economy — Banchenko Market, Kapusta & banner affiliate model](#consciousness-economy--banchenko-market-kapusta--banner-affiliate-model) · [ASRP.shop store potential (year-1 scenarios)](#asrpshop-store-potential-year-1-scenarios) · [Tenders and contract pipeline](#tenders-and-contract-pipeline) · [Crowdfunding forecast (Inspira-X)](#crowdfunding-forecast-inspira-x) · [ASRP.science journal valuation (dedicated view)](#asrpscience-journal-valuation-dedicated-view) · [Validation uplift scenarios (hyperbolic medicine / medicine of time)](#validation-uplift-scenarios-hyperbolic-medicine--medicine-of-time) · [Value growth path (modelled uplift ladder)](#value-growth-path-modelled-uplift-ladder) · [Frontier options outside the range](#frontier-options-outside-the-range) · [Evidence status](#evidence-status) · [Mandatory caveats](#mandatory-caveats) · [Machine-readable data (for AI analysis)](#machine-readable-data-for-ai-analysis) · [Sources](#sources) · [Where next](#where-next)

<!-- section-nav:end -->

## Headline — what the ecosystem may be worth

<picture><source media="(max-width: 600px)" srcset="assets/sections/open-valuation-mobile.en.svg"><img src="assets/sections/open-valuation.en.svg" width="100%" alt="Known assets form the base. Higher levels depend on future events. These are scenarios rather than market prices."></picture>

*Known assets form the base. Higher levels depend on future events. These are scenarios rather than market prices.*

**What this page is.** A transparent, methodology-based estimate of what the whole ASRP ecosystem could be
worth — every subsystem, computed where a live valuation model exists and ranged where only methods apply —
plus the tender pipeline and the crowdfunding forecast. **Most figures are potential, not realized.** <!-- claim:s-val-no-patent-no-customer -->No patent is granted yet, and no signed R&D licence, product customer contract or state contract is on file<!-- /claim:s-val-no-patent-no-customer -->
(contract engineering for outside clients is documented separately: [Contract engineering](CONTRACT_ENGINEERING.md)). This is
not a public offer. The one stated money event is owner-stated, not yet audited: **$38,240 of product
sales** (10 DAAT crystals at $3,500 as contracts/prepayments — three below full price, shipment pending —
plus 60 bars of 19-channel irradiated chocolate at €50). See [Stated product sales](#stated-product-sales-owner-disclosure).

![Ecosystem valuation dashboard](assets/infographics/valuation-dashboard.en.svg)

*Two disclosed cost bases. The market basis (AI-calibrated) is what a market participant would pay
today; the human-team nominal basis is what the same assets would have cost a human team without AI
(the staffing equivalent of the Agents Hierarchy, $122,731,000/year in its run of 27 December 2026 and
$114.7M/year in the run of 1 December 2026, is a third, even larger reference).
Neither is a market price: <!-- claim:s-val-no-revenue -->no revenue is booked on this page, no patent is granted, and no signed R&D licence, product customer contract or state contract is on file<!-- /claim:s-val-no-revenue -->;
contract engineering is documented [separately](CONTRACT_ENGINEERING.md).*

| Measure | Figure | Basis |
|---|---|---|
| **Computed asset core** (Agents Hierarchy + AION + 4 smaller assets) | **$1.28M at P50** ($0.49M–$2.22M at P10–P90) | live valuation models of the sibling repositories, 2026-12-01 — [Subsystems](#subsystem-valuation-map) |
| **Measured repository portfolio** (17 sibling repos + this one) | **$1.81M cost basis** ($1.03M newly measured this run) | `tools/ecosystem_valuation.py` across local clones — [Repo map](#measured-repository-by-repository-valuation) |
| **Web properties** (asrp.tech, asrp.science journal, asrp.media, arcanum12th.education) | **$140.7K** (content measured + platform analogies) | live crawl + named analogies — [Web](#web-properties-asrptech-asrpscience-asrpmedia-arcanum12theducation) |
| **Stated product orders and sales (owner, 2026-12-01)** | **$38,240** | 10 DAAT crystals × $3,500 (contracts/prepayments, shipping pending) + 60 chocolate bars × €50 — [Sales](#stated-product-sales-owner-disclosure) |
| Human-team nominal, repos (no AI discount) | **$2.62M** | COCOMO nominal, disclosed second basis — never summed into market value |
| **Ecosystem aggregate, base scenario** | **$4–6M** | scorecard mid + measured portfolio + patron validation — [Scenarios](#aggregate-scenarios) |
| **Ecosystem aggregate, upside** | **$10–22M** | only IF patents are granted AND B2G/B2B contracts land — conditional, not a forecast |
| Tender envelope, if a program is won | $5–25M per program | AAWSAP-class program-cost comparable — revenue over program years, **not** an asset value |
| Crowdfunding goal (Inspira-X, planned) | $50–250K base | comparable-campaign benchmark — [Crowdfunding](#crowdfunding-forecast-inspira-x) |
| Staffing equivalent of the Agents Hierarchy | $122,731,000/year | reference metric (what the same human team would cost) — **never added** to any value; run of 27 December 2026 (915 agents), was $114.7M/year in the run of 1 December 2026 |

> The scenario figures are the project's own model judgement ranges. They are not a transaction price and not an independent valuation.

### Stated product sales (owner disclosure)

| Product | Units × price | Stated amount | Status |
|---|---|---:|---|
| **DAAT Crystal** | 10 × $3,500 | **$35,000** | contracts/prepayments booked; **shipment pending**; 3 of 10 below full price / on prepayment terms; owner-stated, **NOT VERIFIED** |
| **19-channel irradiated chocolate** (80 g bar, lucid-dreaming practitioners) | 60 × €50 | **≈$3,240** (€3,000) | sold; owner-stated, **NOT VERIFIED** |
| **Total stated** | | **$38,240** | orders and sales as stated by the owner; the amount of funds received and of recognised revenue is not confirmed here; not audited, not in any financial statement |

### Four lenses — cost ≠ research ≠ capitalization ≠ sales

![Four lenses](assets/infographics/valuation-lenses.en.svg)

**These are four different questions and four different numbers; the lenses are never summed with
each other.** This page is organized so each section answers exactly one lens:

| Lens | Question | Where on this page |
|---|---|---|
| 1 · Project cost | What has been built? | [Subsystems](#subsystem-valuation-map) + [Repo map](#measured-repository-by-repository-valuation) + [Web](#web-properties-asrptech-asrpscience-asrpmedia-arcanum12theducation) |
| 2 · Research programs | What does research cost / what would contracts pay? | [Research rows](#subsystem-valuation-map) + [Tenders](#tenders-and-contract-pipeline) + [Validation scenarios](#validation-uplift-scenarios-hyperbolic-medicine--medicine-of-time) |
| 3 · Capitalization | What could it be worth? | [Aggregate scenarios](#aggregate-scenarios) + [Bridge](#capitalization-bridge--from-measured-floor-to-scenarios) |
| 4 · Sales forecast | What can the products earn? | [Stated sales](#stated-product-sales-owner-disclosure) + [Store potential](#asrpshop-store-potential-year-1-scenarios) + [Revenue model](#potential-annual-revenue-model-not-statements) |

Quick navigation inside this page: [Scope and reading](#scope-standard-of-value-and-how-to-read-the-ranges) ·
[How it was produced](#how-this-valuation-was-produced) · [Methods](#methodologies-applied) ·
[Subsystems](#subsystem-valuation-map) · [Repo map](#measured-repository-by-repository-valuation) · [Web](#web-properties-asrptech-asrpscience-asrpmedia-arcanum12theducation) · [Scenarios](#aggregate-scenarios) · [Revenue model](#potential-annual-revenue-model-not-statements) ·
[Sales](#stated-product-sales-owner-disclosure) · [Journal](#asrpscience-journal-valuation-dedicated-view) · [Validation](#validation-uplift-scenarios-hyperbolic-medicine--medicine-of-time) ·
[Tenders](#tenders-and-contract-pipeline) · [Funding forecast](#funding-participation-forecast--tenders-darpa-tesla-foundations) · [Consciousness Economy](#consciousness-economy--banchenko-market-kapusta--banner-affiliate-model) · [Crowdfunding](#crowdfunding-forecast-inspira-x) ·
[Uplift ladder](#value-growth-path-modelled-uplift-ladder) · [Frontier options](#frontier-options-outside-the-range) ·
[Evidence](#evidence-status) · [Caveats](#mandatory-caveats) · [Sources](#sources)

---

## Money engine — 8 contours of revenue generation

[Open official GitHub Pages app](https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/) · [source files](assets/interactive/money-engine/index.html)\n\n![ASRP money engine — evidence-linked ecosystem](assets/infographics/money-engine-v2.en.svg)\n\nStatic fallback: [system SVG](assets/infographics/money-engine-v2.en.svg) · [financial-flow SVG](assets/infographics/money-engine-financial.en.svg) · [financial-flow PNG](assets/infographics/money-engine-financial.en.png) · [JSON graph](valuation/data/money_engine_v2.json) · [financial edges](valuation/data/money_engine_financial_edges.json)

The ecosystem generates revenue through **eight closed loops**, each one a self-reinforcing cycle:

| # | Contour | Status | Year-1 revenue |
|---|---|---|---:|
| 1 | DAAT Crystal (product → censor → referral) | ● 10 sold | $35K stated |
| 2 | Journal → news → course → product | ● live | $10–100K |
| 3 | Banner affiliate → ASRP.shop | ● banners live; share of sales to the media ◐ dev | $10–50K |
| 4 | Dreams → GMS → GFS → forecast sales | ◐ dev | $50–250K |
| 5 | UAP → training → defence contract | 🎯 target | $5–25M/programme |
| 6 | Banchenko Market → NFT/Kapusta | ○ concept | $0–250K |
| 7 | Chocolate 19-ch (60 bars × €50) | ● 60 sold | $3.2K stated |
| 8 | Grants and foundations | ◐ pipeline | $372K EV |

Full specification: [MONEY_ENGINE_TZ.md](MONEY_ENGINE_TZ.md). Machine-readable: [money_engine_v2.json](valuation/data/money_engine_v2.json), [sources](valuation/data/money_engine_sources.json), [claims](valuation/data/money_engine_claims.json). The previous `money-engine-full` poster is retained as a historical rejected prototype; it is not the accepted interactive implementation.

## Scope, standard of value and how to read the ranges

| Item | Statement |
|---|---|
| Subject | The ASRP ecosystem as a set of intangible assets: computed software/agent assets in sibling repositories, the pending IP portfolio, research programs, education and audience, patron traction, commerce platforms, and the brand. |
| Standard of value | **IVS 104 market value** of intangible assets (IVS 210 approaches) — the same basis the sibling repositories use. Not fair value for reporting (ASC 820), not tax fair market value (Rev. Rul. 59-60), not a 409A or USPAP appraisal, not investment advice. |
| What P10 / P50 / P90 mean | Values from Monte Carlo: in 9 of 10 simulated futures the asset is worth more than **P10**; half of futures above **P50**; 1 of 10 above **P90**. The sibling models each ran 20,000 correlated scenarios. |
| Valuation date | 2026-12-01 for computed figures; this repository's own ranges are dated 2026-Q2 unless a date is given. |
| What is excluded | Future cash flows (except where the revenue model below says "assumption"), breakthrough-option value (kept outside the range, see [Frontier options](#frontier-options-outside-the-range)), and anything marked NOT VERIFIED in the evidence tables. |

## How this valuation was produced

The page was assembled with the **ASRP Agents Hierarchy** — the ecosystem's own agent organisation — using
two agent teams, the same split used in the sibling repositories:

- **Investment-analytics team** (`investment/`, `CROWDFUNDING_ANALYTICS_CORPS`,
  `REVIEW_AND_AUDIT_HIERARCHY`): sourced every number, applied the methods, ran the reconciliation, and
  audited the result against the "computed, never hand-written" rule;
- **Design & infographic team** (`design/`, `infographic/`, `PRESENTATION_DESIGNER`): produced the six
  generated charts (`tools/valuation_visuals.py`, called from `tools/build_visuals.py`), in English and
  Russian, with the measured-text and status-word standard.

No number on this page is hand-written at the source: the computed core comes from live scripts that
recompute on every run, and every ranged figure names its method and source below.

## Methodologies applied

| Method | What it measures | Where applied |
|---|---|---|
| Cost approach, **COCOMO II AI-calibrated** + agent-contract layer | replacement cost a market participant would actually pay | Agents Hierarchy, AION |
| **Monte Carlo, 20,000 correlated runs** | P10 / P50 / P90 ranges | Agents Hierarchy, AION |
| Market approach: pre-seed comparables, fundability-corrected | what funded companies of this type trade at | AION, ecosystem aggregate |
| Scorecard / Berkus / Risk-Factor Summation | pre-revenue value by risk factors | ecosystem aggregate |
| VC method + First Chicago + rNPV with real options | back-solve from exits; staged outcomes | AION (v2), ecosystem upside |
| Cost-based + real options | money actually invested in filings; option value pending grant | IP portfolio |
| Comparable program costs | what governments paid for similar work | UAP / defense-adjacent R&D envelope |
| Traction multiplier | validation value of named patron money | patron traction |
| Probability × payoff (real option, discounted) | today's value of breakthrough scenarios | frontier options — kept outside the range |

## Subsystem valuation map

![Subsystem valuation map](assets/infographics/valuation-subsystems.en.svg)

| # | Subsystem | Value | Method | Status |
|---|---|---|---|---|
| 1 | **AION Command Center** | **$739,287 P50** as-is (P10 $122,547 · P90 $1,392,310); $0.85M P50 if the chain of title is cured | 11 methods, 20k Monte Carlo (`tools/aion_valuation.py --check`) | computed, live model, 2026-12-01 |
| 2 | **ASRP Agents Hierarchy** | **$425,308 P50** (P10 $244,937 · P90 $713,906); 837 agents, 810 tool-verified (96.8%) | COCOMO II AI-calibrated + 837 agent contracts; staffing equivalent $114.7M/yr kept **outside** | computed, live model, 2026-12-01. Note of 29 December 2026: the newer run (27 December 2026 branch) gives 915 agents, 866 verified, P50 $439,448, staffing equivalent $122,731,000; the totals on this page still use the earlier run |
| 3 | UAP course content | $64,000 | cost + income, halves | computed point value (AION v2 §A2) |
| 4 | Open AI Models Vault | $32,000 (curation only; the models are open source and valued at $0) | replacement-cost proxy per catalog file | computed point value |
| 5 | UAP Study knowledge base | $20,000 | ~250 analysis pages × hours | computed point value |
| 6 | AION brand | $2,000 | relief-from-royalty, crowded mark classes | computed point value |
| 7 | <!-- claim:eco-ip-counts -->IP portfolio (6 KZ filings + 1 PCT + 1 US ©)<!-- /claim:eco-ip-counts --> | **$30–100K at cost**; $100K–1M+ post-grant (speculative) | cost-based + real options | ranged, pending — no grant yet |
| 8 | Education & audience (Arcanum12th, bot, channels) | **$0–250K** (mid $125K); school platform repo measured **$109,455** | scorecard audience factor; platform repo measured by `tools/ecosystem_valuation.py` | ranged + measured; media revenue NOT VERIFIED |
| 9 | Patron traction | ≈$164.1K cumulative counted at 0.5–1× | traction multiplier — validation, not enterprise value | STATED, repo-summed |
| 10 | Research programs (plasma, agri, yeast, DAAT) | measured cost basis: **DAAT $44,496**, agri **$7,216**, emitter archives **$2,262**; AAWSAP ~$10M/2yr remains a program **cost** analogy for contracts; **plus stated DAAT sales $35,000** (see [Sales](#stated-product-sales-owner-disclosure)) | measured cost (analysis code + authored docs, maturity-discounted); funding-ceiling analogy for contracts | lab-stage; media/dataset evidence not valued |
| 11 | UAP / defense-adjacent R&D | $5–25M per program **if contracted** — revenue envelope, not equity value | program-cost comparables | target, not committed |
| 12 | Commerce platforms (exchange, art, Kapusta, shop) | option value only; **ASRP.art repo measured $27,885** | real options + measured cost | pre-revenue |
| 13 | GFS / forecasting | **not measurable locally** (analysis code is private, `gfs-model`); back-solve needs revenue that does not exist yet | VC method | roadmap target, not quantified |
| 14 | Legal entities | no added value; ownership informality = discount | structural / risk adjustment | verified registries |

**Core total = #1–#6:** P10 **$485,484** · P50 **$1,282,595** · P90 **$2,224,216** (component sums; the
component P10/P90s are independent model outputs, so the sum is indicative rather than simulated — stated,
not hidden).

## Measured repository-by-repository valuation

**What changed in v2.1.** Instead of leaving the school, the media outlet, ASRP.art, GFS and the
research repositories at qualitative "option value", every repository of the ecosystem was actually
measured: `tools/ecosystem_valuation.py` walks the local clones of all sibling repositories, counts
tracked first-party code bytes and authored-text bytes, and prices them with the same cost approach
as the sibling valuations (COCOMO II AI-calibrated, $12,020/PM, plus authored-pages channel), with a
per-repository maturity discount. Generated table (reproduce with
`python3 tools/ecosystem_valuation.py --check`; committed data:
[docs/valuation/ecosystem_valuation.json](valuation/ecosystem_valuation.json)):

| Repository | Value | Basis |
|---|---:|---|
| AION Command Center | **$739,287** | published P50, live model |
| ASRP Agents Hierarchy | **$425,308** | published P50, live model, run of 1 December 2026; note of 29 December 2026: the newer run (27 December 2026 branch) gives $439,448, the totals here still use the earlier run |
| Arcanum12th course platform (school) | **$109,455** | cost approach (301 MB of downloaded third-party research archives excluded) |
| ASRP.media newsroom drafts (media) | **$2,314** | cost approach |
| ASRP.art platform (Axionetic Sensing Reactions in Art) | **$27,885** | cost approach |
| Crowdfunding research & campaign tooling | **$85,002** | cost approach |
| DAAT Crystal study (protocols, analysis, evidence data) | **$44,496** | cost approach |
| Agricultural study | **$7,216** | cost approach |
| Emitter programs archive | **$2,262** | cost approach |
| Emitter generator (3D models, photos, videos; not a git repository) | **$0** | cost approach |
| Hypercomplex numbers & hyperbolic fields knowledge base (1,176 authored cards) | **$106,136** | cost approach (72 MB corpus/ is extracted text of THIRD-PARTY PDFs — excluded) |
| All Memory (organisational knowledge base) | **$28,173** | cost approach |
| Universal OS concept | **$555** | cost approach |
| Legal entities & contracts registry | **$2,543** | cost approach |
| Time Machine direction (empty working folder) | **$0** | cost approach |
| Ecosystem marketing hub (this repository) | **$27,204** | cost approach |
| Measured this run (17 sibling repos + this one, cost approach) | **$1,032,193** | replacement cost, maturity-discounted |
| **Measured ecosystem total, repos (incl. published core)** | **$1,810,908** | cost approach + published P50s, 2026-12-01 |
| Web properties (4 sites, 1,360 localized URLs) — content + platform analogies | **$140,713** | live crawl 2026-12-01 + named analogies — [Web](#web-properties-asrptech-asrpscience-asrpmedia-arcanum12theducation) |
| **Grand total, AI-calibrated cost basis (repos + web + IP mid)** | **≈$1.95M** | this page, 2026-12-01 |
| Human-team nominal (same repos, NO AI discount) | **$2,616,497** | COCOMO nominal — disclosed second basis, never summed into market value |

**What the measurement shows, in plain words:**

- **The school (Arcanum12th) is a real measured asset: $109,455** — a 1,467-file mdBook platform with
  authored course text and automation (a further 301 MB of downloaded third-party research archives
  in `knowledge/research/` is curated evidence, not an owned asset, and is excluded).
- **The hypercomplex-numbers knowledge base is $106,136** — 1,176 authored knowledge cards (~10 MB).
  The earlier v2.1 draft wrongly counted a 72 MB `corpus/` of extracted THIRD-PARTY PDF texts as
  authored content; v2.2 corrects this (the corpus is a curated research library, valuable as
  evidence, not an owned asset — and is now excluded and disclosed).
- **The media outlet in-repo presence is small ($2,314)** — the newsroom drafts workspace is a
  single-commit draft layer; the live ASRP.media platform is measured separately under
  [Web properties](#web-properties-asrptech-asrpscience-asrpmedia-arcanum12theducation) below
  ($40,000 platform analogy + $11,410 measured content), not double-counted.
- **ASRP.art is measured, not just narrated: $27,885** — docs, automation, publications pipeline.
- **Crowdfunding research is a real tool: $85,002** — campaign plans, analytics and generation tooling
  that directly feeds the Inspira-X forecast below.
- **The research studies now carry measured cost bases** (DAAT $44,496 incl. analysis code and
  protocols; agri $7,216) instead of only qualitative "lab-stage" labels. Their photo/video/dataset
  archives (hundreds of MB) are evidence, explicitly not valued as assets.
- **GFS cannot be measured here**: its analysis code is private (`gfs-model`) and not among the local
  clones — the line stays at "roadmap target, not quantified" instead of a made-up number.
- **Time Machine is an empty working folder ($0)** — a declared direction with no measured content.
- **The Time Travel / UAP-adjacent private assets** (UAP course $64K, Vault curation $32K, UAP
  knowledge base $20K, AION brand $2K) stay inside the published core from AION v2 §A2.

**Method notes and honesty rules** (all disclosed in the script header): first-party code only —
downloaded `.html` source archives and structured `.json/.yaml` evidence data are not counted;
media/dataset archives are evidence, not assets; non-git working folders are measured directly and
labelled; per-repository unique-share and maturity values are judgements, committed in the JSON.
Cross-repository sums remain indicative (no correlated Monte Carlo across repositories).

## Web properties (asrp.tech, asrp.science, asrp.media, arcanum12th.education)

**What was measured.** On 2026-12-01 the official properties were crawled live (sitemaps + sample
pages): **asrp.tech** (29 authored pages × 2 languages, incl. 11 project pages and 5 research pages),<!-- claim:s-val-crawl-journal-3-articles -->
**asrp.science** (the journal: 26 authored pages × 14 languages = 373 URLs — sections, 3 published<!-- /claim:s-val-crawl-journal-3-articles -->
articles, 9 author pages, issues/podcasts/subscription infrastructure), **asrp.media** (47 authored
pages × 14 languages = 658 URLs — 9 articles, 21 interviews, membership + payment stack),
**arcanum12th.education** (the live school: 32 pages × 14 languages = 448 URLs — 20 LMS sections,
8 open research articles and 4 open course pages crawled individually; the platform's code is already
valued in its repository).

| Site | Unique pages | Languages | Localized URLs | Measured content value |
|---|---:|---:|---:|---:|
| asrp.tech | 29 | 2 | 58 | $2,312 |
| asrp.science (journal) | 26 | 14 | 373 | $5,022 |
| asrp.media | 47 | 14 | 658 | $11,410 |
| arcanum12th.education (LMS + 8 open research articles + 4 open course pages) | 32 | 14 | 448 | $6,969 |
| **Content total** | **134** | — | **1,448** | **$25,713** |

**Platform code that is not in any local clone** is estimated by disclosed analogy (not measured,
labelled as such, kept out of "measured"):

| Platform | Basis (named analogue) | Analogy value |
|---|---|---:|
| asrp.science journal platform | measured Arcanum12th LMS repo ($109,455); a journal stack is simpler | $50,000 |
| asrp.media platform (membership + payments) | measured Arcanum12th LMS repo ($109,455) | $40,000 |
| asrp.tech corporate site platform | measured Arcanum12th LMS repo ($109,455); static content site | $25,000 |
| **Platform analogies total** | | **$115,000** |

**Web disclosed total: $140,713.** The journal you are growing is thus carried at **content $5,022 +
platform-analogy $50,000**, the school at **repo $109,455 + LMS-site content $3,644**, the media at
**platform $40,000 + content $11,410** — all potential, nothing realized; ad/membership revenue stays
in the revenue model below.

## Aggregate scenarios

![Aggregate scenarios and uplift ladder](assets/infographics/valuation-scenarios.en.svg)

| Scenario | Range | Basis |
|---|---|---|
| **Conservative** (cost floor, as-is) | **$1.5–2.2M** | grand measured $1.86M at floor + IP mid |
| **Base** (most likely today) | **$4–6M** | scorecard mid ($1.5–4M range) + grand measured **$1.95M** + patron validation; no double count: platform code ≠ IP portfolio ≠ audience |
| **Upside** (conditional) | **$10–22M** | only IF ≥1 patent grants AND B2G/B2B contracts land; VC-method branch + measured P50-equivalents |

The v1 aggregate ($0.3–1M / $1.5–4M / $8–20M) predated any cross-repository measurement; v2.2 grounds the
floor in the measured portfolio ($1.95M grand, AI-calibrated) and keeps the upside anchored to contracts.

## Potential annual revenue (model, not statements)

Illustrative model of annual earnings per stream. Every cell is an **assumption range**, not a statement;
no revenue is booked anywhere in this repository.

| Stream | Now (unverified) | Base year | Upside year |
|---|---|---|---|
| Media: ads + affiliate (ASRP.media, YouTube, TikTok) | $0–5K | $10–50K | $50–200K |
| Education: Arcanum12th courses & certification | $5–20K | $20–100K | $100–400K |
| Patrons (annualised) | $20–60K | $30–80K | $50–150K |
| Licensing & sponsored research (plasma, agri, yeast, B2B) | $0 | $50–250K | $0.5–2M |
| GFS forecast sales (B2G/B2B) | $0 | $50–250K | $0.5–1.5M |
| DAAT Crystal + Inspira-X B2C (incl. crowdfunding) | **$35K stated** (10 units) | $50–250K | $0.25–1.2M |
| 19-channel irradiated chocolate (B2C consumable) | **$3.2K stated** (60 bars) | $15–90K | $75–300K |
| UAP / defense program (if contracted) | $0 | $0 | **$5–25M program envelope** |
| **Total** | **≈$63–123K stated/pipeline** | **≈$0.35–1.3M/yr** | **≈$2–6M/yr** + program envelope |

## Funding participation forecast — tenders, DARPA, Tesla, foundations

![Funding participation forecast](assets/infographics/valuation-funding.en.svg)

**Calibration is honest:** the [Investment Due Diligence repo](https://github.com/AdvancedScientificResearchProjects/ASRP_Investment_Due_Diligence_and_Deal_Analysis)
records **12 submitted, 0 awarded, $6,297,500 asked** (DARPA 3 × $1,999,000 rejected; NCI $300,500
pending; IONS referral $11,600 pending). The forecast therefore uses playbook-adjusted judgement
probabilities, anchored on that 0/12 history. **EV = probability(mid) × envelope(mid)**, per
12–24-month cycle:

_Viewing the Investment Due Diligence repository requires access._

| Program | Status | p | Envelope | Expected value |
|---|---|---|---|---:|
| John Templeton — nature of time | target; $0.5–5M grants documented | 2–5% | ≤$5M | **$96,250** |
| DARPA BAA office-wide — resubmission | 3 abstracts rejected 2026-08 | 5–10% | ≤$2M | **$93,750** |
| Agri grants UA / MD | in pipeline, NOT VERIFIED | 20–40% | ≤$300K | **$52,500** |
| NCI SBIR — pending | $300,500 pending | 10–20% | $300.5K | **$45,075** |
| FQxI Zenith | cycle closed; submission possible | 10–20% | ≤$500K | **$43,125** |
| NSF — temporal track | decision memo exists (DD repo) | 3–6% | ≤$1M | **$27,000** |
| Tesla Business Program | <!-- claim:rip-tesla-accreditation -->registered 2025-08-22 (STATED)<!-- /claim:rip-tesla-accreditation --> | 10–20% | ≤$100K | **$8,250** |
| Time Travel + Temporal Sciences Foundations | contact; funding unverified | 5–15% | ≤$75K | **$4,250** |
| IONS partner referral | $11,600 pending (~2026-10-30) | 8–20% | $11.6K | **$1,624** |
| UFOD / Tuttle Capital | letter drafted, not sent | 10–25% | intro only | $0 (introductions) |
| **Portfolio expected value** | | | | **$371,824 / cycle** (range $91K–$824K) |

The **Temporal Engineering Initiative** ($10M/3yr concept: lab $2.5M · chronometry $2M · staff $2M ·
modeling $1M · verification $1.5M · patents/prototypes $1M) is the program these applications would
fund; its full probability framing lives in [Validation scenarios](#validation-uplift-scenarios-hyperbolic-medicine--medicine-of-time).
Machine-readable: [funding_programs.json](valuation/data/funding_programs.json).

## Consciousness Economy — Banchenko Market, Kapusta & banner affiliate model

![Consciousness economy](assets/infographics/valuation-banchenko.en.svg)

**What this lens covers.** The Banchenko Market concept (2023, Московский экономический журнал,<!-- claim:s-val-banchenko-market-paper -->
DOI 10.55186/2413046X_2023_8_8_414) defines a new economic direction: the market for lucid dreams<!-- /claim:s-val-banchenko-market-paper -->
and other transcendental states of consciousness. <!-- claim:s-val-gmsgfs-paper-peer-reviewed -->The GMS/GFS paper (Jan 2025, peer review not checked,<!-- /claim:s-val-gmsgfs-paper-peer-reviewed -->
Journal of Investment Banking and Finance, RG 388438082) formalised the infrastructure layer.<!-- claim:s-val-aif-interview -->
The AiF interview (Jun 2024) publicly announced the market's formation.<!-- /claim:s-val-aif-interview -->

**External market signals (sourced):**

- Lucid-dreaming research interest grows **5.6%/yr** (Pepe, University of Leuven, cited in the 2023 paper)
- Global sleep economy: **$400–600B** (pillows, bedding, devices, pharma, food, services)
- NFT market: peaked at **$25B** (2021), now ~$10B — the funding model uses author-token sales
- MIT/Harvard/Montreal essay: marketers targeting dreams; TDI test 5/18 subjects dreamed the product
- <!-- claim:s-val-cocoa-90 -->
  Cocoa stock rose ~90% after the Banchenko-Market article (cocoa → lucid-dreaming induction link)<!-- /claim:s-val-cocoa-90 -->

**ASRP-reachable slices** (from [banchenko_market.json](valuation/data/banchenko_market.json)):

| Slice | ASRP channel | TAM reference | ASRP-reachable |
|---|---|---|---|
| Sleep comfort retail | media banners + ASRP.shop | $30–100B | 0.01–0.1% |
| Lucid-dreaming education | Arcanum12th + ASRP.science + YouTube | $100–500M | 1–5% |
| NFT author-token sales | ASRP.exchange + Kapusta.money | $0.5–25B | 0.01–0.5% |
| Consciousness-state tokens (GMS on QRL) | ASRP.exchange + Kapusta | $1–10B | 0.1–2% |
| GFS forecast sales | ASRP.exchange /stock + Kapusta rating | $5–50B | 0.01–0.5% |
| Stress correction (Гривцова) | Arcanum12th + Body Food System | $10–50B | 0.01–0.1% |

**Banner affiliate model — how the media ties in.** ASRP.media + YouTube banners recommend the
market's own product slices (sleep comfort, tea, food, devices, pharma) to the audience; each click
generates affiliate revenue (% of partner sale via Amazon, etc.) and drives traffic to ASRP.shop
(DAAT Crystal, chocolate, future products). This is the self-reinforcing loop: media content →
banner → affiliate/store revenue → funds research → publications → more media content. In this loop
**banners are running**; the share of sales to the media is in development (media is live, store partially deployed).

**Kapusta.money + ASRP.exchange: the token layer.** Kapusta.money is a rating substrate (centralised
+ decentralised layers; forecast accuracy ↑ → contributor status ↑). ASRP.exchange /stock is the
consciousness-state marketplace. Together they form the trading infrastructure for the Banchenko
Market's digital layer. Launch potential is modelled as:

| Metric | Conservative | Base | Upside |
|---|---|---|---:|
| Transaction fees (yr-1, if launched) | $0 | $10–50K | $50–250K |
| Token sale (Kapusta, if issued) | $0 | $50–250K | $250K–1M |
| NFT publication-token sales | $0 | $5–20K | $20–100K |

**Caveat:** the token/NFT lines are launch-scenario only; <!-- claim:s-val-no-token-no-exchange -->no token is issued, no exchange is live<!-- /claim:s-val-no-token-no-exchange -->.<!-- claim:s-val-market-exists -->
The Banchenko Market itself is a concept from papers published in journals (peer review not checked) — the market exists, but ASRP's<!-- /claim:s-val-market-exists -->
dominant position in it is not yet validated by external users or revenue.

## ASRP.shop store potential (year-1 scenarios)

![Store potential](assets/infographics/valuation-store.en.svg)

The storefront (planned) sells the two products with stated sales history:

| Scenario | DAAT Crystal (units × $3,500) | Chocolate 19-ch (bars × €50) | Year-1 total |
|---|---|---|---:|
| Conservative — community sales only | 12 units = $42,000 | 360 bars = €18,000 (~$19.4K) | **$61,440** |
| Base — storefront launched + content engine | 36 units = $126,000 | 1,200 bars = €60,000 (~$64.8K) | **$190,800** |
| Upside — validated efficacy + media push | 96 units = $336,000 | 4,800 bars = €240,000 (~$259.2K) | **$595,200** |

Assumptions (all disclosed in [store_model.json](valuation/data/store_model.json)): linear monthly
ramp, channel = patrons + community (~20K audience reach) + storefront; store build ≈$15K (analogy
range $10–30K). Sanity check: base year-1 orders ≈6% of audience — plausible with active marketing.
Model, not statements; beyond the stated $38,240 nothing is stated as realized.

## Tenders and contract pipeline

![Tender and contract pipeline](assets/infographics/valuation-tenders.en.svg)

| Stage | Channel | Status | Envelope if won |
|---|---|---|---|
| 1 · Targets | DoD primes — via the UAP study | target, not a contact | $5–25M/program class |
| 1 · Targets | Foundations, FQxI / Templeton class (temporal-research direction) | target from owner research — NOT VERIFIED | foundation-grant class |
| 1 · Targets | Tuttle Capital / UFOD ETF | letter drafted ([TUTTLE_LETTER_DRAFT.md](TUTTLE_LETTER_DRAFT.md)), not sent | n/a — investor introduction channel |
| 2 · Access | <!-- claim:rip-darpa-not-award -->DARPA BAA proposal-portal access (Sep 2025) | **STATED** — portal access, not an award<!-- /claim:rip-darpa-not-award --> | enables applications |
| 2 · Access | Agri grants UA / MD | in pipeline — NOT VERIFIED | grant class |
| 2 · Access | Cortical Labs — sponsored research talks | ongoing — STATED | sponsored-research class |
| 3 · Proposal | NCI SBIR FY26 pediatric & rare cancers | <!-- claim:tr-nci-cancelled-systemic -->applied Aug 2025 → **systemically cancelled Oct 2025**<!-- /claim:tr-nci-cancelled-systemic --> (documented loss) | none — lost |
| 4 · Contract | — | **no R&D licence, product customer contract or state contract signed yet**; contract engineering is documented [separately](CONTRACT_ENGINEERING.md) | — |

## Crowdfunding forecast (Inspira-X)

![Crowdfunding forecast](assets/infographics/valuation-crowdfunding.en.svg)

Method: benchmark of 15–25 comparable hardware/medtech campaigns → median raise ~$30–150K, top decile
$1–2M; **forecast = audience × conversion × average pledge**.

| Scenario | Raise | Condition |
|---|---|---|
| Pessimistic | $15–50K | soft launch to patrons & community only |
| **Base goal** | **$50–250K** | Kickstarter-class campaign as planned |
| Optimistic | $250K–1M | only with a major media push |

The campaign is planned, not launched; the forecast is a scenario, never a commitment. Donate link already
live: <https://asrp.tech/en/donate/asrp>.

## ASRP.science journal valuation (dedicated view)

The journal you are building is carried in three layers, all disclosed:

| Layer | Value | Basis |
|---|---:|---|
| Platform (issues, authors, commentary, podcasts, subscription, payment stack) | **$50,000** | measured-analogy: Arcanum12th LMS repo ($109,455), journal stack simpler — ANALOGY ESTIMATE |
| Authored content (26 pages × 14 languages = 373 URLs, 3 published articles, 9 author pages) | **$5,022** | measured crawl, cost approach — COMPUTED |
| <!-- claim:s-val-journal-peer-review-infra -->Editorial/peer-review infrastructure (reviewer workflows<!-- /claim:s-val-journal-peer-review-infra -->, <!-- claim:rd-publications -->canonical publication record of 8 works on ResearchGate incl. 7 journal articles<!-- /claim:rd-publications -->) | **$15,000** | cost analogy: ~120 authored/review hours — MODEL |
| **Journal carrying value (cost basis)** | **≈$70,000** | sum of layers |

**Revenue potential (model, not statements):** subscriptions + publication fees + institutional access.
Base **$10–40K/yr** (first paying tier on the existing membership/payment stack), upside **$40–150K/yr**
(after indexing: ISSN running, <!-- claim:s-val-journal-doi-prefix -->DOI via Crossref prefix 10.66082 already held<!-- /claim:s-val-journal-doi-prefix -->; next levers: editorial
board page, indexing in DOAJ/OpenAIRE, first APC cohort). Value inflection: first 25 paying
subscriptions ≈ +$15–30K/yr; first indexing acceptance ≈ platform analogy re-rating toward $80–100K.

## Validation uplift scenarios (hyperbolic medicine / medicine of time)

This section prices explicitly what happens to the ecosystem **if** the
hyperbolic-field biomedical effects (blood plasma, DAAT, agri) or temporal effects are independently
replicated. Until replication, they stay **outside every base range**; each is a conditional envelope:

| Trigger event | Value envelope unlocked | Why |
|---|---|---|
| <!-- claim:s-val-replication-talks -->Independent replication of the plasma/DAAT protocols by a Stanford-class centre (talks exist, unconfirmed)<!-- /claim:s-val-replication-talks --> | **$5–50M** licensing/sponsored-research envelope | pharma and wellness licensing of protocols + device stack (Inspira-X, DAAT) |
| Time-perception/temporal effect confirmed with instrumentation | **$10–100M** program-class envelope; foundation money (FQxI/Templeton class) becomes reachable | temporal-engineering program budget analogies; scarce-asset premium |
| Agri yield effect confirmed at scale | **$1–10M** grants + licensing (UA/MD programs, agri holdings) | food-security program comparables |
| DAAT Crystal demand at validated efficacy | **$0.5–5M/yr** B2C/B2B at the $3,500 price point | 10 contracts or prepayments, owner-stated, shipment pending; waitlist unknown — model |

Probability framing (honest): none of these envelopes is discounted into the headline; at a 5%
replication chance the $5–50M envelope contributes **$0.25–2.5M** of option value — worth naming, still
kept out of the measured totals until evidence exists.

### Capitalization bridge — from measured floor to scenarios

![Capitalization bridge](assets/infographics/valuation-bridge.en.svg)

## Value growth path (modelled uplift ladder)

Cumulative typical values, modelled from the sibling valuations — steps 2–4 are AION v2's own published
ladder, steps 5–7 are this repository's ranges:

| Step | What happens | Typical effect |
|---|---|---|
| 1 | Today, as-is | core **$1.28M P50**; measured grand ≈$1.95M |
| 2 | Cure the AION chain of title (~$6K, ~1 month) | AION → $0.85M; core → **$1.39M** |
| 3 | AION first paying pilot | AION → ≈$1.05M; core → **$1.70M** |
| 4 | 3 partner LOIs + seed round | AION → ≈$1.30M; core → **$1.95M** |
| 5 | ≥1 patent granted | IP → $100K–1M+; ecosystem base → **$3.5–6M** |
| 6 | First B2G/B2B contract | ecosystem upside branch → **$10–22M** |
| 7 | Funded UAP/defense program | +$5–25M program envelope (revenue over program years) |
| — | Frontier breakthrough options | ≈$0 today — outside the range (below) |

## Frontier options outside the range

Big-but-unlikely prizes are priced honestly as **probability × payoff, discounted**, and kept **outside**
every range above (the same discipline as AION v2):

- **UAP-derived breakthrough technology.** Worked example: $10B owner's payoff in 15 years at a
  one-in-a-million chance, discounted 25%/yr (÷28.4) → **≈$350 today**. For the option to be worth $1M the
  probability would need to be ≈**0.28%**, and no evidence supports that; even $100B at 1-in-10,000 gives
  ≈$0.35M.
- **Temporal engineering / spacetime modulation** (the ASRP time-direction program, incl. the external
  Three-Dimensional Time framework cited in [PATHS_TO_MONEY_RESEARCH](PATHS_TO_MONEY_RESEARCH.md)): the
  same arithmetic applies; a $100B payoff at 10⁻⁶ is ≈$3.5K today. Foundation-level funding for the
  *research program* (FQxI / Templeton class) is the realistic near-term path and lives in the tender table,
  not in the valuation.
- **Civilization-scale scenarios** (GMS / Banchenko-Market as a new asset class, ASRP.art at auction-house
  scale): not quantifiable with today's evidence — excluded by scope statement, not hidden.

## Evidence status

| Statement on this page | Evidence | Check status |
|---|---|---|
| AION P50 $739,287 as-is; $0.85M cured | ASRP_AION_Command_Center `docs/00-overview/AION_VALUATION.md` v2, reproducible via `tools/aion_valuation.py --check` | **COMPUTED** — live model, 2026-12-01 |
| Hierarchy P50 $425,308; 837/810 agents; $114.7M staffing equivalent | ASRP_Agents_Hierarchy `AGENT_VALUATION.md`, generated by `scripts/agent_valuation.py` | **COMPUTED** — live model, 2026-12-01. Note of 29 December 2026: the newer run (27 December 2026 branch) gives P50 $439,448, 915/866 agents, $122,731,000; the totals here still use the earlier run |
| UAP course $64K · Vault $32K · KB $20K · brand $2K | AION v2 §A2 (separate-assets table) | **COMPUTED** point values |
| Core totals P10/P50/P90 $485,484 / $1,282,595 / $2,224,216 | sum of the rows above | **COMPUTED** sums, indicative (no cross-repo Monte Carlo) |
| Measured repository portfolio $1,810,908 ($1,032,193 measured) + web $140,713 | `tools/ecosystem_valuation.py` over local clones + live crawl of 4 sites; committed `docs/valuation/ecosystem_valuation.json`, `--check` reproduces | **MEASURED + COMPUTED** — cost basis, maturity-discounted, third-party bytes excluded and disclosed, 2026-12-01 |
| Aggregate scenarios $1.2–2M / $4–6M / $10–22M | methods table + component ranges on this page | **MODEL** — judgement ranges, disclosed |
| Revenue table (annual $) | assumption ranges, this page | **MODEL** — no revenue booked |
| Patron traction ≈$164.1K from 22 named patrons | [FUNDING](FUNDING.md) patron table | **STATED**, repo-summed |
| DARPA portal access, Tesla program, NCI SBIR cancellation | [RESEARCH_AND_IP](RESEARCH_AND_IP.md), [TRACK_RECORD](TRACK_RECORD.md) | **STATED / NOT VERIFIED** per those pages |
| FQxI / Templeton / Tuttle targets | owner outreach research; letter draft in repo | **NOT VERIFIED** — targets, not engagements |

## Mandatory caveats

- Not a public offer; no equity round is described anywhere in this repository.
- Computed core figures are asset values of *intangible assets*, not company valuations; no revenue
  projection is claimed for them.
- Cross-repository sums are indicative: each component's Monte Carlo ran independently, correlations were
  not modelled across repositories.
- The DARPA item is BAA proposal-portal access, **not a merit-based award**.
- Comparables cited (AAWSAP ~$10M/2yr) are government program **costs**, not private valuations.
- <!-- claim:s-val-patents-pending -->
  All patents are pending applications, not granted patents<!-- /claim:s-val-patents-pending -->; the $100K–1M+ post-grant range is speculative.
- Round numbers only — uncertainty at this stage is measured in multiples, not percentages.
- Frontier breakthrough options are excluded from every headline range on purpose.

## Machine-readable data (for AI analysis)

Every number on this page exists as structured data — built for AI tools and dashboards:

| File | Contents |
|---|---|
| [docs/valuation/data/manifest.json](valuation/data/manifest.json) | index of all files: schema, units, generating commands |
| [docs/valuation/data/ecosystem_valuation.json](valuation/ecosystem_valuation.json) | per-repo measured valuation + web + owner-stated sales |
| [docs/valuation/data/store_model.json](valuation/data/store_model.json) | store scenarios, product prices, ramps, assumptions |
| [docs/valuation/data/capitalization.json](valuation/data/capitalization.json) | the four lenses, bridge steps, envelopes |
| [docs/valuation/data/sales_forecast.json](valuation/data/sales_forecast.json) | stated lines + year-1 scenarios + other revenue lines |
| [docs/valuation/data/funding_programs.json](valuation/data/funding_programs.json) | funding-participation EV model (tenders, DARPA, Tesla, foundations) |

Reproduce: `python3 tools/ecosystem_valuation.py` then `python3 tools/valuation_data.py --check`.
An agent recommendations sweep (per-repository findings) lives in
[RECOMMENDATIONS.md](RECOMMENDATIONS.md).

## Sources

| Source | Used for | Date |
|---|---|---|
| `ASRP_Agents_Hierarchy/AGENT_VALUATION.md` (+ `scripts/agent_valuation.py`) | Hierarchy P50/P10/P90, 837/810 agents, staffing equivalent, COCOMO II AI-calibration (newer run: P50 $439,448, 915/866 agents, $122,731,000; the totals here still use the earlier run) | 2026-12-01; newer run 2026-12-27 |
| `ASRP_AION_Command_Center/docs/00-overview/AION_VALUATION.md` v2 (+ `tools/aion_valuation.py --check`, `aion_valuation.json`, 169 sources) | AION P50/P10/P90 as-is and cured, uplift steps 2–4, UAP course/Vault/KB/brand values, frontier-option arithmetic | 2026-12-01 |
| `docs/VALUATION.md` v1 and `docs/FUNDING.md` | scorecard ranges, traction multiplier, crowdfunding benchmark | 2026-11 / 2026-Q2 |
| `tools/ecosystem_valuation.py` + `docs/valuation/ecosystem_valuation.json` | measured repository portfolio (17 sibling repos + this one), per-repo judgements, third-party exclusions | measured 2026-12-01 |
| Live crawl of asrp.tech / asrp.science / asrp.media / arcanum12th.education (sitemaps + samples) | web-properties section: 122 authored pages, 1,360 localized URLs, platform analogies | crawled 2026-12-01 |
| `docs/RESEARCH_AND_IP.md`, `docs/TRACK_RECORD.md`, `docs/TUTTLE_LETTER_DRAFT.md` | IP portfolio status, DARPA/Tesla/NCI items, outreach targets | 2026-Q2 / 2026-11 |
| IVSC IVS 104 / 105 / 210; Boehm et al., COCOMO II (2000); US BLS OES May 2024 | valuation standard, effort model, labour rates (as cited inside the sibling valuations) | 2025 |

Full evidence tables per statement: [Funding](FUNDING.md) · [Research and IP](RESEARCH_AND_IP.md) ·
[Legal entities](LEGAL_ENTITIES.md).

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Where next

You have seen how the potential is counted. Next: the technology underneath. **[Technology and AI →](sections/TECHNOLOGY_AND_AI.md)**

<a href="sections/TECHNOLOGY_AND_AI.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/gate-tech-mobile.en.svg"><img src="assets/sections/gate-tech.en.svg" width="100%" alt="Technology and AI"></picture></a>

**More behind this door**

<a href="PARTNERSHIPS_AND_TERMS.md"><img src="assets/sections/mini-partnerships-and-terms.en.svg" width="148" alt="Partnership terms"></a> <a href="FUNDING.md"><img src="assets/sections/mini-funding.en.svg" width="148" alt="Funding and patrons"></a> <a href="TRACK_RECORD.md"><img src="assets/sections/mini-track-record.en.svg" width="148" alt="Track record"></a> <a href="OUTREACH.md"><img src="assets/sections/mini-outreach.en.svg" width="148" alt="Outside contacts"></a> <a href="TARGET_MARKETS.md"><img src="assets/sections/mini-target-markets.en.svg" width="148" alt="Target markets"></a> <a href="MARKET_ANALYSIS.md"><img src="assets/sections/mini-market-analysis.en.svg" width="148" alt="Analysis of 30 markets"></a> <a href="VALUATION_SUMMARY.md"><img src="assets/sections/mini-valuation-summary.en.svg" width="148" alt="Valuation in short"></a> <img src="assets/sections/here-valuation.en.svg" width="148" alt="Valuation model (you are here)">

[Partnership terms](PARTNERSHIPS_AND_TERMS.md) · [Funding and patrons](FUNDING.md) · [Track record](TRACK_RECORD.md) · [Outside contacts](OUTREACH.md) · [Target markets](TARGET_MARKETS.md) · [Analysis of 30 markets](MARKET_ANALYSIS.md) · [Valuation in short](VALUATION_SUMMARY.md) · **Valuation model**

**Back to the door:** [For partners and patrons](sections/PARTNERS_AND_PATRONS.md)

**All ten doors:** [About ASRP](sections/COMPANY.md) · [Research and patents](sections/RESEARCH.md) · [Media](sections/MEDIA_AND_JOURNAL.md) · [School](sections/SCHOOL.md) · [Consciousness economy](sections/GMS_AND_GFS.md) · [Art, devices, objects](sections/ART_AND_GOODS.md) · [How ASRP earns](sections/HOW_ASRP_EARNS.md) · [For partners and patrons](sections/PARTNERS_AND_PATRONS.md) · [Technology and AI](sections/TECHNOLOGY_AND_AI.md) · [Memory and hubs](sections/REPOSITORIES.md)

[Main page](../README.md) · [All pages](README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#potential-valuation--funding-forecast--v2) · [EN](VALUATION.md) · [RU](VALUATION.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
