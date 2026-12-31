**English | [Русский](MAINTAINERS.ru.md)**

[ASRP ecosystem](../README.md) → [Memory and hubs](sections/REPOSITORIES.md) → **For maintainers**

# ASRP Ecosystem — For maintainers

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="assets/sections/header-maintainers-mobile.en.svg"><img src="assets/sections/header-maintainers.en.svg" width="100%" alt="A terminal and a check mark illustrate repository maintenance. The guide covers rebuilding navigation, diagrams and data files."></picture>

*A terminal and a check mark illustrate repository maintenance. The guide covers rebuilding navigation, diagrams and data files.*

<picture><source media="(max-width: 600px)" srcset="assets/sections/facts-maintainers-mobile.en.svg"><img src="assets/sections/facts-maintainers.en.svg" width="100%" alt="In short. Map of folders: what is where; Programs: put pages together; Checks: look for losses and errors"></picture>

**On this page:** [Repository structure](#repository-structure) · [How the main page is made](#how-the-main-page-is-made) · [Rebuild and check](#rebuild-and-check) · [Retired badges](#retired-badges) · [Where next](#where-next)

<!-- section-nav:end -->

> How the repository is laid out and how its generated parts are rebuilt. Nothing here is needed to read about ASRP.

## Repository structure

<picture><source media="(max-width: 600px)" srcset="assets/sections/open-maintainers-mobile.en.svg"><img src="assets/sections/open-maintainers.en.svg" width="100%" alt="An open clock: its wheels stand for texts, programs and finished pages. When a text or a figure changes, the programs put together again the pages that show it. You do not need this page to read about ASRP."></picture>

*An open clock: its wheels stand for texts, programs and finished pages. When a text or a figure changes, the programs put together again the pages that show it. You do not need this page to read about ASRP.*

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

<sub>Part · Data → tool</sub>

<img align="left" width="64" src="assets/sections/in-cart-repos-92.svg" alt=""> **What ASRP sells (short and [full list](WHAT_ASRP_SELLS.md)), stages, the eight contours**<br>`docs/​data/​hub.json`; the stages and prices are read from `money_​wheel.json` and `product_​lines.json`<br>→ `tools/​build_​ecosystem.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-shelf-repos.svg" alt=""> **Repositories; `llms.txt`; JSON-LD**<br>`metadata.yaml`<br>→ `tools/​build_​ecosystem.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-door-repos-92.svg" alt=""> **Doors, readers' table, [all pages](README.md), section pages in `docs/​sections/`, paths, section menus, previous and next**<br>`docs/​data/​site_​map.json`<br>→ `tools/​build_​nav.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-page-repos-92.svg" alt=""> **The frame of the pages behind the doors: the opening picture, "In short", "Where next"**<br>`docs/​data/​doors.json`<br>→ `tools/​build_​doors.py`<br clear="left">

<img align="left" width="64" src="assets/sections/in-check-repos.svg" alt=""> **Memory facts**<br>`docs/​data/​memory_​claims.json`<br>→ `tools/​check_​memory_​sync.py --write`<br clear="left">

<img align="left" width="64" src="assets/sections/in-eye-repos.svg" alt=""> **Phone variants, width and descriptions of figures**<br>the SVG files<br>→ `tools/​mobile_​pictures.py`<br clear="left">

<a href="OLD_README_LINKS.md"><img align="left" width="64" src="assets/sections/in-out-repos.svg" alt=""></a> **[Where the old sections went](OLD_README_LINKS.md)**<br>the archived main pages<br>→ `tools/​build_​legacy_​map.py`<br clear="left">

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
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Where next

You have seen how these pages are made. The last page behind this door explains why ASRP opens its records to everyone. **[Open knowledge for AI →](KNOWLEDGE_LAYER.md)**

<a href="KNOWLEDGE_LAYER.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/go-knowledge-layer-mobile.en.svg"><img src="assets/sections/go-knowledge-layer.en.svg" width="100%" alt="Open knowledge for AI"></picture></a>

**More behind this door**

<a href="WHERE_THINGS_ARE.md"><img src="assets/sections/mini-where-things-are.en.svg" width="148" alt="Every public repository"></a> <a href="../graph/README.md"><img src="assets/sections/mini-graph-readme.en.svg" width="148" alt="Interactive graph"></a> <a href="MEMORY_FACTS.md"><img src="assets/sections/mini-memory-facts.en.svg" width="148" alt="Figures and their sources"></a> <a href="OLD_README_LINKS.md"><img src="assets/sections/mini-old-readme-links.en.svg" width="148" alt="Old links"></a> <a href="RECOMMENDATIONS.md"><img src="assets/sections/mini-recommendations.en.svg" width="148" alt="Repository review"></a> <a href="MONEY_ENGINE_TZ.md"><img src="assets/sections/mini-money-engine-tz.en.svg" width="148" alt="Founder&#x27;s specification"></a> <img src="assets/sections/here-maintainers.en.svg" width="148" alt="For maintainers (you are here)"> <a href="KNOWLEDGE_LAYER.md"><img src="assets/sections/mini-knowledge-layer.en.svg" width="148" alt="Open knowledge for AI"></a>

[Every public repository](WHERE_THINGS_ARE.md) · [Interactive graph](../graph/README.md) · [Figures and their sources](MEMORY_FACTS.md) · [Old links](OLD_README_LINKS.md) · [Repository review](RECOMMENDATIONS.md) · [Founder's specification](MONEY_ENGINE_TZ.md) · **For maintainers** · [Open knowledge for AI](KNOWLEDGE_LAYER.md)

**Back to the door:** [Memory and hubs](sections/REPOSITORIES.md)

<a href="sections/REPOSITORIES.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/gate-repos-mobile.en.svg"><img src="assets/sections/gate-repos.en.svg" width="100%" alt="Memory and hubs"></picture></a>

**All ten doors:** [About ASRP](sections/COMPANY.md) · [Research and patents](sections/RESEARCH.md) · [Media](sections/MEDIA_AND_JOURNAL.md) · [School](sections/SCHOOL.md) · [Consciousness economy](sections/GMS_AND_GFS.md) · [Art, devices, objects](sections/ART_AND_GOODS.md) · [How ASRP earns](sections/HOW_ASRP_EARNS.md) · [For partners and patrons](sections/PARTNERS_AND_PATRONS.md) · [Technology and AI](sections/TECHNOLOGY_AND_AI.md) · [Memory and hubs](sections/REPOSITORIES.md)

[Main page](../README.md) · [All pages](README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--for-maintainers) · [EN](MAINTAINERS.md) · [RU](MAINTAINERS.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
