**English | [Русский](REPOSITORIES.ru.md)**

[ASRP ecosystem](../../README.md) → **Memory and hubs**

# Memory and hubs

Our knowledge used to be scattered over about 165 repositories, sites and journals; the April 2026 concept says this stood in the way of serious conversations with investors and partners. Now the essentials are gathered in nine open hubs, and every statement names its source. A partner can check a statement without a long correspondence, and an AI assistant can answer a question about ASRP correctly.

<picture><source media="(max-width: 600px)" srcset="../assets/sections/header-repos-mobile.en.svg"><img src="../assets/sections/header-repos.en.svg" width="100%" alt="A tree with nine luminous nodes, one for each open hub. Its roots reach into documents: light rises from the primary sources to the hubs. This is how our archives are built: a statement in a hub rests on a document."></picture>

*A tree with nine luminous nodes, one for each open hub. Its roots reach into documents: light rises from the primary sources to the hubs. This is how our archives are built: a statement in a hub rests on a document.*

**On this page:** [What happens to one statement](#what-happens-to-one-statement) · [Why AI assistants need this](#why-ai-assistants-need-this) · [The nine hubs](#the-nine-hubs) · [Find what you need](#find-what-you-need) · [How this archive is kept](#how-this-archive-is-kept) · [Where next](#where-next)

## What happens to one statement

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-repos-mobile.en.svg"><img src="../assets/sections/story-repos.en.svg" width="100%" alt="A statement gets a source, then a status, then goes into an answer to a person or an AI"></picture>

Take the sentence "ASRP's researchers have filed seven patent applications". The memory holds it once. Beside it stand the document it comes from, a date and a status. There are four statuses:

- **Documented:** a document says so; this alone does not make the statement true. There are 462 such records.
- **Stated:** someone said so, and we record who. The statement alone does not confirm that it was so. 698 of them.
- **Open:** the question is not settled. 88 of them.
- **Refuted:** a document says the opposite, and a correction stands beside it. 26 of them.

When a number changes, it is corrected in one place, and the pages are rebuilt from the records. Every release of the memory has a list of changes and a list of file hashes, which shows that a file has not changed since the release. "Verified" here means "unchanged", not "true".

<a href="../MEMORY_FACTS.md"><img align="left" width="84" src="../assets/sections/tile-facts.svg" alt="Memory facts"></a>
**[Memory facts](../MEMORY_FACTS.md)**<br>
The figures, patent applications, roles and sums from these pages, each beside its record in the memory: status, source and wording.<br clear="left">

## Why AI assistants need this

People used to look a company up in a search engine and read its site themselves. Now they often ask an AI assistant, such as ChatGPT or Claude: "What does ASRP do?" The assistant answers from what it finds in the open. If it finds scraps and old figures, it answers with mistakes.

So we prepare our knowledge in a way that lets a machine find it, understand it and retell it correctly. Every fact is written as a separate line with its source. At the front lies a short guide for the assistant, the file [`llms.txt`](../../llms.txt): it says what the company is and where to look for what. This preparation is called GEO, optimisation for AI search. It is what has long been done for search engines, except that the reader is now an assistant.

This is tested on AI as well. Before the latest release of the memory three models answered 24 questions about ASRP from it, and all 72 answers were judged correct; the judge was a model too. ASRP's own [AI agents](TECHNOLOGY_AND_AI.md) read the same records.

<a href="../KNOWLEDGE_LAYER.md"><img align="left" width="84" src="../assets/sections/tile-layer.svg" alt="The knowledge layer and GEO"></a>
**[The knowledge layer and GEO](../KNOWLEDGE_LAYER.md)** · running<br>
In detail: how a fact is kept, which files machines read and how the memory helps sales and the agents.<br clear="left">

## The nine hubs

A hub is an open repository on GitHub that gathers the material on one subject: the records, their sources and the history of changes.

**To check**

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory"><img align="left" width="84" src="../assets/sections/tile-hub-memory.svg" alt="ASRP_All_Memory: the company&#x27;s memory"></a>
**[ASRP_All_Memory: the company's memory](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory)** · running<br>
Who, what, when and how it is known: 1,274 facts about ASRP's people, projects and works, and the links between them. People and AI both start here.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub"><img align="left" width="84" src="../assets/sections/tile-hub-research.svg" alt="ASRP_Research_Hub: research"></a>
**[ASRP_Research_Hub: research](https://github.com/AdvancedScientificResearchProjects/ASRP_Research_Hub)** · running<br>
Which studies are under way and at what stage: 14 studies, five of them open, 11 publications and reports.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub"><img align="left" width="84" src="../assets/sections/tile-hub-patents.svg" alt="ASRP_Patents_Hub: patent applications"></a>
**[ASRP_Patents_Hub: patent applications](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub)** · running<br>
Numbers and dates of the seven applications the researchers filed in their own names. No patent has been granted yet.<br clear="left">

**To read**

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.science_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-science.svg" alt="ASRP_ASRP.science_Documents: the journal&#x27;s papers"></a>
**[ASRP_ASRP.science_Documents: the journal's papers](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.science_Documents)** · running<br>
Three papers of ASRP's own journal, each with a DOI.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-media.svg" alt="ASRP_ASRP.media_Documents: media stories"></a>
**[ASRP_ASRP.media_Documents: media stories](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.media_Documents)** · running<br>
29 of the 31 items published on the ASRP.media site: 18 interviews, nine articles and two research pieces.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.press_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-press.svg" alt="ASRP_ASRP.press_Documents: what the press wrote"></a>
**[ASRP_ASRP.press_Documents: what the press wrote](https://github.com/AdvancedScientificResearchProjects/ASRP_ASRP.press_Documents)** · running<br>
61 publications from 29 sites, 2021–2026. More than half, 36, come from other outlets.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents"><img align="left" width="84" src="../assets/sections/tile-hub-school.svg" alt="ASRP_Arcanum12th_Documents: the school&#x27;s texts"></a>
**[ASRP_Arcanum12th_Documents: the school's texts](https://github.com/AdvancedScientificResearchProjects/ASRP_Arcanum12th_Documents)** · running<br>
68 free texts of the Arcanum12th school, 46 of them in Russian and English.<br clear="left">

**To choose**

<a href="https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog"><img align="left" width="84" src="../assets/sections/tile-hub-courses.svg" alt="ASRP_Courses_Catalog: the course catalogue"></a>
**[ASRP_Courses_Catalog: the course catalogue](https://github.com/AdvancedScientificResearchProjects/ASRP_Courses_Catalog)** · running<br>
What each course teaches and whom it suits: 15 courses, 14 of them on sale.<br clear="left">

<a href="https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public"><img align="left" width="84" src="../assets/sections/tile-hub-portfolio.svg" alt="asrp-portfolio-public: software for clients"></a>
**[asrp-portfolio-public: software for clients](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public)** · running<br>
Two examples of software built for outside clients. The clients are not named.<br clear="left">

## Find what you need

<a href="../WHERE_THINGS_ARE.md"><img align="left" width="84" src="../assets/sections/tile-where.svg" alt="Where things are"></a>
**[Where things are](../WHERE_THINGS_ARE.md)**<br>
Every open ASRP repository, including five with research code and data: what is inside and why go there.<br clear="left">

<a href="../../graph/README.md"><img align="left" width="84" src="../assets/sections/tile-graph.svg" alt="Interactive graph"></a>
**[Interactive graph](../../graph/README.md)** · running<br>
A map of ASRP as of the second quarter of 2026: 147 nodes and 246 links you can drag and search. [Open the graph in a browser](https://asrp-graph.surge.sh/preview.html).<br clear="left">

## How this archive is kept

Came by an old link? The page [Where the old sections went](../OLD_README_LINKS.md) gives the new address. The [agents' review of the repositories](../RECOMMENDATIONS.md) shows what needs fixing in 17 of them and in what order. The [founder's specification of 1 December 2026](../MONEY_ENGINE_TZ.md), from which the money diagrams were drawn, is kept here too. And to rebuild this repository yourself, open [For maintainers](../MAINTAINERS.md).

## Where next

You have seen where the records are kept. Next: the people behind them. The circle closes. **[About ASRP →](COMPANY.md)**

<a href="COMPANY.md"><picture><source media="(max-width: 600px)" srcset="../assets/sections/gate-company-mobile.en.svg"><img src="../assets/sections/gate-company.en.svg" width="100%" alt="About ASRP"></picture></a>

**All ten doors**

<a href="COMPANY.md"><img src="../assets/sections/mini-company.en.svg" width="148" alt="About ASRP"></a> <a href="RESEARCH.md"><img src="../assets/sections/mini-research.en.svg" width="148" alt="Research and patents"></a> <a href="MEDIA_AND_JOURNAL.md"><img src="../assets/sections/mini-media.en.svg" width="148" alt="Media"></a> <a href="SCHOOL.md"><img src="../assets/sections/mini-school.en.svg" width="148" alt="School"></a> <a href="GMS_AND_GFS.md"><img src="../assets/sections/mini-gms.en.svg" width="148" alt="Consciousness economy"></a> <a href="ART_AND_GOODS.md"><img src="../assets/sections/mini-art.en.svg" width="148" alt="Art, devices, objects"></a> <a href="HOW_ASRP_EARNS.md"><img src="../assets/sections/mini-earn.en.svg" width="148" alt="How ASRP earns"></a> <a href="PARTNERS_AND_PATRONS.md"><img src="../assets/sections/mini-partners.en.svg" width="148" alt="For partners and patrons"></a> <a href="TECHNOLOGY_AND_AI.md"><img src="../assets/sections/mini-tech.en.svg" width="148" alt="Technology and AI"></a> <img src="../assets/sections/here-repos.en.svg" width="148" alt="Memory and hubs (you are here)">

[About ASRP](COMPANY.md) · [Research and patents](RESEARCH.md) · [Media](MEDIA_AND_JOURNAL.md) · [School](SCHOOL.md) · [Consciousness economy](GMS_AND_GFS.md) · [Art, devices, objects](ART_AND_GOODS.md) · [How ASRP earns](HOW_ASRP_EARNS.md) · [For partners and patrons](PARTNERS_AND_PATRONS.md) · [Technology and AI](TECHNOLOGY_AND_AI.md) · **Memory and hubs**

[Main page](../../README.md) · [All pages](../README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#memory-and-hubs) · [EN](REPOSITORIES.md) · [RU](REPOSITORIES.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)
