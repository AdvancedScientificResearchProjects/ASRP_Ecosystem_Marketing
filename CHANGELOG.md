**English | [Русский](CHANGELOG.ru.md)**

[← ASRP Ecosystem](README.md) · [Documentation index](docs/README.md)

# Changelog

## 2026-12-12 — presentation brought to the ASRP standards (branch feat/hub-presentation)

- Front page: "Start with your question" (eight reader questions, where each is answered, how far the answer
  goes) replaces "Who this is for"; new "How much of this holds up" section with the evidence ledger and the
  claim kinds; shelves figure in the repository structure. Every section stays on the front page.
- Counts are computed: `tools/hub_numbers.py` reads the pages, the graph file and `knowledge/`;
  `tools/build_hub_presentation.py` writes the badges, the slots of the new sections and the numbers inside
  older sentences (anchored patterns, so the quoted sentences keep their wording). Money figures stay
  owner-stated, as before.
- Banner chips computed and worded as applications ("6 applications + 1 PCT", not "patents").
- Hub figures (`docs/assets/hub/`): evidence ledger, shelves, claim kinds; EN/RU, light and dark, phone twins,
  PNG copies.
- Knowledge views (ADR-0006 D10, D13): `tools/build_knowledge_views.py` writes `docs/knowledge/` (EN/RU) and a
  status feed; `.asrp/knowledge-views.yaml` sets `hub_public: true` because the repository is public.
- Standard files: `AGENTS.md` (published through a recorded `.gitignore` exception; tool-specific AI files stay
  ignored), `SECURITY(.ru).md`, `CONTRIBUTING(.ru).md`; `.asrp/project.yaml` lists the knowledge corner and the
  gates CI runs; `metadata.yaml` date updated (keys unchanged).
- `knowledge/`: README locators moved to the new line numbers; quotes unchanged.
- CI: hub presentation and knowledge views checked for drift; new tests in `tests/test_hub_presentation.py`.

## 2026-12-01 — ecosystem-wide valuation v2 (branch work in progress)

- `docs/VALUATION(.ru).md` rewritten as a full ecosystem-wide valuation:
  - computed asset core from the sibling repositories' live models (2026-12-01): Agents Hierarchy
    $425,308 P50, AION $739,287 P50 as-is, plus course/Vault/knowledge-base/brand ($118K) — core total
    **$1,282,595 P50** ($485,484–$2,224,216 P10–P90);
  - aggregate scenarios reconciled with the core: **$0.8–1.5M conservative / $3–5M base / $10–22M upside**
    (potential, not realized);
  - subsystem map (14 rows), annual revenue model (marked as assumptions), tender/contract pipeline,
    Inspira-X crowdfunding forecast ($50–250K base goal), modelled uplift ladder, frontier breakthrough
    options priced by probability × payoff and kept outside the range, evidence-status table, sources.
- New generated infographics (EN/RU pairs, `tools/valuation_visuals.py` called from
  `tools/build_visuals.py`): valuation dashboard, subsystem bars, scenarios + uplift ladder,
  tender pipeline, crowdfunding forecast; `valuation-map` regenerated as code. The hand-made
  `valuation-waterfall` files removed (superseded by `valuation-scenarios`).
- **v2.2 (same day): official web properties crawled and third-party content excluded.**
  Live crawl of asrp.tech (29 pages × 2 langs), asrp.science journal (26 × 14 = 373 URLs),
  asrp.media (47 × 14 = 658 URLs, membership/payments), arcanum12th.education (20 × 14 = 280 URLs):
  measured web content $22,388 + platform analogies $115,000 (disclosed, named analogue) = $137,388.
  Honesty corrections: the 72 MB `corpus/` of the Hypercomplexs repo turned out to be extracted
  text of THIRD-PARTY PDFs (excluded, value corrected $691,752 → $106,136); the school repo's 301 MB
  `knowledge/research/` archives excluded (value $122,400 → $109,455). New disclosed second basis:
  human-team nominal $2,400,328 (no AI discount). Grand AI-calibrated total with web and IP mid:
  ≈$1.93M; scenarios now $1.5–2.2M / $4–6M / $10–22M.
