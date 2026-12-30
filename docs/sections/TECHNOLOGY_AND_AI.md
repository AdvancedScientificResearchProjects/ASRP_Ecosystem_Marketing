**English | [Русский](TECHNOLOGY_AND_AI.ru.md)**

[ASRP ecosystem](../../README.md) → **Technology and AI**

# Technology and AI

ASRP builds its work around artificial intelligence. It has its own AI agents: 915 roles, from neuroscience to journalism. Its own program for working with them, AION. Its own shared memory, from which the agents take facts. The team is three people, and they always have the last word.

<picture><source media="(max-width: 600px)" srcset="../assets/sections/open-tech-mobile.en.svg"><img src="../assets/sections/open-tech.en.svg" width="100%" alt="On the left a cloud of dozens of linked dots, the AI agents. A finished draft goes from them to a person, who puts a green mark on it."></picture>

*On the left a cloud of dozens of linked dots, the AI agents. A finished draft goes from them to a person, who puts a green mark on it.*

**On this page:** [How the work goes](#how-the-work-goes) · [Our own agents: 915 roles](#our-own-agents-915-roles) · [How we teach agents to work by our standards](#how-we-teach-agents-to-work-by-our-standards) · [Our own engineering environment: AION](#our-own-engineering-environment-aion) · [People learn to work with AI](#people-learn-to-work-with-ai) · [Shared memory](#shared-memory) · [One entrance for every project](#one-entrance-for-every-project) · [What technology gives the other projects](#what-technology-gives-the-other-projects) · [Software for others](#software-for-others) · [Where next](#where-next)

## How the work goes

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-tech-work-mobile.en.svg"><img src="../assets/sections/story-tech-work.en.svg" width="100%" alt="A task, a specialist agent, a reviewing agent, a person&#x27;s decision"></picture>

An AI agent is a program built on a language model and given one profession: a statistician, an editor, a sensor engineer. A person sets a task, the system finds the agent with the right profession, and that agent prepares a draft. Then another agent, whose job is to find errors, looks at the work. A person decides. Every run leaves a record: who did it, who checked it and what came out.

An example: in the [ASRP.media](../PRODUCT_MEDIA.md) newsroom 30 agents prepare drafts of articles, and every publication passes through two different people. No agent can publish anything on its own.

Another example, from the laboratory. The program in which several AI models scored images of blood plasma blind was made from part of the journal's application, and the code for the yeast experiment was modelled on it. In the test with plant photographs the frames are also shown mirrored: this shows whether a model picks the plant or just a side of the picture.

## Our own agents: 915 roles

The roles form a hierarchy, like departments in an institute: medicine, neuroscience, physics, electronics, biology, statistics, law, design, journalism. Each role has a written description: what the agent can do, which tools it uses and to whom it hands the work. If the right specialist is missing, the system says so, and a new role is described. 866 of the 915 roles have passed self-checking.

## How we teach agents to work by our standards

An agent writes fast, but it does not know by itself what matters to us. So every rule goes through three steps: we explain why it is needed, pass it to the agents and check the result. The example is open: it is the repository you are reading now. Its pages and pictures were put together by AI agents under our direction, and the rules and checks lie beside them, in the folders `tools` and `tests`.

- **A reader must be able to find a page.** Suppose an agent added a page in two languages. Both open, but if nothing links to them, a reader will not find them. A program catches this mistake: a [check](../../tests/test_hub.py) requires that every page is no more than two clicks from the main page and that a way back and a way on lead from it.
- **Lose nothing.** The texts of the earlier pages must not be shortened silently. A [program](../../tools/founder_text.py) compares each of their sentences with the current pages. If a sentence has changed, this must be recorded in the list of [what was, what is and why](../qa/TEXT_CHANGES.ru.md) (in Russian).
- **One number in two languages.** A number in the Russian picture must match the number in the English one. A [program](../../tests/test_figure_consistency.py) checks this too.

On 30 December 2026 the repository has 89 such tests, and anyone can run them. But a program does not catch everything. Here is a case from this very work. A test confirmed that the research section can be opened from the main page. But at first reading we ourselves missed the link to the full list of studies. So we gathered all 14 studies right in the section and moved the way to them to the very top. This was our own reading; we ran no separate test with readers. Whether a link's name makes clear where it leads, we look at together, walking the reader's route. And we check meaning against the primary sources: people do this, and a second, independent agent.

We work the same way in the laboratory and in the editorial office: a rule, a check and a record of every deviation. We do not publish our internal standards and role descriptions; only what you can open and run yourself is shown here.

## Our own engineering environment: AION

The team needs strong help from AI. But it does not want to hand its work to someone else's service unprotected, and it does not want to take a model at its word. So ASRP writes its own program, AION. It gives one window for different models and for all the agents, and a few rules:

- **Your own computer first.** Some models run right on it, with no internet.
- **To the cloud only through a filter.** Before sending, names, e-mail addresses and numbers are replaced with stand-in words and put back in the answer.
- **A person confirms an action.** An agent may write a file or run a command only after consent.
- **The checker is not the maker.** Work counts as unfinished until someone else accepts it.

<a href="../AION_AND_AGENTS.md"><img align="left" width="84" src="../assets/sections/tile-aion.svg" alt="AION and the agents hierarchy"></a>
**[AION and the agents hierarchy](../AION_AND_AGENTS.md)** · in development<br>
Today AION is an internal prototype. The aim is larger: to carry projects of especially complex technology from gathering documents to calculation and review. The same page has the hierarchy's figures and what is still to be done.<br clear="left">

AION is fitted to a kind of work with packages. Two are ready: IT, for repositories and plans, and Course, which compares a course with its version on the school's site. Packages for the newsroom and for course authors are planned in the same way.

## People learn to work with AI

Everyone at ASRP works this way: a task goes to an agent, and a result is accepted only with a record of its review. Staff and contractors are taught this. For everyone else the [Arcanum12th school](../SCHOOL.md) has the course AI Agents: it is on sale, and its programme is still being written.

## Shared memory

An agent must not invent facts about the company. So ASRP keeps an open memory: more than a thousand statements, each with its source and status. Its own agents read it, and so do outside AI assistants when asked about ASRP. More: [Memory and hubs](REPOSITORIES.md).

## One entrance for every project

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-tech-mobile.en.svg"><img src="../assets/sections/story-tech.en.svg" width="100%" alt="One account, choosing a paper, a course or a painting, a shared payment, access"></picture>

A reader signs up once and enters the school, the journal, the media outlet and the art marketplace under one name. A shared service, asrp.tech, stands behind this. Projects need no accounts or tills of their own, so a new one can start selling sooner.

<a href="../TECH_BACKBONE.md"><img align="left" width="84" src="../assets/sections/tile-backbone.svg" alt="asrp.tech: shared account and payment"></a>
**[asrp.tech: shared account and payment](../TECH_BACKBONE.md)** · running<br>
Who has signed in, whether the author is accredited, what is paid for: asrp.tech answers these. The shared account works; the shared payment is built. What a person may do next is up to each product.<br clear="left">

## What technology gives the other projects

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-links-tech-mobile.en.svg"><img src="../assets/sections/story-links-tech.en.svg" width="100%" alt="Technology already gives four platforms one account, the school a check of a course against the site, the newsroom agents&#x27; drafts, and itself takes facts from the open memory. Planned: AION picks an agent for a task, and part of the income from orders goes to research"></picture>

**Exists today**

- **One account.** The [school](../SCHOOL.md), [ASRP.media](../PRODUCT_MEDIA.md), [ASRP.science](../PRODUCT_JOURNAL.md) and [ASRP.art](../PRODUCT_ART.md) all use it.
- **AION → school.** An [AION](../AION_AND_AGENTS.md) package compares a course with its version on the site.
- **Agents → media.** They prepare drafts, people decide.

**Being built or planned**

- **AION → agents.** AION will choose the right agent for each task.
- **Orders → research.** ASRP wants part of the income from [contract engineering](../CONTRACT_ENGINEERING.md) to go to research.

[All links of this section in a diagram](../HOW_PROJECTS_CONNECT.md#shared-base).

## Software for others

<a href="../CONTRACT_ENGINEERING.md"><img align="left" width="84" src="../assets/sections/tile-contract.svg" alt="Contract engineering"></a>
**[Contract engineering](../CONTRACT_ENGINEERING.md)** · running<br>
ASRP's engineers also write software for outside clients: telephony, voice AI, platforms for office work. The main work there is not connecting programs but deciding in advance which system answers for which fact about a call. Two examples, clients not named, are in the [open portfolio](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public).<br clear="left">

## Where next

You have seen how people work with AI. Next: where the knowledge they read is kept. **[Memory and hubs →](REPOSITORIES.md)**

<a href="REPOSITORIES.md"><picture><source media="(max-width: 600px)" srcset="../assets/sections/gate-repos-mobile.en.svg"><img src="../assets/sections/gate-repos.en.svg" width="100%" alt="Memory and hubs"></picture></a>

**All ten doors**

<a href="COMPANY.md"><img src="../assets/sections/mini-company.en.svg" width="148" alt="About ASRP"></a> <a href="RESEARCH.md"><img src="../assets/sections/mini-research.en.svg" width="148" alt="Research and patents"></a> <a href="MEDIA_AND_JOURNAL.md"><img src="../assets/sections/mini-media.en.svg" width="148" alt="Media"></a> <a href="SCHOOL.md"><img src="../assets/sections/mini-school.en.svg" width="148" alt="School"></a> <a href="GMS_AND_GFS.md"><img src="../assets/sections/mini-gms.en.svg" width="148" alt="Consciousness economy"></a> <a href="ART_AND_GOODS.md"><img src="../assets/sections/mini-art.en.svg" width="148" alt="Art, devices, objects"></a> <a href="HOW_ASRP_EARNS.md"><img src="../assets/sections/mini-earn.en.svg" width="148" alt="How ASRP earns"></a> <a href="PARTNERS_AND_PATRONS.md"><img src="../assets/sections/mini-partners.en.svg" width="148" alt="For partners and patrons"></a> <img src="../assets/sections/here-tech.en.svg" width="148" alt="Technology and AI (you are here)"> <a href="REPOSITORIES.md"><img src="../assets/sections/mini-repos.en.svg" width="148" alt="Memory and hubs"></a>

[About ASRP](COMPANY.md) · [Research and patents](RESEARCH.md) · [Media](MEDIA_AND_JOURNAL.md) · [School](SCHOOL.md) · [Consciousness economy](GMS_AND_GFS.md) · [Art, devices, objects](ART_AND_GOODS.md) · [How ASRP earns](HOW_ASRP_EARNS.md) · [For partners and patrons](PARTNERS_AND_PATRONS.md) · **Technology and AI** · [Memory and hubs](REPOSITORIES.md)

[Main page](../../README.md) · [All pages](../README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#technology-and-ai) · [EN](TECHNOLOGY_AND_AI.md) · [RU](TECHNOLOGY_AND_AI.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)
