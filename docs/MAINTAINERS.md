**English | [Русский](MAINTAINERS.ru.md)**

[ASRP ecosystem](../README.md) → [Memory and hubs](sections/REPOSITORIES.md) → **For maintainers**

<!-- section-nav:start -->
In this section: [Every public repository](WHERE_THINGS_ARE.md) · [Interactive graph](../graph/README.md) · [Figures and their sources](MEMORY_FACTS.md) · [Old links](OLD_README_LINKS.md) · [Repository review](RECOMMENDATIONS.md) · **For maintainers** · [Open knowledge for AI](KNOWLEDGE_LAYER.md)

<!-- section-nav:end -->

<div align="center">

# ASRP Ecosystem — For maintainers

</div>

> How the repository is laid out and how its generated parts are rebuilt. Nothing here is needed to read about ASRP.

---

## Repository structure

```
ASRP_Ecosystem_Marketing/
├── README.md / README.ru.md
│     # the main page: a short hub,
│     two languages
├── CHANGELOG(.ru).md
│     # change history
├── LICENSE
│     # all rights reserved; exceptions
│     listed inside
├── .asrp/project.yaml
│     # ASRP project manifest
├── docs/
│   ├── README(.ru).md
│   │     # documentation index
│   ├── sections/
│   │     # one page per door of the
│   │     main page (generated)
│   ├── WHAT_ASRP_SELLS(.ru).md
│   │     # the full list (generated)
│   ├── AT_A_GLANCE(.ru).md
│   │     # summary, proof points
│   ├── STATUS_TODAY(.ru).md
│   │     # how far each part is built
│   ├── WHERE_THINGS_ARE(.ru).md
│   │     # the public repositories
│   ├── data/
│   │     # site_map, hub, money_wheel,
│   │     product_lines, memory facts
│   ├── ECOSYSTEM(.ru).md
│   │     # thesis, clusters, diagrams,
│   │     component status
│   ├── RESEARCH_AND_IP(.ru).md
│   │     # papers, patent applications,
│   │     accreditations
│   ├── TEAM(.ru).md
│   │     # leadership team
│   ├── LEGAL_ENTITIES(.ru).md
│   │     # registry data, ownership and
│   │     UBO note
│   ├── PATHS_TO_MONEY_RESEARCH(.ru).md
│   ├── PATHS_TO_MONEY_PRODUCTS(.ru).md
│   ├── VALUATION(.ru).md
│   │     # potential valuation v2:
│   │     core, subsystems, scenarios,
│   ├── MARKET_ANALYSIS(.ru).md
│   │     # market analysis: hub page
│   ├── market/
│   │     # per-market pages, registers
│   │     (CSV), methodology
│   ├── TRACK_RECORD(.ru).md
│   │     # nine cases
│   ├── OUTREACH(.ru).md
│   │     # engagement funnel and log
│   ├── FUNDING(.ru).md
│   │     # funding streams, patrons,
│   │     support
│   ├── MEDIA_AND_CHANNELS(.ru).md
│   │     # media strategy, channels,
│   │     press topics
│   ├── TARGET_MARKETS(.ru).md
│   │     # outreach targets by vertical
│   ├── ROADMAP(.ru).md
│   │     # five-phase rollout
│   ├── PARTNERSHIPS_AND_TERMS(.ru).md
│   └── assets/
│         # banner, infographics,
│         diagrams, icons (generated
│         SVG)
├── assets/diagrams/
│     # original PNG diagrams
├── whitepaper/
│     # publication list and abstracts
│     (README.md / README.ru.md)
├── graph/
│     # interactive graph: data, viewer,
│     generator, money-flow notes
├── archive/
│     # earlier README versions, kept
│     verbatim, and the header of the
│     last long one
├── tools/
│     # inventory, no-loss check, visual
│     generators
└── tests/
      # regression gate for the no-loss
      check
```

## How the main page is made

`README.md` and `README.ru.md` are a short hub. A longer text belongs on a detail page, and the hub links to it. The test `tests/test_hub.py` fails when a main page outgrows its limits: size, one large figure (the header) and one slot for the picture of the ecosystem, no folded blocks, and the doors, the readers' table and the key facts within the first 15,000 characters.

| Part | Data → tool |
|---|---|
| What ASRP sells (short and [full list](WHAT_ASRP_SELLS.md)), stages, the eight contours | `docs/​data/​hub.json`; the stages and prices are read from `money_​wheel.json` and `product_​lines.json`<br>→ `tools/​build_​ecosystem.py` |
| Repositories; `llms.txt`; JSON-LD | `metadata.yaml`<br>→ `tools/​build_​ecosystem.py` |
| Doors, readers' table, [all pages](README.md), section pages in `docs/​sections/`, paths, section menus, previous and next | `docs/​data/​site_​map.json`<br>→ `tools/​build_​nav.py` |
| Memory facts | `docs/​data/​memory_​claims.json`<br>→ `tools/​check_​memory_​sync.py --write` |
| Phone variants, width and descriptions of figures | the SVG files<br>→ `tools/​mobile_​pictures.py` |
| [Where the old sections went](OLD_README_LINKS.md) | the archived main pages<br>→ `tools/​build_​legacy_​map.py` |

