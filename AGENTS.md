# AGENTS.md — rules for AI agents working in ASRP_ecosystem_marketing

This is the public front door of ASRP: the ecosystem map, paths to money, market analysis, valuation, funding,
media, a Kumu graph, a money-engine app, a whitepaper index and a knowledge corner. Readers are outsiders
(investors, partners, researchers, press). Everything you write here is public.

Standards this repository follows (read them there, they are not restated here): `ASRP_REPOSITORY_STANDARD`,
`ASRP_DOCUMENTATION_STANDARD`, `ASRP_VISUAL_STANDARD`, `ASRP_QUALITY_STANDARD` in `ASRP_Agents_Hierarchy/docs/standards/`,
the bilingual rule in `ASRP_Agents_Hierarchy/docs/style/BILINGUAL_STANDARD.md`, and the knowledge standard
(ADR-0006/0007/0008 in asrp.memory). The project manifest is [`.asrp/project.yaml`](.asrp/project.yaml).

## Where things are

| Path | What it is | Written by |
|---|---|---|
| `README.md`, `README.ru.md` | front page, every section on one page (owner decision) | hand, plus generated slots and excerpts |
| `docs/*.md`, `docs/*.ru.md` | detail pages, one language per file | hand |
| `docs/market/` | market pages and registers | `tools/build_market_pages.py` and the market tools |
| `docs/knowledge/` | knowledge views | `tools/build_knowledge_views.py` |
| `docs/assets/hub/` | evidence ledger, shelves, claim kinds | `tools/build_hub_presentation.py` |
| `docs/assets/banner/`, `infographics/`, `icons/` | banner and infographics | `tools/build_visuals.py`, `tools/gen_mobile_figures.py` |
| `knowledge/` | knowledge corner (findings, claims, sources, documents) | corner runs; checked by `check_knowledge.py` |
| `metadata.yaml` | asrp.memory passport | hand; keys are fixed |
| `graph/` | Kumu graph data, viewer, money-flow notes | hand and `graph/build_blueprint.py` |

## Rules

1. **Generated files are never edited by hand.** Fix the generator and run it. Inside README files, text between
   `<!-- hub:KEY -->…<!-- /hub -->`, `<!-- hub-block:… -->`, `<!-- excerpt … -->` markers and every
   "Figure description" block is generated.
2. **No hand-typed counts.** A count on the front page comes from [`tools/hub_numbers.py`](tools/hub_numbers.py). Money
   figures (valuation, patron totals, stated sales) are the owner's: keep them as the owner left them, marked as stated.
3. **Status in words.** VERIFIED / STATED / NOT VERIFIED, `proven` / `stated` / `open`; colour is never the only carrier.
   A knowledge record that is `open` is not quoted as a fact.
4. **Patents.** An application is not a granted patent. Never write "patent" for an application and never "the
   company's patent"; applicants are named on the application.
5. **Privacy.** No personal data beyond what the pages already show, no new e-mail addresses (the contact is
   `info@asrp.tech`), no secrets, no new prices. Money, legal-entity and personal content stays out of `knowledge/`.
6. **Two languages, equal content.** Every page has an English file and a Russian twin (`*.ru.md`); figures come as
   `*.en.svg` and `*.ru.svg` with phone twins (`*-mobile.*.svg`) and PNG copies.
7. **Owner decisions stay visible.** The passport line, the contact line, the patrons button, the licence text, the
   VALUATION pages (frozen) and the unpublished `reports/` folder are kept as the owner left them. Change them only on
   the owner's word, and say so in the commit.
8. **Merges.** Agents work on branches and do not merge into `main`.

## Checks before you finish

```
python3 -m unittest discover -s tests
python3 tools/build_hub_presentation.py --check
python3 tools/build_knowledge_views.py --check
python3 tools/mobile_pictures.py --check
python3 tools/relocate_knowledge_locators.py --check   # README edits move the corner's line locators
python3 tools/verify_no_loss.py
python3 tools/visual_audit.py
python3 <asrp.memory>/tools/check_knowledge.py .
```
