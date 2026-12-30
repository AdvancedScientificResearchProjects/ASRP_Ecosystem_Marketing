**English | [Русский](KNOWLEDGE_LAYER.ru.md)**

[ASRP ecosystem](../README.md) → [Memory and hubs](sections/REPOSITORIES.md) → **The knowledge layer and GEO**

<!-- section-nav:start -->
In this section: [Every public repository](WHERE_THINGS_ARE.md) · [Interactive graph](../graph/README.md) · [Figures and their sources](MEMORY_FACTS.md) · [Old links](OLD_README_LINKS.md) · [Repository review](RECOMMENDATIONS.md) · [For maintainers](MAINTAINERS.md) · **Open knowledge for AI**

<!-- section-nav:end -->

<div align="center">

# ASRP Ecosystem — The knowledge layer and GEO

</div>

> Statuses and figures on this page are as of 29 December 2026. There are no income figures here; amounts and the evidence for them are on the [Money wheel](MONEY_WHEEL.md) page.

---

ASRP keeps what it knows about itself in nine open repositories: the company memory, registries of studies and patent applications, press and media archives, journal articles, school texts, a course catalogue and engineering case studies. Together they form the knowledge layer. It sits under the [money wheel](MONEY_WHEEL.md): the hubs do not take payments, but they help people find ASRP, check what it says and see how its projects connect.

## Why it was built

**First, as a public archive.** ASRP's knowledge was scattered over about 165 repositories, websites and journals. Now a reader can open one place and trace a statement to its source.

**Second, for GEO.** GEO, generative engine optimisation, means preparing knowledge so that AI assistants can find it, understand it and retell it correctly. Search optimisation helps a page appear in a list of links; GEO helps the assistant's answer itself be accurate.

The aim is simple: when someone asks an AI assistant what ASRP does, the assistant has already read the repositories and understands how research, publications, courses and products depend on each other.

## The nine hubs

| Hub | What it holds · numbers and date |
|---|---|
| [ASRP_​All_​Memory](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory) | The company memory: entities, facts with sources, links between them<br>*Numbers and date:* 245 entities, 1,274 facts, 420 curated links; release 2026.12.1 of 26 December 2026 |
| [ASRP_​Research_​Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub) | Registry of studies and publications<br>*Numbers and date:* 14 studies (5 public) in 8 families, 11 publications and reports, 10 DOIs; release 2026.12 of 19 December 2026 |
| [ASRP_​Patents_​Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub) | Patent applications filed by researchers as individuals; US copyright records<br>*Numbers and date:* 7 applications in 6 families, none granted; 3 copyright registrations |
| [ASRP_​ASRP.press_​Documents](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.press_Documents) | Press archive<br>*Numbers and date:* 61 entries from 29 sites, 2021–2026: 36 by other outlets, 25 by ASRP authors; as of 19 December 2026 |
| [ASRP_​ASRP.media_​Documents](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents) | Catalogue of ASRP.media pieces<br>*Numbers and date:* 29 documents: 18 interviews, 9 articles, 2 research pieces |
| [ASRP_​ASRP.science_​Documents](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.science_Documents) | Articles of ASRP's own journal<br>*Numbers and date:* 3 articles with a DOI |
| [ASRP_​Arcanum12th_​Documents](https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents) | Free texts of the Arcanum12th school<br>*Numbers and date:* 68 texts, 46 of them in Russian and English; version 1.0.0 of 19 December 2026 |
| [ASRP_​Courses_​Catalog](https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog) | Catalogue of the school's courses<br>*Numbers and date:* 15 courses, 14 of them on sale |
| [asrp-portfolio-public](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public) | Software delivered to outside clients<br>*Numbers and date:* 2 anonymised cases |

## How a fact is kept

The memory is made of facts: short statements that can be checked one at a time. Each fact has one home, so a correction is made in one place. Each carries a source, a date and one of four statuses.

| Status | What it means · facts |
|---|---|
| **Documented** | A document says so; this does not by itself make the claim true<br>*Facts:* 462 |
| **Stated** | Someone says so; that alone does not confirm it<br>*Facts:* 698 |
| **Open** | The question is not settled<br>*Facts:* 88 |
| **Refuted** | A document contradicts the claim; the correction is shown beside it<br>*Facts:* 26 |

Three rules keep the record reliable over time:

- **The public pages are generated from the facts.** Nobody retypes the numbers, so they cannot drift away from the source.
- **Each release lists its changes and corrections.** A reader can see what was corrected and why.
- **Each release has a list of hashes**, digital fingerprints of its files. Anyone can use it to check that a file has not changed since the release. "Verified" here means unchanged, not true.