- **v2.1 (same day): every repository of the ecosystem actually measured.** New
  `tools/ecosystem_valuation.py` walks the local clones of all sibling repositories and prices each
  with the cost approach (COCOMO II AI-calibrated + authored-pages channel, maturity-discounted;
  committed JSON with `--check`). Newly measured $1,041,802, incl. the Arcanum12th school platform
  $122,400, the hypercomplex-numbers corpus $691,752 (raw), crowdfunding tooling $85,002, the DAAT
  Crystal study $44,496, ASRP.art $27,885; AION/Hierarchy carried over at their published P50s.
  **Measured ecosystem portfolio $2,324,397 cost basis.** Aggregate scenarios updated to
  $1.2–2M / $4–6M / $10–22M; subsystem map and SVGs extended; GFS honestly reported as not
  measurable locally (private `gfs-model`); Time Machine reported as an empty folder ($0).
- Front page (both languages): new "Ecosystem valuation (potential, not realized)" section pulled from
  `docs/VALUATION.md` section 0 by the excerpt tool; valuation badge added; structure-updated badge and
  the "Last updated" line moved to 2026-12-01.
- Language audit across all pages: body text stays unmixed (EN pages keep only the language switch,
  registry names such as ТОО ПНИР, quoted source divergences and legacy anchors in Cyrillic; RU pages
  mirror them), graphics strictly `*.en.svg` / `*.ru.svg`.
## 2026-12-01 (later) — v2.3.1: sales figures corrected by owner + visual acceptance gate

- Owner correction: DAAT Crystal unit price is **$3,500** (10 units = $35,000, not $35,000/unit /
  $350,000) and the chocolate figure is **60 bars** × EUR 50 = EUR 3,000 (~$3,240). Stated total
  corrected **$352,160 → $38,240** everywhere (headline, sales table, revenue model, subsystem row,
  validation-scenario price point, README claims, badge).
- Visual acceptance gate added to tools/valuation_visuals.py: every generated chart is checked
  geometry-wise (all structural rects/circles/text/paths must stay inside the canvas; decorative
  layers marked data-decor are exempt; build fails on violation). First run caught a real defect:
  the dashboard chip row overflowed the right edge (x+w > 1200) — fixed with auto-wrap rows;
  the rotating ring that crossed the headline number was replaced by a bounded underline sweep.

## 2026-11-17 — showcase restructuring (branch `marketing-update-2026-11`)

- The single bilingual root README (201 510 bytes) became a showcase in two language versions,
  `README.md` and `README.ru.md`.
- All detail moved, without loss, to 13 page pairs under `docs/` (`NAME.md` + `NAME.ru.md`) with an index.
- The previous README is kept byte-for-byte in `archive/`; the starting point is tagged
  `pre-marketing-update-2026-11`.
- New generated visuals: hero banner, ecosystem flow, maturity map (English and Russian), 17 navigation icons.
- New tools: content inventory, no-loss verification, legacy-anchor map, visual generator; a test in `tests/`.
- The front page shows every area itself (ecosystem map, component tables, patents, accreditations and
  timeline, legal entities, funnels, track record, funding, media, roadmap, team); these parts are pulled
  from the `docs/` pages by a script, so there is no second copy of the text.
- All 17 diagrams redrawn as separate English and Russian SVG files in one style
  (`tools/build_diagrams.py`); the original PNG files stay in `assets/diagrams/`.
- Links to the earlier section anchors keep working through invisible anchors at the matching sections.
- `whitepaper/` and `graph/` pages split into English and Russian twins; graph counts recomputed from the
  data file (147 entities, 256 connections, 16 types).
- Every detail page ends with an "Evidence status" table: statement, evidence, check status.
- Added `LICENSE`, `.asrp/project.yaml` and a ready-to-enable CI workflow (`tools/ci/verify.yml`) that runs
  the tests on every pull request.

## 2026-04-28 — `cfd1940`

- Repository standardised: interactive graph, money flow, monetisation map.

## Earlier

- `dc62b50` Revise README for ASRP Ecosystem Overview.
- `b2869fe` Initial commit.
