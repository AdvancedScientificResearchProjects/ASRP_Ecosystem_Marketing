**English | [Русский](TECHNOLOGY_AND_AI.ru.md)**

[ASRP ecosystem](../../README.md) → **Technology and AI**

# Technology and AI

We build our work around artificial intelligence. We have our own AI agents: 915 roles, from neuroscience to journalism. Our own engineering command centre, AION: we are building it to run software, engineering, research and education projects in one system. Our own shared memory, from which the agents take facts. The team is three people, and we always have the last word.

<picture><source media="(max-width: 600px)" srcset="../assets/sections/open-tech-mobile.en.svg"><img src="../assets/sections/open-tech.en.svg" width="100%" alt="On the left a cloud of dozens of linked dots, the AI agents. A finished draft goes from them to a person, who puts a green mark on it."></picture>

*On the left a cloud of dozens of linked dots, the AI agents. A finished draft goes from them to a person, who puts a green mark on it.*

**Straight to:** [agents](#our-own-agents-915-roles) · [AION](#aion-the-engineering-command-centre) · [shared memory](#shared-memory) · [engineering by contract](#engineering-by-contract)

<details><summary>Contents of the section</summary>

[How the work goes](#how-the-work-goes) · [Our own agents: 915 roles](#our-own-agents-915-roles) · [How we teach agents to work by our standards](#how-we-teach-agents-to-work-by-our-standards) · [AION: the engineering command centre](#aion-the-engineering-command-centre) · [People learn to work with AI](#people-learn-to-work-with-ai) · [Shared memory](#shared-memory) · [One entrance for every project](#one-entrance-for-every-project) · [What technology gives the other projects](#what-technology-gives-the-other-projects) · [Engineering by contract](#engineering-by-contract) · [Where next](#where-next)

</details>

## How the work goes

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-tech-work-mobile.en.svg"><img src="../assets/sections/story-tech-work.en.svg" width="100%" alt="A task, a specialist agent, a reviewing agent, a person&#x27;s decision"></picture>

An AI agent is a program built on a language model and given one profession: a statistician, an editor, a sensor engineer. A person sets a task, the system finds the agent with the right profession, and that agent prepares a draft. Then another agent, whose job is to find errors, looks at the work. A person decides. Every run leaves a record: who did it, who checked it and what came out.

An example: in the [ASRP.media](../PRODUCT_MEDIA.md) newsroom 30 agents prepare drafts of articles, and every publication passes through two different people. No agent can publish anything on its own.

Another example, from the laboratory. The program in which several AI models scored images of blood plasma blind was made from part of the journal's application, and the code for the yeast experiment was modelled on it. In the test with plant photographs the frames are also shown mirrored: this shows whether a model picks the plant or just a side of the picture.

## Our own agents: 915 roles

The roles form a hierarchy, like departments in an institute: medicine, neuroscience, physics, electronics, biology, statistics, law, design, journalism. Each role has a written description: what the agent can do, which tools it uses and to whom it hands the work. If the right specialist is missing, the system says so, and we describe a new role. 866 of the 915 roles have passed an internal check in use; there has been no outside review.

## How we teach agents to work by our standards

When we give an agent a new page, we explain how a reader should find it. In this repository we allow no more than two clicks from the main page to any page in the contents. We turned this rule into a [navigation test](../../tests/test_hub.py).

The test confirmed that the research section can be reached from the main page. But at first reading we ourselves missed the link to the full list of studies. So we gathered [all 14 studies](RESEARCH.md#projects-and-their-stages) right in the section and added a link to the list at the very top. A program does not see this: whether the road is clear we check ourselves, reading the page as a new reader would.

Two more checks help us [compare the numbers in the pictures](../../tests/test_figure_consistency.py) in both language versions and [find sentences that went missing](../../tools/founder_text.py). When we change a source text, we [record what we changed and why](../qa/TEXT_CHANGES.ru.md) (in Russian). We check meaning against the primary sources together with an independent agent. We do not publish our internal standards and role descriptions; here is only what you can open and run yourself.

## AION: the engineering command centre

AION (Artificial Intelligence Ontological Nexus) is ASRP's engineering command centre: our own system in which we run software, engineering, research and education projects. ASRP founder Denis Banchenko calls it "a ship-style control system for ASRP's software, engineering, scientific and educational products" (29 December 2026, translated from Russian). Today it is an internal prototype used only by our team.

AI models and agents are a part of this system, and they are not the ones in control. The roles are divided like this:

- **A person** sets the goal and confirms the actions that need permission: writing a file, running a command, pushing code.
- **AION** keeps the state of the work and applies the rules: who may act, what is started and what leaves the computer. Models propose, AION decides.
- **A separate reviewer**, not the one who did the work, checks the result against the acceptance criteria.

Work goes in missions. A mission is a goal together with the conditions on which the result can be accepted. It lives longer than one task and one model session: if a session breaks off, the steps done, the decisions taken and the open questions stay in the log, and the work is continued from the same place. This is what sets AION apart from a chat window with a model.

**Why a system of our own.** We work with closed material: drawings, calculations, unpublished data. It cannot be sent unprotected to an outside cloud service, and a model's report that the work is done cannot be accepted without a check. Hence four rules:

- **Local models first.** Some models run on the user's computer, without going to the network.
- **To the cloud through one controlled gateway.** Before a request is sent, e-mail addresses, phone numbers and card numbers are replaced with labels (pseudonymisation) and restored in the answer. This part is not complete: the gateway does not yet recognise names and free text.
- **A person confirms an action.** An agent may write a file or run a command only after approval; the decision stays in the action log.
- **The checker is not the maker.** Work counts as unfinished until another agent or a person accepts it, and that check can be repeated.

**What we are building it for.** The goal is larger than today's tool: to design, develop and reverse-engineer especially complex technology. An example of the intent: to reconstruct how an instrument is built from photographs and incomplete documentation. Several designs can be proposed from one photograph. The engineer needs to see which dimensions come from a drawing, which are estimated from the photograph and under which assumptions a calculation was made. If two designs fit the data, the result of the stage is a measurement that can tell them apart. This seven-step cycle is written in the specification and is not built yet: AION has not carried out a single project by it.

**Security Core: protecting the working environment for AION.** Permitting an action and giving access to resources are different decisions. An example: an engineer asks an agent to recalculate figures from published data. The agent needs the data set, the calculation code and a folder for the result. The engineer's accounts and the unpublished material of a neighbouring project are no part of this task, and the agent must not be able to reach them even if it makes a mistake. AION records which action is permitted. The other half belongs to Security Core, a separate project of ours: it keeps apart the environment where commands run, the storage of credentials and access to outside services. Its second task is to restore the working environment after a failure; for this we keep the history of settings and the results of checks against which a restored system can be compared. The project is in development. Connecting it to AION is a separate task and is not finished; a full restoration has not been tested yet, and there has been no independent assessment of the protection.

<a href="../AION_AND_AGENTS.md"><img align="left" width="84" src="../assets/sections/tile-aion.svg" alt="AION and the agents hierarchy"></a>
**[AION and the agents hierarchy](../AION_AND_AGENTS.md)** · in development<br>
Today AION is an internal prototype. The aim is larger: to carry projects of especially complex technology from gathering documents to calculation and review. The same page has the hierarchy's figures and what is still to be done.<br clear="left">

AION is fitted to a kind of work with packages. Two are ready: IT, for repositories and plans, and Course, which compares a course with its version on the school's site. Packages for the newsroom and for course authors are planned in the same way.

## People learn to work with AI

Everyone at ASRP works this way: a task goes to an agent, and a result is accepted only with a record of its review. Staff and contractors are taught this. For everyone else the [Arcanum12th school](../SCHOOL.md) has the course AI Agents: it is on sale, and its programme is still being written.

## Shared memory

An agent must not invent facts about the company. So we keep an open memory: more than a thousand statements, each with its source, date and verification status. Our own agents read it.

Every figure on these pages is tied to its statement in the memory. For example, "14 studies", "5 open repositories" and "11 publications and reports" are three different counts. The registry of the Research Hub lists 14 studies, 5 of them have an open repository, and 11 is the number of published papers and reports, counted apart from the studies. Before publication a program checks the pages against the memory: every statement on a page must carry the agreed wording and a link to its record in the memory, and the record itself must be allowed for outside use. Otherwise the check fails. All such statements are gathered on the page [Facts in memory](../MEMORY_FACTS.md). More: [Memory and hubs](REPOSITORIES.md).

## One entrance for every project

<picture><source media="(max-width: 600px)" srcset="../assets/sections/story-tech-mobile.en.svg"><img src="../assets/sections/story-tech.en.svg" width="100%" alt="One account, choosing a paper, a course or a painting, a shared payment, access"></picture>

A reader signs up once and enters the school, the journal, the media outlet and the art marketplace under one name. A shared service, asrp.tech, stands behind this. Projects need no account system or payment intake of their own, so a new one can start selling sooner.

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

## Engineering by contract

<a href="../CONTRACT_ENGINEERING.md"><img align="left" width="84" src="../assets/sections/tile-contract.svg" alt="Contract engineering"></a>
**[Contract engineering](../CONTRACT_ENGINEERING.md)** · running<br>
Our engineers also write software for outside clients: telephony, voice AI, platforms for office work. The main work there is not connecting programs but deciding in advance which system answers for which fact about a call. Two examples, clients not named, are in the [open portfolio](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public).<br clear="left">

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