## What machines read

An `llms.txt` file is a short map of a repository written for AI. JSON and JSON-LD files hold the same knowledge as structured data. The memory, the research hub, the patents hub and the press archive all publish such files.

This repository has three of its own:

- [`llms.txt`](../llms.txt): a map of the ecosystem for AI assistants;
- [`docs/data/ecosystem.jsonld`](data/ecosystem.jsonld): the repositories and the links between them;
- [`docs/data/money_wheel.json`](data/money_wheel.json): the nodes, lines, stages and amounts of the money wheel.

The memory is also tested on AI readers. Before release 2026.12.1, three AI models answered questions about ASRP from the memory. On the 24 questions that were scored (6 more were excluded), all 72 answers were marked correct; the marking was done by an AI model too.

## Three roles in the money wheel

| Role | How it helps · stage |
|---|---|
| **Trust** | A buyer, partner or journalist can open the source and status of a statement before deciding<br>*Stage:* running |
| **Attention through AI answers** | A person asks an assistant about ASRP and arrives already informed<br>*Stage:* running |
| **Context for AION and the agents** | Agents read the memory, and every copy of AION gets the same picture of the company<br>*Stage:* running |

AION is ASRP's internal control system, and the agents hierarchy is its set of AI specialists; both are described on the page [AION and the agents hierarchy](AION_AND_AGENTS.md). "Running" describes the hubs and the reading of them. AION itself is still an internal prototype.

The memory also records steps of the wheel. It holds, for example, the record of the path from a 2023 paper on lucid dreaming, through 20 media pieces, to a course now on sale. More such paths are on the page [What already works together](CHAINS.md).

## The memory as a product

The memory and the hubs are products in their own right for their readers, not just internal storage. Access is free. The memory has ready briefs for ten kinds of reader:

| Reader | What the brief gives |
|---|---|
| **Newcomer** | What ASRP is and what it does |
| **Journalist** | Facts cleared for quotation, with their caveats |
| **Partner** | Products and commerce |
| **Investor or patron** | Legal entities and intellectual property; awaits legal review |
| **Grant maker or institute** | Studies and methods |
| **Sceptical scientist** | What is claimed, documented and replicated |
| **Fact-checker** | Refuted and open claims; how to report an error |
| **Student or course buyer** | Courses and their status |
| **Patent specialist** | Application numbers, stages and dates |
| **Data user or developer** | File formats, licence and how to cite |

## Company identifiers

These public records help people and machines recognise the same ASRP across different databases.

| Identifier | Value · what it covers |
|---|---|
| ROR, the registry of research organisations | [03v7hjb52](https://ror.org/03v7hjb52)<br>*What it covers:* The organisation's record; it does not confirm the company's legal status |
| Crossref prefix | 10.66082<br>*What it covers:* DOIs of ASRP's own journal |
| Kazakhstan trademark | 94456<br>*What it covers:* The ASRP logo, not a product |
| Kazakhstan media licence | 2024<br>*What it covers:* ASRP.media |
| US copyright registrations | 3<br>*What it covers:* Individual works; these are not patents |

## What the layer does not do

The hubs show what was said, by whom, when and on what basis. They do not prove that an effect exists. Patent applications are not granted patents, and the journal is ASRP's own imprint with no external review documented. An AI assistant may also have read an older version or make a mistake, so check an important answer against the fact itself.

## What is left to do

| Task | What exists · what is missing |
|---|---|
| Measure GEO | Open hubs, files for AI and a reader test on the memory<br>*What is missing:* Regular checks of what public AI assistants answer about ASRP, and a count of the readers they bring |
| Cover every hub | Files for AI in the memory, research hub, patents hub and press archive<br>*What is missing:* The same kind of file in the media catalogue |
| Settle open questions | 88 open facts are listed publicly<br>*What is missing:* Documents that would settle them |
| Finish the investor brief | The brief is written<br>*What is missing:* Legal review |

<!-- page-nav:start -->
<!-- generated by tools/build_nav.py from docs/data/site_map.json; do not edit by hand -->

---

[← For maintainers](MAINTAINERS.md) · [Memory and hubs](sections/REPOSITORIES.md)

[↑ Main page](../README.md) · [ASRP in five minutes](ASRP_IN_FIVE_MINUTES.md) · [All pages](README.md)

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--the-knowledge-layer-and-geo) · [EN](KNOWLEDGE_LAYER.md) · [RU](KNOWLEDGE_LAYER.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