A new page needs both language versions and one entry in `docs/data/site_map.json`; then run `tools/build_nav.py`. A new thing on sale needs one entry under `sells` in `docs/data/hub.json`; the tests fail when it is missing from either list.

GitHub turns a picture without a link into a link to the picture file. Icons on the main page therefore always link to their section.

## Rebuild and check

Rebuild the visuals: `python3 tools/build_visuals.py` and `python3 tools/build_diagrams.py`, then the phone variants of the figures with `python3 tools/gen_mobile_figures.py`. Re-run the loss check: `python3 tools/verify_no_loss.py`. Check that the original texts are in place: `python3 tools/founder_text.py --check`. Run the tests: `python3 -m unittest discover -s tests`.

Rebuild the hub tables, the ecosystem block, llms.txt and the JSON-LD: `python3 tools/build_ecosystem.py`; the navigation: `python3 tools/build_nav.py`; excerpts, if a main page has any: `python3 tools/build_readme_excerpts.py`.

## Retired badges

Two badge rows of earlier main pages, kept for the record and the no-loss check. The first stood there until 2026-12-21:

The badge row before 2026-12-21 (replaced by the six family-style badges at the top; kept here for the record and the no-loss check):

```text
![Status: early stage](https://img.shields.io/badge/status-early__stage-yellow?style=flat-square)
![Content as of: 2026-Q2](https://img.shields.io/badge/content_as_of-2026--Q2-ffa657?style=flat-square)
![Structure updated: 2026-12](https://img.shields.io/badge/structure_updated-2026--12-2ea043?style=flat-square)
![Language: EN/RU](https://img.shields.io/badge/Language-EN%2FRU-brightgreen?style=flat-square)
![License: proprietary](https://img.shields.io/badge/license-proprietary-blue?style=flat-square)
[![Publications and reports: 11 (Research Hub)](https://img.shields.io/badge/Publications_and_reports-11_(Research_Hub)-34d399?style=flat-square)](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub)
![Patent applications: 7 in 6 families, not granted](https://img.shields.io/badge/patent_applications-7_in_6_families,_not_granted-818CF8?style=flat-square)
[![Studies: 14 in 8 families, 5 public](https://img.shields.io/badge/Studies-14_in_8_families,_5_public-8957e5?style=flat-square)](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub)
[![ASRP: Ecosystem](https://img.shields.io/badge/ASRP-Ecosystem-purple?style=flat-square)](https://asrp.tech)
[![Interactive Graph: asrp-graph.surge.sh](https://img.shields.io/badge/Interactive%20Graph-asrp--graph.surge.sh-blue?logo=cytoscape&style=flat-square)](https://asrp-graph.surge.sh/preview.html)
[![Support our work: asrp.tech/patrons](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)
```

The second stood there from 2026-12-21 to 2026-12-30; the main page now says the same in words:

```text
![Status: early stage](https://img.shields.io/badge/status-early_stage-94A3B8?style=flat-square&labelColor=121E34)
![As of: 2026-Q2 components, 2026-12-21 repositories](https://img.shields.io/badge/as_of-2026--Q2_components_%C2%B7_2026--12--21_repos-FBBF24?style=flat-square&labelColor=121E34)
[![Studies: 5 public](https://img.shields.io/badge/studies-5_public-38BDF8?style=flat-square&labelColor=121E34)](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub)
[![Patent applications: 7, not granted](https://img.shields.io/badge/patent_applications-7%2C_not_granted-818CF8?style=flat-square&labelColor=121E34)](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub)
[![Language: EN / RU](https://img.shields.io/badge/language-EN_%2F_RU-A5B4CE?style=flat-square&labelColor=121E34)](README.ru.md)
[![License: proprietary](https://img.shields.io/badge/license-proprietary-A5B4CE?style=flat-square&labelColor=121E34)](LICENSE)
```

<!-- page-nav:start -->
<!-- generated by tools/build_nav.py from docs/data/site_map.json; do not edit by hand -->

---

[← Agents sweep: repository recommendations](RECOMMENDATIONS.md) · [Memory and hubs](sections/REPOSITORIES.md) · [The knowledge layer and GEO →](KNOWLEDGE_LAYER.md)

[↑ Main page](../README.md) · [ASRP in five minutes](ASRP_IN_FIVE_MINUTES.md) · [All pages](README.md)

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--for-maintainers) · [EN](MAINTAINERS.md) · [RU](MAINTAINERS.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
