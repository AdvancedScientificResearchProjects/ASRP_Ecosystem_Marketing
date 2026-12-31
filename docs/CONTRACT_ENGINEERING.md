**English | [Русский](CONTRACT_ENGINEERING.ru.md)**

[ASRP ecosystem](../README.md) → [Technology and AI](sections/TECHNOLOGY_AND_AI.md) → **Contract engineering**

# ASRP Ecosystem — Contract engineering

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="assets/sections/header-contract-engineering-mobile.en.svg"><img src="assets/sections/header-contract-engineering.en.svg" width="100%" alt="Two documents represent projects with customer acceptance records. Bank confirmation of payment is unavailable."></picture>

*Two documents represent projects with customer acceptance records. Bank confirmation of payment is unavailable.*

<picture><source media="(max-width: 600px)" srcset="assets/sections/facts-contract-engineering-mobile.en.svg"><img src="assets/sections/facts-contract-engineering.en.svg" width="100%" alt="In short. 2 projects: finished and signed; Telephony: calls and voice AI; AI agents: for office work; 2 examples: open to read"></picture>

**On this page:** [Why it matters on the money wheel](#why-it-matters-on-the-money-wheel) · [Engagements](#engagements) · [What the public portfolio shows](#what-the-public-portfolio-shows) · [What this work gives the ecosystem](#what-this-work-gives-the-ecosystem) · [What is left to do](#what-is-left-to-do) · [Where next](#where-next)

<!-- section-nav:end -->

> Statuses and figures on this page are as of 29 December 2026. Amounts come from signed acts and certificates; none is bank-confirmed yet.

ASRP's engineers build software for outside clients: telephony, voice AI, and platforms where AI agents do office work. Two finished engagements are backed by signed documents, for USD 41,666.67 and EUR 21,000. A third is finished and paid according to the owner; its documents are not on file yet.

The team uses the same skills for clients as for ASRP's own products.

## Why it matters on the money wheel

Most of the [money wheel](MONEY_WHEEL.md) turns through ASRP's own readers and buyers: a publication brings a reader, the reader buys a course or a product. Contract engineering is different. It is an outside inflow: a client pays for finished work, and the money can support research directly.

For clients A and B there are documents signed for each period of work.

## Engagements

<picture><source media="(max-width: 600px)" srcset="assets/sections/open-contract-engineering-mobile.en.svg"><img src="assets/sections/open-contract-engineering.en.svg" width="100%" alt="An old telephone wired to a laptop, with two &quot;done&quot; marks above them. ASRP&#x27;s engineers have finished two projects for clients: a program for phone calls and a platform with AI agents. The clients are not named."></picture>

*An old telephone wired to a laptop, with two "done" marks above them. ASRP's engineers have finished two projects for clients: a program for phone calls and a platform with AI agents. The clients are not named.*

Clients are not named, for confidentiality.

<sub>Client · Field of work · Period · Documents on file · Amount · Evidence</sub>

<img align="left" width="64" src="assets/sections/in-chat-tech-164.svg" alt=""> **Client A**<br>Cloud telephony: connection to an office phone system (PBX), call routing and queue, voice AI<br>*Period:* 2025–2026<br>*Documents on file:* Contract; nine acts signed by both sides<br>*Amount:* USD 41,666.67<br>*Evidence:* by signed documents<br clear="left">

<img align="left" width="64" src="assets/sections/in-gear-tech-164.svg" alt=""> **Client B**<br>AI-agent platform, including an agent that enters orders<br>*Period:* 2025–2026<br>*Documents on file:* Framework agreement, work orders, six service delivery certificates<br>*Amount:* EUR 21,000<br>*Evidence:* by signed documents<br clear="left">

<img align="left" width="64" src="assets/sections/in-question-tech-140.svg" alt=""> **Client C**<br>To be described when the documents are filed<br>*Period:* To be added<br>*Documents on file:* Not on file yet<br>*Amount:* Not stated<br>*Evidence:* finished and paid, owner-stated, not verified<br clear="left">

## What the public portfolio shows

The open repository [asrp-portfolio-public](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public) holds two anonymised cases of software ASRP has delivered. They are published separately from the list above and are not matched to its rows. The texts are ASRP's own account of its work and have not been independently verified.

<sub>Case · What was built · ASRP's role · Status in the portfolio</sub>

<img align="left" width="64" src="assets/sections/in-gear-tech-188.svg" alt=""> **[Multi-tenant AI-agent platform](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public/blob/main/projects/ai-agent-platform/README.md)**<br>A business operator describes an agent in plain language, and the platform turns the description into a working one. The same agent can run in a website chat, in a mail client and as an autonomous e-mail processor. Each customer's data is kept apart.<br>*ASRP's role:* Core engineering: the backend, agent deployment, e-mail processing, execution logs and the formal definition of an agent<br>*Status in the portfolio:* in production, as of 20 August 2026<br clear="left">

<img align="left" width="64" src="assets/sections/in-chat-tech-140.svg" alt=""> **[Cloud telephony platform](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public/blob/main/projects/cloud-telephony-platform/README.md)**<br>Three subsystems: integration with an external phone system; routing that rings everyone who is free and connects the first to answer; voice AI inside a live call<br>*ASRP's role:* All three subsystems, from design to hardening<br>*Status in the portfolio:* pilot, as of 11 July 2026<br clear="left">

**What the real task was.** The phone system knows who is on the line right now. The platform's database knows what to show the operator on the screen. When they disagree, a call is lost or goes to two people at once. So the main work was not connecting one program to another. It was deciding in advance which system is responsible for which fact, and bringing the two back into agreement after every delay and every lost signal.

**An example of an error.** Sometimes a call from the queue was answered before the platform had time to record that it had arrived, and the call looked missed. Now the early message waits for its record and is not lost.

Two decisions from the telephony case show how the team works:

<img align="left" width="64" src="assets/sections/in-gear-tech.svg" alt=""> **The voice model reports, the backend decides.**<br>The model cannot end a call or report a value that did not come from a backend lookup. If the AI fails, the call falls back to an ordinary menu.<br clear="left">

<img align="left" width="64" src="assets/sections/in-chat-tech-92.svg" alt=""> **The voice agent is tested by a program.**<br>It places a call, follows the model's actions, grades the result and repeats. Reviewing these runs exposed errors in how the agent transcribed digits and read dates.<br clear="left">

The portfolio describes engineering scope, not business results. The telephony case gives no production-scale figures and makes no claim about the system after July 2026.

## What this work gives the ecosystem

Client code belongs to the client. What stays with ASRP is the approach and the experience.

<sub>What was learned · Where it is useful in ASRP</sub>

<img align="left" width="64" src="assets/sections/in-graph-tech-92.svg" alt=""> **How to describe an agent so that it can be checked, limited and launched again**<br>The agents hierarchy: 915 specialist agents, each with a contract, tools and reviewers<br clear="left">

<img align="left" width="64" src="assets/sections/in-check-tech-92.svg" alt=""> **Why "the model proposes, the system decides" is safer than trusting the model**<br>AION, ASRP's control system, where a person approves an action before it runs<br clear="left">

<img align="left" width="64" src="assets/sections/in-cap-tech.svg" alt=""> **Why several narrow agents work better than one broad agent**<br>The AI Agents course at the Arcanum12th school: on sale, programme in development<br clear="left">

ASRP has also written two closed specifications of its own in these fields: one for plug-in AI agents in business processes, one for voice AI on telephony platforms. They give the next similar project a prepared starting point.

More on the first two: [AION and the agents hierarchy](AION_AND_AGENTS.md). More on the course: [Arcanum12th school](SCHOOL.md).

## What is left to do

<sub>Item · What exists · What is left</sub>

<img align="left" width="64" src="assets/sections/in-seal-tech.svg" alt=""> **Bank confirmation**<br>Signed acts and certificates for clients A and B<br>*What is left:* The owner checks the statements and adds exact data<br clear="left">

<img align="left" width="64" src="assets/sections/in-doc2-tech.svg" alt=""> **Client C**<br>The owner's statement that the work is finished and paid<br>*What is left:* File the documents, then add the field, period and amount<br clear="left">

<img align="left" width="64" src="assets/sections/in-shelf-tech.svg" alt=""> **Portfolio**<br>Two anonymised cases<br>*What is left:* A third case, if the client's terms allow it<br clear="left">

<img align="left" width="64" src="assets/sections/in-pencil-tech.svg" alt=""> **Next contracts**<br>Two cases and two specifications to show<br>*What is left:* New clients in voice AI and AI agents<br clear="left">

To discuss a project, write to info@asrp.tech.

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Where next

You have seen what software ASRP makes. The next door shows where its open research and records are kept. **[Memory and hubs →](sections/REPOSITORIES.md)**

<a href="sections/REPOSITORIES.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/gate-repos-mobile.en.svg"><img src="assets/sections/gate-repos.en.svg" width="100%" alt="Memory and hubs"></picture></a>

**More behind this door**

<a href="TECH_BACKBONE.md"><img src="assets/sections/mini-tech-backbone.en.svg" width="148" alt="One account and payment"></a> <a href="AION_AND_AGENTS.md"><img src="assets/sections/mini-aion-and-agents.en.svg" width="148" alt="AION and 915 agents"></a> <img src="assets/sections/here-contract-engineering.en.svg" width="148" alt="Engineering by contract (you are here)">

[One account and payment](TECH_BACKBONE.md) · [AION and 915 agents](AION_AND_AGENTS.md) · **Engineering by contract**

**Back to the door:** [Technology and AI](sections/TECHNOLOGY_AND_AI.md)

**All ten doors:** [About ASRP](sections/COMPANY.md) · [Research and patents](sections/RESEARCH.md) · [Media](sections/MEDIA_AND_JOURNAL.md) · [School](sections/SCHOOL.md) · [Consciousness economy](sections/GMS_AND_GFS.md) · [Art, devices, objects](sections/ART_AND_GOODS.md) · [How ASRP earns](sections/HOW_ASRP_EARNS.md) · [For partners and patrons](sections/PARTNERS_AND_PATRONS.md) · [Technology and AI](sections/TECHNOLOGY_AND_AI.md) · [Memory and hubs](sections/REPOSITORIES.md)

[Main page](../README.md) · [All pages](README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--contract-engineering) · [EN](CONTRACT_ENGINEERING.md) · [RU](CONTRACT_ENGINEERING.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
