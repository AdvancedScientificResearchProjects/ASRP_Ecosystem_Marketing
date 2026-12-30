**English | [Русский](AION_AND_AGENTS.ru.md)**

[ASRP ecosystem](../README.md) → [Company](README.md#company) → **AION and the agents hierarchy**

<div align="center">

# ASRP Ecosystem — AION and the agents hierarchy

</div>

> Statuses and figures on this page are as of 29 December 2026. Every money figure here is a modelled estimate; none of them is income.

---

**AION** is, in the words of ASRP founder Denis Banchenko (29 December 2026, translated from Russian), "a ship-style control system for ASRP's software, engineering, scientific and educational products". The name stands for Artificial Intelligence Ontological Nexus. The **agents hierarchy** is its crew: a registry of 915 AI specialists, each with a profession, tools and a reviewer.

On the [money wheel](MONEY_WHEEL.md) the two stand in the "Operations and knowledge" part. They sell nothing themselves; they help a small team do more work and check it better.

## Why they were built

ASRP is a small team working on difficult technology, much of it confidential. Ordinary AI tools leave it with three problems:

- **Mistakes that look like success.** A model can get something wrong and still report that the job is done.
- **Confidential work.** Designs cannot simply be pasted into someone else's cloud service.
- **Modest computers.** A large model does not fit on an ordinary laptop.

Each principle of AION answers a practical need.

| Principle | Why |
|---|---|
| **One window** for every AI provider, local model and agent | Decisions stay in AION's own code, not with whichever provider is in use |
| **Approval before action** | Models make mistakes and cannot audit themselves. "Models propose; AION decides" |
| **Receipts and repeatable checks** | "A receipt is not proof": another person or agent must be able to run the check again |
| **Local models first**, one privacy gateway to the cloud | The work is confidential, so there is a single controlled way out |
| **Works on a weak laptop** | The team should not depend on expensive hardware |
| **As little typing as possible** | A person sets the goal; the system takes on the routine |

## How the parts fit together

| Part | What it is responsible for |
|---|---|
| **AION Command Center** | Control and state: plans, permissions, approvals, choice of model, evidence |
| **Agents hierarchy** | Craft: who does the work and who reviews it |
| **Models vault** | Local AI models that run on the team's own computers |
| **Company memory** | Knowledge: facts about ASRP with their sources and status |

The rule of thumb: **knowledge lives in repositories, craft in agents, control and state in AION.** AION reads the hierarchy where it is kept and makes no copy, so there is no second version to fall out of date. The memory, [ASRP_All_Memory](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory), is public and gives every copy of AION the same company context; see [The knowledge layer](KNOWLEDGE_LAYER.md). AION, the hierarchy and the vault are closed repositories.

## What AION is today

AION is a working **internal prototype** (release line 0.1.0-alpha): a desktop application in which a person talks to different models and agents from one window. Whenever a model wants to write a file, run a command or push code, an approval card appears, and the decision stays in the audit trail.

- **Platforms.** Linux is the reference build. The native macOS client is in development, and there is a Windows port.
- **Who uses it.** ASRP only, for now; this is the owner's decision.
- **What is not built yet.** The main design goal is that one short request, such as "develop a humanoid robot", runs a whole engineering project. AION cannot do this today.

### The planned protection layer

**Security Core** is ASRP's project for protecting the work of AI assistants, being developed as a protection layer for AION. Its purpose is to let an assistant do its job while the company's accounts and confidential materials stay out of its reach; it is an internal project in development, and it has not had an independent review.

## The hierarchy in numbers

| Measure | Value | What it means |
|---|---|---|
| Registered agents | 915 | Specialist roles, each with a written contract |
| Domains | 53 | Fields of work |
| Orchestrators | 48 | Agents that split up a task and coordinate others |
| Fully verified | 866 | Each passed its own execution self-test; this is not an outside review |
| Readiness | 94.64% | Share of verified agents: 866 of 915 |

*Source: the hierarchy's upgrade branch of 27 December 2026.*

An agent's contract says what it does, which tools it uses, who reviews it and whom to turn to when a question is beyond it. A task goes to the agent that owns the subject. If that agent lacks knowledge, it calls another. A separate reviewer then checks the result, because no agent may review its own work. Each step leaves a receipt.

## Forms of access to ASRP products

AION is becoming one more way to work with the products, next to the ones authors already have.

| Form of access | What it gives | Stage |
|---|---|---|
| **Web panels** | Authors and staff work in the browser | running |
| **Authors' personal-key servers** | An author connects an AI assistant to a product with a personal key. Journal: 38 tools; media: 29; school: 88; art: 49. The assistant drafts, uploads and submits for review | running |
| **AION packages: IT and Course** | IT covers plans, repositories, campaigns and review. Course compares a course repository with the school version so that nothing is lost | built |
| **AION packages: media, journal, electronics** | Named as the next ones | planned |

Author servers already run for four products: 204 tools that let an author's AI assistant prepare drafts; people publish.

A package is installed like a plug-in. It adapts AION to one department by adding pages, checks and tools, and calls on roles from the hierarchy instead of bringing its own agents.

**Publication stays with people.** None of the author servers can publish, and neither can a package: it sends a draft for review, and a person publishes under their own rights.

## "Replacing the staff": what is meant

The idea was first stated for the [ASRP.media](PRODUCT_MEDIA.md) newsroom. There, 30 agents prepare drafts, and two different people publish them. ASRP's CTO reads the idea more widely, as applying to all 915 roles.

The scale can be expressed as a **staffing equivalent of USD 122,731,000 per year** (modelled estimate). It takes the yearly salaries of a human team with the same 915 professions and multiplies them by readiness and test quality. The figure is:

- **not** income;
- **not** money spent;
- **not** the price of the hierarchy.

It shows how broad the set of professions is. It does not show that the agents already do the work of such a team.

## Capitalisation

Both systems are assets, so ASRP estimates their value. P50 is the median of the modelled range; 80% of the modelled scenarios fall between P10 and P90.

| Asset | P10 | P50 | P90 | Method and date |
|---|---|---|---|---|
| **Agents hierarchy** | USD 253,993 | **USD 439,448** | USD 735,514 | Cost approach (IVS 104), 20,000 Monte Carlo scenarios; run of 27 December 2026, 915 agents |
| **AION, as is** | USD 0.12M | **USD 0.74M** | USD 1.39M | 11 methods, 20,000 runs; 1 December 2026 |
| **AION, chain of title completed** | — | **USD 0.85M** | — | Same estimate |

"Chain of title" means the documents showing that all rights to the code belong to the company.

These are indicative internal estimates, not a certified appraisal and not investment advice. AION has no revenue, and the agents earn nothing yet. The staffing equivalent is never added to these values.

The estimate for the whole ecosystem is on the [Valuation](VALUATION.md) page. It uses the hierarchy run of 1 December 2026, when there were fewer agents, so its hierarchy figure is slightly lower.

## Where they sit in the money wheel

AION and the agents are not a point of sale. They work on the wheel in two ways:

- **They are meant to make each turn cheaper.** Agents already draft for the newsroom, and the Course package checks courses before review. The saving has not been measured yet.
- **They are assets in their own right,** with the estimated value shown above.

They also link to the [Arcanum12th school](SCHOOL.md): its AI Agents course, now in development, covers the same field.

## What is left to do

| Item | What exists | What is left |
|---|---|---|
| A whole project from one request | One window, approvals, agents and receipts | Build the full path from request to finished project |
| AION packages | IT and Course are built | Media, journal and electronics |
| Platforms | Linux reference build, Windows port | Finish the macOS client |
| Agent verification | 866 of 915 passed their own self-test | Verify the other 49; arrange an outside review |
| First retelling of a journal article | The newsroom of agents drafts; people publish | Retell one of the three [journal](PRODUCT_JOURNAL.md) articles in the media |
| Rights to AION | An estimate of the effect: from USD 0.74M to 0.85M | Complete the chain of title |
| Measured benefit | A model of the staffing equivalent | Record the time and money actually saved |

<!-- page-nav:start -->
<!-- generated by tools/build_nav.py from docs/data/site_map.json; do not edit by hand -->

---

[← Roadmap](ROADMAP.md) · [Company](README.md#company) · [The knowledge layer and GEO →](KNOWLEDGE_LAYER.md)

[Main page](../README.md) · [ASRP in five minutes](ASRP_IN_FIVE_MINUTES.md) · [All pages](README.md)

<!-- page-nav:end -->
