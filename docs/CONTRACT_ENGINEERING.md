**English | [Русский](CONTRACT_ENGINEERING.ru.md)**

[ASRP ecosystem](../README.md) → [Technology and AI](sections/TECHNOLOGY_AND_AI.md) → **Contract engineering**

<!-- section-nav:start -->
In this section: [One account and payment](TECH_BACKBONE.md) · [AION and 915 agents](AION_AND_AGENTS.md) · **Engineering by contract**

<!-- section-nav:end -->

<div align="center">

# ASRP Ecosystem — Contract engineering

</div>

> Statuses and figures on this page are as of 29 December 2026. Amounts come from signed acts and certificates; none is bank-confirmed yet.

---

ASRP's engineers build software for outside clients: telephony, voice AI, and platforms where AI agents do office work. Two finished engagements are backed by signed documents, for USD 41,666.67 and EUR 21,000. A third is finished and paid according to the owner; its documents are not on file yet.

The team uses the same skills for clients as for ASRP's own products.

## Why it matters on the money wheel

Most of the [money wheel](MONEY_WHEEL.md) turns through ASRP's own readers and buyers: a publication brings a reader, the reader buys a course or a product. Contract engineering is different. It is an outside inflow: a client pays for finished work, and the money can support research directly.

For clients A and B there are documents signed for each period of work.

## Engagements

Clients are not named, for confidentiality.

| Client | Field of work | Period | Documents on file | Amount | Evidence |
|---|---|---|---|---|---|
| **Client A** | Cloud telephony: connection to an office phone system (PBX), call routing and queue, voice AI | 2025–2026 | Contract; nine acts signed by both sides | USD 41,666.67 | by signed documents |
| **Client B** | AI-agent platform, including an agent that enters orders | 2025–2026 | Framework agreement, work orders, six service delivery certificates | EUR 21,000 | by signed documents |
| **Client C** | To be described when the documents are filed | To be added | Not on file yet | Not stated | finished and paid, owner-stated, not verified |

## What the public portfolio shows

The open repository [asrp-portfolio-public](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public) holds two anonymised cases of software ASRP has delivered. They are published separately from the table above and are not matched to its rows. The texts are ASRP's own account of its work and have not been independently verified.

| Case | What was built | ASRP's role | Status in the portfolio |
|---|---|---|---|
| [Multi-tenant AI-agent platform](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public/blob/main/projects/ai-agent-platform/README.md) | A business operator describes an agent in plain language, and the platform turns the description into a working one. The same agent can run in a website chat, in a mail client and as an autonomous e-mail processor. Each customer's data is kept apart. | Core engineering: the backend, agent deployment, e-mail processing, execution logs and the formal definition of an agent | in production, as of 20 August 2026 |
| [Cloud telephony platform](https://github.com/AdvancedScientificResearchProjects/asrp-portfolio-public/blob/main/projects/cloud-telephony-platform/README.md) | Three subsystems: integration with an external phone system; routing that rings everyone who is free and connects the first to answer; voice AI inside a live call | All three subsystems, from design to hardening | pilot, as of 11 July 2026 |

Two decisions from the telephony case show how the team works:

- **The voice model reports, the backend decides.** The model cannot end a call or report a value that did not come from a backend lookup. If the AI fails, the call falls back to an ordinary menu.
- **The voice agent is tested by a program.** It places a call, follows the model's actions, grades the result and repeats. Reviewing these runs exposed errors in how the agent transcribed digits and read dates.

The portfolio describes engineering scope, not business results. The telephony case gives no production-scale figures and makes no claim about the system after July 2026.

## What this work gives the ecosystem

Client code belongs to the client. What stays with ASRP is the approach and the experience.

| What was learned | Where it is useful in ASRP |
|---|---|
| How to describe an agent so that it can be checked, limited and launched again | The agents hierarchy: 915 specialist agents, each with a contract, tools and reviewers |
| Why "the model proposes, the system decides" is safer than trusting the model | AION, ASRP's control system, where a person approves an action before it runs |
| Why several narrow agents work better than one broad agent | The AI Agents course at the Arcanum12th school: on sale, programme in development |

ASRP has also written two closed specifications of its own in these fields: one for plug-in AI agents in business processes, one for voice AI on telephony platforms. They give the next similar project a prepared starting point.

More on the first two: [AION and the agents hierarchy](AION_AND_AGENTS.md). More on the course: [Arcanum12th school](SCHOOL.md).

## What is left to do

| Item | What exists | What is left |
|---|---|---|
| Bank confirmation | Signed acts and certificates for clients A and B | The owner checks the statements and adds exact data |
| Client C | The owner's statement that the work is finished and paid | File the documents, then add the field, period and amount |
| Portfolio | Two anonymised cases | A third case, if the client's terms allow it |
| Next contracts | Two cases and two specifications to show | New clients in voice AI and AI agents |

To discuss a project, write to info@asrp.tech.

<!-- page-nav:start -->
<!-- generated by tools/build_nav.py from docs/data/site_map.json; do not edit by hand -->

---

[← AION and the agents hierarchy](AION_AND_AGENTS.md) · [Technology and AI](sections/TECHNOLOGY_AND_AI.md)

[↑ Main page](../README.md) · [ASRP in five minutes](ASRP_IN_FIVE_MINUTES.md) · [All pages](README.md)

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--contract-engineering) · [EN](CONTRACT_ENGINEERING.md) · [RU](CONTRACT_ENGINEERING.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
