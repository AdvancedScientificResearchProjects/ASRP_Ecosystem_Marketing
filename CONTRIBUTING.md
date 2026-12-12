**English | [Русский](CONTRIBUTING.ru.md)**

[← ASRP Ecosystem](README.md) · [Documentation index](docs/README.md)

# Contributing

This repository is the public description of the ASRP ecosystem. Changes come through pull requests; only the owner
merges into `main`. AI agents follow [AGENTS.md](AGENTS.md) in addition to this page.

## Before you change a page

- **Write in both languages.** Every page is an English file with a full Russian twin (`*.ru.md`); change both, with the
  same content. Languages are not mixed in body text.
- **Do not edit generated text.** Figures, market pages, knowledge views, the numbers between `<!-- hub:… -->` markers,
  the README excerpts and every "Figure description" block come from scripts in [`tools/`](tools/). Change the source
  (the detail page, the data file, the script) and rebuild.
- **Keep the status words.** A statement is VERIFIED, STATED or NOT VERIFIED on the pages; a knowledge record is
  `proven`, `stated` or `open`. Do not upgrade a status without the evidence that changes it.
- **Patent applications are applications**, not granted patents.
- **No personal data, secrets or new prices.** See [SECURITY.md](SECURITY.md).

## Rebuild and check

```
python3 tools/build_hub_presentation.py      # front-page numbers and hub figures
python3 tools/build_knowledge_views.py       # docs/knowledge/ from knowledge/
python3 tools/build_readme_excerpts.py       # README sections pulled from the detail pages
python3 tools/mobile_pictures.py             # phone twins and figure descriptions on every page
python3 -m unittest discover -s tests        # regression tests (CI runs the same)
```

The knowledge corner is checked with `tools/check_knowledge.py` from asrp.memory: `python3 <asrp.memory>/tools/check_knowledge.py .`

## Commits

One change per commit, a short message that says what changed and why (for example
`fix(market): art-market figure dated to the 2025 register`). If you loosen a check, say so and why in the commit and in
[`tools/waivers.json`](tools/waivers.json).
