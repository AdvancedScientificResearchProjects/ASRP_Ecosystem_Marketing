**English | [Русский](VALUATION_RECONCILIATION.ru.md)** <!-- nav:start -->

[ASRP ecosystem](../../README.md) → [For partners and patrons](../sections/PARTNERS_AND_PATRONS.md) → [Market analysis hub](../MARKET_ANALYSIS.md) → **Valuation reconciliation**

<div align="center">

# ASRP Ecosystem — Market Analysis: the Valuation Against the Evidence Registers

</div>

<picture><source media="(max-width: 600px)" srcset="../assets/sections/header-market-valuation-reconciliation-mobile.en.svg"><img src="../assets/sections/header-market-valuation-reconciliation.en.svg" width="100%" alt="The two tags represent the deal price and revenue for one company. The review identifies companies for which both figures are available."></picture>

*The two tags represent the deal price and revenue for one company. The review identifies companies for which both figures are available.*

This page sets the market-facing assumptions of the project's valuation against the evidence registers. It is for readers of the valuation who want to know what the registers support and what they cannot settle.

**On this page**

- [0. How to read this page](#0-how-to-read-this-page)
- [1. What the evidence supports in the valuation](#1-what-the-evidence-supports-in-the-valuation)
- [2. Assumptions where a changed wording is proposed](#2-assumptions-where-a-changed-wording-is-proposed)
- [3. Assumptions the evidence cannot settle](#3-assumptions-the-evidence-cannot-settle)
- [4. Comparables the registers hold](#4-comparables-the-registers-hold)
- [5. Scenario design: inputs a bottom-up revenue scenario would need](#5-scenario-design-inputs-a-bottom-up-revenue-scenario-would-need)
- [6. Detail by assumption](#6-detail-by-assumption)

<!-- nav:end -->

This page sets the market-facing assumptions of [`docs/VALUATION.md`](../VALUATION.md) against the evidence registers in [`data/`](data/). `docs/VALUATION.md` and its model files are not changed by this page; every proposed wording below is a proposal for the owner to accept, adapt or decline. The page was reconciled on 2026-12-08, against the rows as they stood that day. Row ids are cited in square brackets; each derived figure carries the id of its row in [`MARKET_DERIVED.csv`](data/MARKET_DERIVED.csv), where the formula and the inputs are stored.

## 0. How to read this page

**What was reconciled.** `docs/VALUATION.md` and the model files it links: `docs/valuation/data/banchenko_market.json`, `capitalization.json`, `funding_programs.json`, `store_model.json` and `sales_forecast.json`, plus the money-engine claims and financial-edges files where the page relies on them. Cost-basis figures (the effort model, the measured repositories, the web-platform analogies, the journal cost layers) are replacement-cost measurements, not market assumptions, and are left alone.

**What counts as evidence.** Only rows in the registers: figures (with their status), players, views, gaps, derived rows, repository claims (ids `C…`) and scenario assumptions (ids `A…`). Repository files such as the funding or money-engine files are cited only to say what the repository itself states; they are not market evidence. Where a statement is quoted from the repository it is printed in code font.

**Verdict words.** *Supported*: a register row of the same kind agrees. *Partly supported*: it agrees on scale or on one definition only. *Contradicted*: a row of the same kind disagrees beyond rounding. *No evidence*: nothing in the registers bears on it. *Owner assumption*: a judgement that no market row could settle. Where [`MARKET_REPO_CLAIMS.csv`](data/MARKET_REPO_CLAIMS.csv) already holds a check result it is quoted, and any disagreement with it is stated.

**Terms.** *TAM*: the whole spending pool in a defined market, before any share is taken. *Reachable share*: the percentage of a TAM the page assumes ASRP could capture. *Envelope*: the total money a programme or contract might carry if won; not a value of ASRP. *EV*: probability times amount, as used in the page's funding table. *Multiple*: a price divided by a business measure. *Scenario design*: a list of the inputs a model would need, without the model's result.

**Statuses move.** Several rows were corrected after the first reading of this material. The statuses printed here are the current ones: for example the 5.6 % growth figure [R8-049] and the Kalshi fee revenue [R6-028] are SECONDARY rows, and the derived figures that rest on them inherit that.

[↑ Back to top](#)

## 1. What the evidence supports in the valuation

The page is more careful than most pre-revenue valuations, and several of its positions hold up against the registers.

- **It already separates fact from model.** The page labels stated, modelled and conditional figures ([`VAL:15-18`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L15-L18), [`VAL:268-271`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L268-L271), [`VAL:361-363`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L361-L363), [`VAL:410`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L410), [`VAL:443-445`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L443-L445), [`VAL:499-510`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L499-L510)), keeps frontier options outside every range, and says that AAWSAP is a programme cost and not a valuation ([`VAL:507`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L507)). Nothing in the registers contradicts these labels. Its stated sales are marked owner-stated and not verified in the repository's own files, and this is the right label: the registers cannot hold the project's own receipts.
- **Its price points can be placed against published list prices.** DAAT Crystal at $3,500 is 0.86 x the "from" price of a published frequency device [D67] and 2.33 x a Sens.ai headset [D66]; the chocolate at €50 per 80 g is 0.61 x To'ak's Signature bar per 100 g [S09] and 0.14 x its most expensive aged reserve bar [D78], which is listed at $240 per 50 g [R17-114]. The check result for both prices is `unconfirmed` [C09] [C08], because no like-for-like product was found [R12-G08] [R12-G17]; neither price shows demand, and without a like-for-like product neither can be called in or out of market.
- **Some market figures it quotes are right on a stated definition.** The 5.6 % growth figure matches its source [C05] [R8-049]; the $25B NFT peak matches DappRadar's organic trading volume of $25.1 billion in 2021 [C03] [R9-006]; and the sleep-comfort TAM of `$30–100B` [C10] brackets two agency estimates of a similarly named sleep-aids market, $49.1 billion [R8-037] and $91.76 billion [R8-040] (THIRD-PARTY ESTIMATE, methods not public, 1.87 x apart [D49]), so it is consistent with them on scale only.
- **Raises above the crowdfunding base goal have occurred.** Two readable health or sleep-wearable campaigns raised more than its upper end: Oura's $650,000 is 2.60 x [D60] and Neuroon's $438,574 is 1.75 x [D68]; Kickstarter reports its best year for Design & Technology in 2025 [R12-V11]. The caveat is that both were readable because they succeeded and no distribution of raises could be read [R12-G04] [R9-G02], so how likely such a raise is cannot be said.
- **The lower funding probabilities sit within public success rates; the highest does not.** The judgement ranges run from 2 % to 40 %; public rates in the registers run from 2 % for QazInnovations stage 1, 20 of 990 [R29-026], to 27.7 % for Kazakhstan science grants [R22-119], so 40 % is above every public rate held, and none of these rates is the programme in the table or adjusts for the 0/12 record. The rates held include NIH competing research project grants 19.1 % [R22-135], 20.7 % [R22-139], 21.3 % [R22-143], 18.5 % [R22-147] and 13 % [R22-151] for FY2021 to FY2025, and Kazakhstan science grants 27.7 % [R22-119]. The page anchors them on its own 0/12 record. DARPA's Defense Sciences Office accepts non-US proposers [R29-046] [R29-V01], so the DARPA line is at least open; the NCI ask of `$300,500` is below the SBIR/STTR Phase I limit of $335,937 [R11-001].
- **The defence envelope's order of magnitude has one real anchor.** The single documented programme of this kind, AAWSAP, received $22 million [R17-023], inside the `$5–25M` envelope.
- **The journal mechanism is real at the infrastructure level.** A DOI prefix is cheap to hold: $275 a year [R14-031] and $1.00 per current article [R14-032]; routes for new journals to be indexed exist [R14-V07] [R14-V09]; and article-fee levels for indexed journals are well documented: the average actually paid in OpenAPC is 2,108 EUR [D40], PLOS ONE charges $2,477 [R18-062].
- **Its revenue lines are small next to its own TAM arithmetic.** The page's revenue lines are two to three orders of magnitude below what its reachable-share table implies (section 2, item 6) [S04]; the registers cannot say which of the two is right, and the table's percentages are owner judgement.

[↑ Back to top](#)

## 2. Assumptions where a changed wording is proposed

Proposed wording only. Each item lists the register rows it rests on. Where a row of the registers is an agency estimate or a secondary copy, the proposed sentence says so.

<details><summary><b>Items 1–18 — printed and proposed wording, with the register rows</b></summary>

**Item `1`** · Line(s): [`VAL:327`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L327) (`BM:4-7`)

- *Currently printed:* `Global sleep economy: $400–600B (pillows, bedding, devices, pharma, food, services)`
- *Proposed wording:* "Global sleep economy: no source with a published method supports $400–600B. The only method-publishing figure found is the Global Wellness Institute's 'senses, spaces and sleep' consumer spending, $120.3 billion in 2025 — a different definition."<br>*Register rows it rests on:* [R8-034] [D50] [C02] [R8-G01] [R19-G02]

**Item `2`** · Line(s): [`VAL:328`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L328) (`BM:9-10`)

- *Currently printed:* `NFT market: peaked at $25B (2021), now ~$10B`
- *Proposed wording:* "NFT trading volume: $25.1 billion in 2021 on DappRadar's organic-volume definition; CryptoSlam sales volume $8.83 billion in 2024 and about $5.63 billion in 2025 (all second-hand). These are traded values, not marketplace revenue; at a 1.0% platform fee the 2025 fee pool is $56,300,000."<br>*Register rows it rests on:* [R9-006] [R9-004] [R9-005] [R9-013] [S07] [C03] [C04] [D54]

**Item `3`** · Line(s): [`VAL:326`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L326)

- *Currently printed:* `Lucid-dreaming research interest grows 5.6%/yr`
- *Proposed wording:* "Lucid-dreaming research publications grew on average 5.60 % a year in Scopus, 1966–2019 (Pepe 2020, read in a secondary copy). This measures research output, not consumer demand."<br>*Register rows it rests on:* [R8-049] [C05]

**Item `4`** · Line(s): [`VAL:329`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L329)

- *Currently printed:* `TDI test 5/18 subjects dreamed the product`
- *Proposed wording:* Remove, or mark "not checked: no register row".<br>*Register rows it rests on:* none

**Item `5`** · Line(s): [`VAL:330`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L330)

- *Currently printed:* `Cocoa stock rose ~90% after the Banchenko-Market article`
- *Proposed wording:* Remove. If a cocoa line is wanted: "Cocoa prices (World Bank monthly average) rose 21.7 % from Aug to Dec 2023 and 182 % by Apr 2024; no source links the rise to the article."<br>*Register rows it rests on:* [D21] [D22] [R4-058] [R4-G01] [C06]

**Item `6`** · Line(s): [`VAL:332-341`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L332-L341) (`BM:13-85`)

- *Currently printed:* the "ASRP-reachable slices" table
- *Proposed wording:* Retitle "Owner judgement — not evidence". Add a column "implied revenue per year": sleep comfort $3,000,000 … $100,000,000; lucid-dreaming education $1,000,000 … $25,000,000; NFT $50,000 … $125,000,000; consciousness tokens $1,000,000 … $200,000,000; GFS $500,000 … $250,000,000; stress $1,000,000 … $50,000,000. Add a sentence that these exceed the page's own revenue lines by one to three orders of magnitude. Replace the sleep-comfort TAM source with the two agency sleep-aids estimates and their caveat; mark the other TAMs "no sourced figure".<br>*Register rows it rests on:* [S04] [S05] [D95] [D96] [D97] [D98] [D99] [R8-037] [R8-040] [D49] [R9-024] [C10] [C11] [C12] [C13] [C18]

**Item `7`** · Line(s): [`VAL:297`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L297); `FP:87-102`

- *Currently printed:* `Templeton, p 2–5%, EV $96,250`
- *Proposed wording:* "John Templeton Foundation — generally does not grant to individuals or for-profit entities; reachable only through a non-profit partner or vehicle. EV $0 for an ASRP company applicant until such a route is named." Recompute the portfolio total.<br>*Register rows it rests on:* [R30-117] [R30-118] [R30-116] [D90] [D91]

**Item `8`** · Line(s): [`VAL:300`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L300) vs [`VAL:394`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L394)

- *Currently printed:* "pending" vs "systemically cancelled"
- *Proposed wording:* Make the two lines agree (an owner fact). Add: "SBIR requires more than 50 % ownership by US citizens or permanent residents and US performance of the work; the applicant's eligibility is not evidenced here."<br>*Register rows it rests on:* [R11-003] [R29-012] [R11-001] [R26-019]

**Item `9`** · Line(s): [`VAL:145`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L145), [`VAL:507`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L507); `CAP:24`

- *Currently printed:* `AAWSAP ~$10M/2yr`
- *Proposed wording:* "AAWSAP received $22 million in two appropriations (FY2008 $10M, FY2010 $12 million) and ended in 2012."<br>*Register rows it rests on:* [R17-023] [R17-024] [R6-005] [R6-006] [D29] [D93]

**Item `10`** · Line(s): [`VAL:36`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L36), [`VAL:146`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L146), [`VAL:282`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L282), [`VAL:388`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L388)

- *Currently printed:* `$5–25M per program … AAWSAP-class`
- *Proposed wording:* Keep the envelope but add: "The only documented programme of this class totalled $22 million. Small-business routes are capped at $2.58 million (SBIR Phase I + II) and require US majority ownership; the EU Defence Fund excludes non-associated third countries; DARPA's DSO BAA accepts non-US proposers. AARO reported finding no UAP reverse-engineering programmes (second-hand)."<br>*Register rows it rests on:* [R17-023] [D74] [R11-003] [R11-012] [R29-046] [R11-014]

**Item `11`** · Line(s): [`VAL:401-408`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L401-L408)

- *Currently printed:* `median raise ~$30–150K … top decile $1–2M`
- *Proposed wording:* "No distribution of raises could be read. Two health / sleep-wearable campaigns raised $650,000 and $438,574 — known successes, not a median. Net of Kickstarter's 5 % fee and 3 % + $0.30 per-pledge processing."<br>*Register rows it rests on:* [R9-G02] [R12-G04] [R9-055] [R12-039] [D60] [D68] [R21-023] [R21-024] [D88]

**Item `12`** · Line(s): [`VAL:379`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L379); `SM:44`

- *Currently printed:* `Sanity check: base year-1 orders ≈6% of audience — plausible with active marketing`
- *Proposed wording:* "Base year-1 units equal about 6.18 % of an assumed 20K audience (owner figure, counting each bar as an order). No conversion benchmark is held in the registers. The base is 89.7 x average Etsy sales per active seller, on the register's mixed perimeter; ASRP's stated sales (owner-stated, not verified) would be 18.0 x that average if confirmed."<br>*Register rows it rests on:* [D81] [D59] [D58] [D79]

**Item `13`** · Line(s): [`VAL:270-283`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L270-L283)

- *Currently printed:* revenue table without costs
- *Proposed wording:* Add a note: "Comparable consumer companies spend 22.3 % to 41 % of revenue on sales and marketing; these lines are gross revenue before acquisition cost." Add an "evidence" column pointing to S02 (education), S03 (affiliate), S01 (APC).<br>*Register rows it rests on:* [R25-079] [R25-081] [R25-077] [D107] [S01] [S02] [S03]

**Item `14`** · Line(s): [`VAL:122`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L122)

- *Currently printed:* `pre-seed comparables, fundability-corrected`
- *Proposed wording:* Add: "held in the sibling AION model; this repository's market registers contain no pre-seed or seed valuation."<br>*Register rows it rests on:* none (see section 4)

**Item `15`** · Line(s): [`VAL:348`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L348)

- *Currently printed:* `The loop is running today (media is live, banners active …)`
- *Proposed wording:* "Media is live; affiliate terms and commission are not located and no affiliate revenue is recorded." (the repository's own money-engine files mark the commission rate UNKNOWN and the affiliate terms "not located")<br>*Register rows it rests on:* none in the registers

**Item `16`** · Line(s): [`VAL:427`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L427)

- *Currently printed:* `first 25 paying subscriptions ≈ +$15–30K/yr`
- *Proposed wording:* State the implied $600 … $1,200 per subscription and mark it "assumption — no subscription price in the registers"; give article-fee levels with the indexed-journal caveat.<br>*Register rows it rests on:* [D94] [D40] [D39] [R18-062] [S01]

**Item `17`** · Line(s): [`VAL:80`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L80), [`VAL:280`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L280)

- *Currently printed:* `$35K stated`
- *Proposed wording:* "`$35K` stated (contracts/prepayments, shipment pending; owner-stated, not verified)", as in [`VAL:44`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L44).<br>*Register rows it rests on:* none (owner fact)

**Item `18`** · Line(s): `FP:19`

- *Currently printed:* `"ev": 112500`
- *Proposed wording:* Correct to 93,750 or remove the stale field: p 0.075 on the midpoint of the envelope gives $93,750, which is the `ev_usd` field.<br>*Register rows it rests on:* [D92]

</details>

[↑ Back to top](#)

## 3. Assumptions the evidence cannot settle

These are owner assumptions or owner facts. They should stay in the valuation, labelled as owner judgement; the registers neither support nor contradict them, and this is a neutral finding, not a criticism.

- **Stated sales and the patron history.** The owner-reported orders and sales of $38,240 (commercial validation) and the patron history of `≈$164.1K` (community support — a separate metric, never revenue) are company self-reported; they need receipts, not market rows. The repository's claims file marks both product lines owner-stated and not verified, and its financial-edges file says neither has been received. The only cross-check the registers allow is a scale reference: if confirmed, the stated sales would be 18.0 x average Etsy sales per active seller [D79].
- **Reachable-share percentages.** All reachable-share percentages in `banchenko_market.json` are judgement by construction. What the registers can show is the revenue they imply (section 2, item 6).
- **Grant and contract probabilities.** The probabilities in `funding_programs.json` are described by the page as "playbook-adjusted judgement"; the registers bound them with public success rates but none of those rates is the programme in the table or adjusts for the applicant's own record. Reference rates held: the EIC Accelerator received 923 full applications at its 1 October 2025 cut-off [R22-078] and, in an evaluation round announced on 17 February 2026 whose cut-off the page does not print, selected 61 companies [R22-081]; 61 of 923 is 6.61 % [D89] only if both figures refer to the same cut-off, and 60 positively assessed applications went unfunded for lack of budget [R22-V05]; QazInnovations contracts signed per applications, 20 of 990 [R29-026] and 7 of 33 [R29-029]. No success-rate row exists for DARPA [R6-G05], NSF, FQxI or Templeton. Also an owner decision: whether to apply through a non-profit vehicle, which matters for Templeton.
- **Valuation weights and ranges.** Scorecard, Berkus and risk-factor weights, the VC-method exit assumptions and the base and upside ranges; the registers hold no pre-seed or seed valuation of any company (section 4).
- **Traction, IP and audience.** The traction multiplier (`0.5–1×`), the IP post-grant range, the audience value and the maturity discounts. A search of the figure register for a patent returned no row, and no row holds ASRP's audience.
- **Store parameters.** Store ramp, audience size, store build cost and unit volumes; `USD/EUR 1.08` (no FX row). The base scenario is 3.60 x stated crystal units and 20.0 x stated bars [D80]. No register row speaks to demand for either product [R12-G08] [R12-G17].
- **Validation envelopes and frontier assumptions.** The validation envelopes and the `5%` replication probability; the frontier probabilities and the `25%` a year discount rate. No licensing or replication-probability row exists.
- **Programme budgets.** The Temporal Engineering Initiative budget.
- **Model consistency.** [`VAL:493`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L493) against [`VAL:261`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L261) and `CAP:46-49` print different conservative ranges (`$1.2–2M` against `$1.5–2.2M`); making the two agree is an owner model choice.

[↑ Back to top](#)

## 4. Comparables the registers hold

A *valuation* comparable needs a price (deal value or round valuation) and, to form a multiple, a business measure of the same company for a comparable period. The registers hold a handful of such pairs, all for companies far larger and later-stage than any ASRP direction. They also hold many *operating* comparables (revenue per member, take rates, marketing share of revenue) and *funding* comparables (grant ceilings, success rates), which are more useful at ASRP's stage. The multiples below are derived rows and mix the statuses of their inputs.

### 4.1 Price-to-revenue pairs that can be formed

*The parenthesis after the company name is the direction of the ecosystem it might inform.*

<details><summary><b>Price-to-revenue pairs — 6 pairs: price, revenue, multiple, caveat</b></summary>

**Oura (DAAT / Inspira-X wearables)**

- *Price row:* $11 billion, company statement, 2026-03-05 [R5-030]
- *Revenue row:* FY2025 revenue $907.9 million [R12-014]
- *Multiple:* 12.1 x [D100]
- *Caveat:* Late-stage and profitable (nine-month net income $60.8 million [R12-019]); the valuation is the company's own statement; hardware plus subscription. Not transferable to a pre-revenue single-product seller.

**Calm (sleep / meditation media; education)**

- *Price row:* $1B valuation at Series B, 2019-02 [R19-003] (PUBLIC BUT OLD, company statement)
- *Revenue row:* $150 million run rate, Feb 2019 [R19-002] (SECONDARY, company statement)
- *Multiple:* 6.67 x [D101]
- *Caveat:* Seven years old; run rate, not audited revenue; both figures self-reported.

**Kalshi (GFS forecasting, weakly)**

- *Price row:* Series F $22 billion, 2026-05-07 [R20-1392]; Series G $40 billion post-money, 2026-10-29 [R20-1388]
- *Revenue row:* 2025 fee revenue $263.5 million [R6-028] (SECONDARY)
- *Multiple:* 83.5 x [D102] and 152 x [D103]
- *Caveat:* A regulated exchange [R6-034]; revenue from trading fees, not forecast sales; valuation dated after the revenue year; revenue second-hand.

**Olipop (none of ASRP's directions; gut-health beverage)**

- *Price row:* $1.85 billion Series C, 2025-02 [R3-031]
- *Revenue row:* $400 million annual sales 2024 [R3-032]
- *Multiple:* 4.62 x [D104]
- *Caveat:* Consumer packaged goods; both rows SECONDARY; shown only because it is a complete pair.

**Corteva / Stoller (agri research direction)**

- *Price row:* $1.2 billion acquisition [R20-1310]
- *Revenue row:* more than $400 million forecast 2022 revenues [R20-1311] (buyer forecast, a lower bound)
- *Multiple:* at most 3.00 x [D105]
- *Caveat:* An established global biostimulants company; strategic buyer; <!-- claim:s-mkt-agri-lab-stage -->ASRP's agri study is lab-stage<!-- /claim:s-mkt-agri-lab-stage -->.

**Simply Good Foods / OWYN (none; sports nutrition)**

- *Price row:* $280 million [R20-1305]
- *Revenue row:* $120 million expected 2024 net sales [R20-1306] (buyer estimate)
- *Multiple:* 2.33 x [D106]
- *Caveat:* Shown for completeness only.

</details>

Pairs that **cannot** be formed from the registers: Coloplast / Kerecis, enterprise value up to $1.3 billion [R20-1307] against revenue of DKK 510 million [R20-1308], with no FX row to convert; PepsiCo / poppi at $1.95 billion [R3-030] [R13-025], with no poppi revenue row; WHOOP at $10.1 billion [R20-1399], Polymarket at $8 billion pre-investment [R6-030], Neuralink at $9B pre-money [R5-015] (SECONDARY), Blackrock Neurotech's $200 million Tether investment [R11-042] (SECONDARY) and Anthropic at $183 billion [R20-1395] (the maker of the assistant that helped write this analysis, so a party to the market), with no revenue rows; Coursera / Udemy, where only the 0.800 share exchange ratio is printed and no USD price [R20-1303] [R20-G01].

### 4.2 Comparables by ecosystem direction

*For example, [`VAL:280`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L280) points to the DAAT Crystal and Inspira-X sales model.*

<details><summary><b>Comparables by direction — 14 directions</b></summary>

- **DAAT Crystal / Inspira-X ([`VAL:280`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L280), [`VAL:441`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L441))**<br>*What could serve as a comparable:* Oura 12.1 x [D100]; list prices: Healy Pro $4,049 [R12-007], Sens.ai $1,500 [R12-004], Muse S Athena $474.99 [R19-027], Prophetic headbands [R19-032] [R19-033]; Oura sales and marketing 22.3 % of FY2025 revenue [D107]; crowdfunding raises Oura $650,000 [R9-055], Neuroon $438,574 [R12-039]<br>*Caveat:* Oura is a profitable late-stage hardware and subscription company; list prices are of different products [D66] [D67]; the raises are known successes<br>*Valuation comparable:* Only Oura, and not transferable. **No comparable for a $3,500 crystal.**

- **19-channel chocolate ([`VAL:281`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L281))**<br>*What could serve as a comparable:* To'ak $55 per bar [R4-108], $240 per 50 g [R17-114], $19 entry bar [R17-115]; Lindt EBIT CHF 971.0m on sales CHF 5.92bn [R12-P22]; Hershey advertising 5.23 % of net sales [D109]<br>*Caveat:* Price rows are one maker's list prices; Lindt and Hershey are global incumbents<br>*Valuation comparable:* **No valuation comparable.**

- **Arcanum12th education ([`VAL:276`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L276))**<br>*What could serve as a comparable:* Gaia $110 revenue per member [D37], net loss $4.5 million [R18-084], selling and operating expenses 82.7 % of revenue [D110]; Mindvalley $299 [R19-007] and $499 [R7-071] a year, revenue "$150 million" undated [R19-004] (SECONDARY, said by a company manager); Thinkific take rate 15.9 % of creator GMV [D38]; Kajabi median lifetime $3,653 [R18-058]; Udemy sales and marketing 41 % [R25-079], Coursera 33.8 % [R25-081]; Russian lucid-dreaming courses 9,999 RUB [R28-035], 11,800 RUB [R28-033] and 19,800 RUB [R28-034]; Calm 6.67 x [D101] (2019)<br>*Caveat:* Listed companies are 100 to 1,000 times ASRP's stated scale; the Kajabi median is lifetime, not annual<br>*Valuation comparable:* **No current valuation comparable** (Calm only, 2019, self-reported).

- **ASRP.science journal ([`VAL:424-428`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L424-L428))**<br>*What could serve as a comparable:* PLOS total revenues $49.2 million [R18-064] and gross publication fees $44,871 thousand [R18-065]; article fees: OpenAPC 2,108 EUR [D40], PLOS ONE $2,477 [R18-062], Nature Communications $7,350 [R7-057], Frontiers $2,511 [R7-058] (self-reported); margins: Wiley Research adjusted EBITDA 33.2 % [R7-061], RELX STM adjusted operating margin 38.1 % [R7-P12]; Crossref fees [R14-031] [R14-032]<br>*Caveat:* Indexed journals with long publication records; PLOS is a non-profit<br>*Valuation comparable:* **No valuation comparable.**

- **ASRP.media / YouTube / affiliate ([`VAL:275`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L275))**<br>*What could serve as a comparable:* YouTube 55 % long-form share [R7-017] and the 1,000-subscriber threshold [R7-019]; Amazon 4.50 % on physical books [R7-006]; YouTube ads $40,367 million [R25-139]<br>*Caveat:* Rates are platform terms, not outcomes for a small channel<br>*Valuation comparable:* **No valuation comparable.**

- **ASRPshop + Inspira-X crowdfunding ([`VAL:371-379`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L371-L379), [`VAL:401-408`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L401-L408))**<br>*What could serve as a comparable:* Etsy gross merchandise sales per active seller $2,128 [D58]; Etsy marketing 31.7 % of revenue [R25-088]; Shopify revenue 3.07 % of GMV [D56]; Kickstarter 5 % [R21-023] plus 3 % + $0.30 [R21-024]; raises as in the first row<br>*Caveat:* The Etsy average includes many hobby sellers; fee rows are platform terms<br>*Valuation comparable:* **No valuation comparable.**

- **GFS forecasting ([`VAL:279`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L279), [`VAL:340`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L340))**<br>*What could serve as a comparable:* Kalshi 83.5 x [D102] and 152 x [D103]; Polymarket $8 billion pre-investment [R6-030]; Robinhood event-contracts revenue $156 million in Q2 2026 [R6-031]; Metaculus grants $2,750,000 [R18-031] to $3,296,000 [R18-030]<br>*Caveat:* Exchanges earn trading fees; ASRP plans to sell forecasts; Metaculus shows the grant route, not a sales market<br>*Valuation comparable:* **No comparable for selling forecasts.**

- **Kapusta.money / ASRP.exchange tokens and NFT ([`VAL:338-339`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L338-L339), [`VAL:357-359`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L357-L359))**<br>*What could serve as a comparable:* OpenSea fees 1.0 % [R9-013] and 10 % [R15-005]; AFSA licence costs $98,000 [R21-028] plus $30,000 a year [R21-030]; Coinbase sales and marketing $1,058.6 million [R25-089]; crypto venture investment $20 billion in 2025 with NFT interest waning [R26-085] [R26-V01]<br>*Caveat:* No NFT-platform deal or revenue pair; the largest crypto rounds went to exchanges and payments [R26-089]<br>*Valuation comparable:* **No comparable.**

- **ASRP.art ([`VAL:172`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L172), [`VAL:147`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L147))**<br>*What could serve as a comparable:* Artnet AG revenue 22,242 k [R20-1383] and Marketplace segment 7,752 k [R20-1384] (currency symbol lost in the PDF); Auction Technology Group revenue $190,151 thousand [R27-023]; Art Basel / UBS global art sales $59.6 billion [R8-001], behind the art-market check [D44]<br>*Caveat:* Listed incumbents; no deal price<br>*Valuation comparable:* **No valuation comparable.**

- **Research licensing: plasma, agri, yeast, wound healing ([`VAL:278`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L278), [`VAL:438-440`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L438-L440))**<br>*What could serve as a comparable:* Stoller at most 3.00 x [D105]; Kerecis enterprise value up to $1.3 billion [R20-1307], revenue in DKK only; Biotest revenue EUR 648.9 million with negative EBIT [R15-P10]; drug development cost $172.7 million and $879.3 million with failures [R13-019] [R13-021]<br>*Caveat:* All are commercial companies or industry averages; no licence or royalty row<br>*Valuation comparable:* **No comparable for licensing unreplicated protocols.**

- **UAP / defence programme ([`VAL:36`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L36), [`VAL:146`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L146), [`VAL:282`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L282))**<br>*What could serve as a comparable:* AAWSAP $22 million, FY2008 + FY2010, ended 2012 [R17-023] [R17-024]; DARPA BEST $16.725 million [R17-022]; CDMRP lines $10.0 million [R6-004] to $370 million [R6-003]; SBIR Phase I + II $2.58 million [D74]; EDF small-business sub-call up to €60,000 [R22-109]<br>*Caveat:* Government programme budgets, not private valuations (the page says so at [`VAL:507`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L507))<br>*Valuation comparable:* Programme-cost comparable only; **no valuation comparable.**

- **Grants and foundations ([`VAL:295-307`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L295-L307))**<br>*What could serve as a comparable:* NIH success 13 % [R22-151] to 21.3 % [R22-143]; EIC 61 selected [R22-081] against 923 full applications at the 1 October 2025 cut-off [R22-078], 6.61 % [D89] only if both refer to the same cut-off, and a grant ceiling of EUR 2.5M [R30-107]; NSF Seed Fund up to $2 million, about 400 companies a year [R22-127] [R22-128]; Kazakhstan science grants 27.7 % [R22-119] and Science Fund cap 250 000 000 tenge [R29-030]; QazInnovations 20 of 990 [R29-026] to 7 of 33 [R29-029]; Space Florida $200,000 [R29-037]<br>*Caveat:* Each has eligibility rules: US ownership [R11-003]; EU establishment [R30-106]; Kazakhstan residency [R22-113]; Templeton excludes for-profits [R30-117]<br>*Valuation comparable:* Funding comparables, not valuation comparables.

- **AION / Agents Hierarchy (AI) ([`VAL:122`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L122), [`VAL:136-137`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L136-L137))**<br>*What could serve as a comparable:* Macro flows only: global private AI investment $344.7 billion [R18-086], AI venture funding $211 billion [R31-043]; Anthropic $183 billion [R20-1395] (a party to the market)<br>*Caveat:* No pre-seed or seed AI valuation in the registers; the AION model's own comparables live in a sibling repository and were not checked here<br>*Valuation comparable:* **No comparable.**

- **Patron traction ([`VAL:144`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L144), [`VAL:277`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L277))**<br>*What could serve as a comparable:* Patreon cumulative creator payouts $10 billion [R7-046] (SECONDARY)<br>*Caveat:* A platform total<br>*Valuation comparable:* **No comparable.**

</details>

**Marketing share of revenue — a cross-direction comparable the page does not use.** The revenue lines in [`VAL:273-283`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L273-L283) and the store model carry no customer-acquisition cost apart from a store build. The registers hold: Udemy 41 % [R25-079], Hims & Hers 39 % [R25-077], Beachbody 37.2 % [R25-084], Coursera 33.8 % [R25-081], Etsy 31.7 % of a fee-based revenue [R25-088], Teladoc 25.8 % [D108], Oura 22.3 % [D107] and Hershey advertising 5.23 % [D109]; Gaia's selling and operating expenses are 82.7 % of revenue [D110]. Dollar customer-acquisition cost is not disclosed by the consumer-subscription comparables [R25-G02].

**Operating comparables (not valuation comparables).** The company-accounts register shows listed companies in the page's fields with operating profit in 2025 or their latest fiscal year: education — Duolingo, operating income 135.57 USD million on revenue of 1037.589 USD million [R20-584] [R20-569]; journal — Wiley, operating income 276.859 USD million on revenue of 1676.528 USD million in the fiscal year to April 2026 [R20-649] [R20-640]; media — Pinterest, operating income 319.883 USD million on revenue of 4221.767 USD million [R20-716] [R20-704]; shop — Etsy, operating income 266.21 USD million [R20-898], and Shopify, 1468 USD million [R20-876]; tokens — Coinbase, operating income 1435.441 USD million on revenue of 7181.325 USD million [R20-840] [R20-831]; research licensing — ADMA Biologics, operating income 191.443 USD million on revenue of 510.173 USD million [R20-442] [R20-427]. They are large listed companies, and the same register records 2025 operating losses at Gaia, Coursera and Chegg [R20-618] [R20-563] [R20-601]; they show that these fields can carry operating profit, not that the page's lines are reachable.

[↑ Back to top](#)

## 5. Scenario design: inputs a bottom-up revenue scenario would need

**This section is scenario design only. It lists inputs and where they could come from; it builds no result and states no expected revenue.** "Have" means a register row exists that could serve as the input or as a bound on it, with its caveat; "Missing" means no row exists and the input would be an owner assumption or would need new research.

<details><summary><b>Inputs by product line — 10 lines</b></summary>

**DAAT Crystal / Inspira-X**
- Unit price — have: the owner-stated price [C09], with positioning [D28] [D66] [D67].
- Units per year by channel — missing (no demand row [R12-G08]).
- Share of units sold at a discount or on prepayment — missing (the owner states 3 of 10 at [`VAL:44`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L44)).
- Unit cost, shipping, returns — missing.
- Customer-acquisition cost or marketing share — have as bounds: Oura 22.3 % [D107], Hims & Hers 39 % [R25-077].
- Crowdfunding raise, fees, delivery risk — have: [R9-055] [R12-039] [R21-023] [R21-024] [R9-056] [R12-041]; the distribution is missing [R9-G02].
- Regulatory route (wellness or device) — have: [R21-V01] [R21-V02] [R12-V01] [R26-V06]; the Kazakhstan device route is missing [R21-G07] [R31-G04].

**Nineteen-channel chocolate**
- Price per bar — have: [C08]; positioning [S09] [R17-114] [R17-115].
- Bars per year and repeat rate — missing [R12-G17].
- Cocoa input cost — have: the World Bank series [D21] [D22] [D24] [D25], from [R4-058] onward.
- Marketing share — have as a bound: Hershey 5.23 % [D109]; Vital Farms marketing $41,330 thousand [R25-085].
- FX — missing (no row for `USD/EUR 1.08`).

**Arcanum12th education**
- Paying members — assumption [A02] (500 / 2,000 / 10,000 members); the actual count is missing.
- Revenue per member — have: Gaia $110 [D37]; price points Mindvalley $299 [R19-007], Headspace $69.99 [R19-006], Russian courses [R28-033] [R28-034] [R28-035].
- Churn and replacement — have qualitatively [R14-V05] [R25-V01]; numeric churn is missing.
- Platform take rate — have: Thinkific 15.9 % [D38], Teachable Starter plan $39 a month [R7-072].
- Marketing share — have: Udemy 41 % [R25-079], Coursera 33.8 % [R25-081], Gaia 82.7 % [D110].
- Distribution of creator outcomes — have: Kajabi median $3,653 lifetime [R18-058].

**ASRP.science journal**
- Paid articles per year — assumption [A01] (10 / 50 / 200 articles); none evidenced.
- Article-fee level for a non-indexed journal — missing; indexed upper bounds are held: [D40] [R18-062] [R7-058].
- Share of journals charging no fee — have: 62.4 % [D39].
- Subscription price and count — missing.
- Indexing timeline — have the criteria: [R7-063] [R14-V07] [R14-V09]; time to acceptance is missing.
- Infrastructure cost — have: Crossref [R14-031] [R14-032].

**ASRP.media / YouTube / affiliate**
- Monthly views and monetisable share — missing.
- Revenue per thousand views — missing (Meta and Google print only price changes: 9 % [R25-130], 7 % [R25-136]).
- Platform revenue share and threshold — have: [R7-017] [R7-018] [R7-019].
- Demonetisation and ad-policy exposure — have: [R31-105] [R25-124] [R31-124].
- Affiliate commission rate — have: Amazon [R7-006]; ASRP's actual terms are missing.
- Driven partner sales — assumption [A03].

**ASRPshop + crowdfunding**
- Store traffic and conversion — missing.
- Average order value — derivable from product prices; the basket mix is missing.
- Marketplace and processor fees — have: Kickstarter [R21-023] [R21-024]; Amazon referral fees [R21-008] [R21-010] [R21-011]; the Etsy fees page was not read [R9-G06].
- Benchmark sales per seller — have: [D58] (a weak benchmark).
- Payment-processor acceptance for wellness and crypto goods — have: [R28-V01]; the Stripe and Shopify lists are missing [R29-G03].

**GFS forecasting**
- Buyers and price per forecast or subscription — missing [R18-G01] [R14-G14].
- Evidence that dream or biosensor inputs add forecasting value — missing [R6-G14].
- Grant route — have: Metaculus grants [R18-030] [R18-031] [R18-032]; the funder's fund is inactive [R18-033].
- Regulatory constraints if sold as event contracts — have: [R6-033] [R14-V14] [R25-014].

**Kapusta.money / ASRP.exchange**
- Traded volume and fee rate — fee rates are held: [R9-013] [R15-005]; ASRP's volume is missing.
- Licence need and cost — costs are held: [R21-028] [R21-029] [R21-030]; whether a licence is needed is missing [R29-G01].
- Token-sale legality per jurisdiction — partly held: [R15-009] [R29-V06] [R21-V03] [R26-030]; the AIFC issuance rule is missing [R15-G07].
- Wash-trading adjustment to market volume — missing [R15-G02].

**Research licensing and sponsored research**
- Counterparty, deal type (licence, option, sponsored research), upfront and royalty terms — missing.
- Replication probability — missing (an owner assumption).
- Regulatory route and cost to market — have: [R2-057] [R13-019] [R13-021]; FDA 510(k) and De Novo fees [R21-001] [R21-002].

**Grants, foundations and defence**
- Per-programme eligibility of the applying entity — have the rules: [R11-003] [R29-011] [R29-012] [R29-015] [R11-012] [R30-106] [R30-117] [R22-113]; the entity's own ownership facts are owner data.
- Award ceilings — have: [R11-001] [R11-002] [D74] [R30-107] [R22-127] [R29-030] [R29-037] [R22-109].
- Success rates — have for NIH [R22-135] to [R22-151], EIC [R22-078] [R22-081] and Kazakhstan [R22-119] [R29-026] to [R29-029]; missing for DARPA [R6-G05], NSF, FQxI and Templeton.
- Cycle timing — have: Templeton [R30-116]; DARPA DSO rolling to 2027-08-27 [R29-046]; Innovate UK competitions [R30-100] [R30-105].

</details>

[↑ Back to top](#)

## 6. Detail by assumption

This section records, for each market-facing assumption, what the registers hold, with the check result of [`MARKET_REPO_CLAIMS.csv`](data/MARKET_REPO_CLAIMS.csv) where there is one. Gaps are shown as a number only when both sides are numbers of the same kind. Assumptions with no row bearing on them are grouped at the end.

<picture><source media="(max-width: 600px)" srcset="../assets/market/market-valuation-assumptions-mobile.en.svg"><img src="../assets/market/market-valuation-assumptions.en.svg" width="100%" alt="Assumption paragraphs of section 6 by group, by check result of the claim rows they cite and by opening verdict word"></picture>

<details><summary>Figure description</summary>

Assumption paragraphs by group and by the least supportive check result of the claim rows they cite; then by the verdict word they open with. Market sizes and growth rates: 10 (consistent with a source 1, contradicted by a source 1, not confirmed 2, not yet checked 3, cites no claim row 3); Prices and stated sales: 2 (not confirmed 2); Volumes, conversion and revenue lines: 14 (not confirmed 3, not yet checked 4, cites no claim row 7); Funding: probabilities and envelopes: 8 (not confirmed 1, cites no claim row 7); Methods, multiples and conditional envelopes: 2 (cites no claim row 2). Verdict words: Supported 0, Partly supported 2, Contradicted 1, No evidence 19, Owner assumption 3, Opens otherwise 11. 19 of 36 assumption paragraphs cite no checked repository claim. Of the 17 that do: 1 consistent with a source, 1 contradicted by a source, 8 not confirmed, 7 not yet checked. Source: assumption paragraphs of section 6 of VALUATION\_RECONCILIATION.md (paragraphs that name a VAL line), classed by the check result of the repository-claim rows they cite and by the verdict word they open with; registers MARKET\_REPO\_CLAIMS.csv (claim rows C02…C12, C14…C19); retrieved 2026-12-07 and 2026-12-08. Status - check results are the register's own (consistent; contradicted; unconfirmed and not comparable = not confirmed; not checked), the verdict words are the page's own; neither is a valuation.

</details>

*Two readings of each assumption paragraph; neither rates the valuation as a whole.*

### 6.1 Market sizes and growth rates

**Sleep economy ([`VAL:327`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L327)).** The check result is `unconfirmed` [C02] [R8-G01]. The only figure with a published method is the Global Wellness Institute's "senses, spaces, and sleep" segment, $120.3 billion in 2025 [R8-034]; the lower end of the page's range is 3.33 x that figure [D50]. The definitions differ (the segment covers aromatherapy, sound, lighting, weighted blankets and related consumer spending; the page's range lists pillows, bedding, devices, pharma, food and services), so the gap is not a clean contradiction. A later gap records that the Statista page behind the one in-range figure, carried second-hand, does not show it [R19-G02]. The bull view [R19-V05] states that the sleep economy is "booming", not a size. This analysis agrees with `unconfirmed`, and notes that the later gap removes the only in-range number that existed.

**NFT market ([`VAL:328`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L328)).** The check results are `consistent` for the peak [C03] and `contradicted` for "now" [C04]. The $25B peak matches only DappRadar's organic trading volume, $25.1 billion in 2021 [R9-006]; CryptoSlam sales volume shows $15.7 billion in 2021 [R9-001] and a peak of $23.7 billion in 2022 [R9-002]. The "now ~$10B" is 1.78 x the 2025 CryptoSlam figure of about $5.63 billion [R9-005] [D54], and is close to 2024 values: $8.83 billion [R9-004] and $13.7 billion [R9-010]. This analysis agrees with both checks. All underlying rows are SECONDARY, and all are traded volume, not marketplace revenue [S07].

**Lucid-dreaming research growth ([`VAL:326`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L326)).** The check result is `consistent` [C05]. Pepe (2020) prints an annual growth rate of 5.60 % for lucid-dreaming documents in Scopus, 1966–2019 [R8-049] (SECONDARY). It measures publication output averaged over the whole period, not "interest" today and not consumer demand. A second series, PubMed records matching "lucid dream*", grew 10.7 % a year from 2010 to 2025 [D51], but the yearly counts are small, so the rate is unstable.

**Cocoa ([`VAL:330`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L330)).** The check result is `unconfirmed` [C06] [R4-G01]; "cocoa stock" is undefined. The World Bank monthly cocoa price series gives +21.7 % from Aug 2023 to Dec 2023 [D21], +182 % to Apr 2024 [D22], +211 % to the Jan 2025 peak [D23] and +54.3 % to Nov 2026 [D24], all from VERIFIED rows. No register row links any of these moves to the Banchenko-Market article; the gap record says the primary sources read attribute the 2023–24 rise to production shortfalls and demand [R4-G01]. The article's month of publication is not in the registers, so the "after" window cannot be fixed. This analysis agrees with `unconfirmed`; the causal clause has no support in the registers.

**Sleep comfort retail TAM ([`VAL:336`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L336)).** The TAM is partly supported on scale; the share is an owner assumption. The check results are `not_checked` [C10] [C11]. This analysis proposes a change for [C10]: the registers hold two agency sizes of a similarly named market that fall inside it — Grand View "sleep aids" $49.1 billion (2025) [R8-037] and Mordor "sleeping aids" $91.76 billion (2025) [R8-040], both THIRD-PARTY ESTIMATE. The two agencies differ by 1.87 x [D49] and neither publishes its method, so the supportable result is "consistent on scale only, definitions differ". On the share, the page's own inputs give $3,000,000 … $100,000,000 a year [S04], and the same percentages on the sourced range give $4,910,000 … $120,300,000 a year [S05]. Against the page's base media + affiliate line of $10,000 … $50,000 [C14], the gap is two to three orders of magnitude [S04].

**Lucid-dreaming education TAM ([`VAL:337`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L337)).** No evidence for the TAM [C18]; the reachable share implies revenue on the repository's own inputs of $1,000,000 … $25,000,000 a year [D95], against a base education line of $20,000 … $100,000 [C15]. The registers do hold price points: Russian lucid-dreaming courses at 11,800 RUB [R28-033] and 19,800 RUB [R28-034], and 9,999 RUB one-off [R28-035]; and a mixed view that one long-running Russian school sells no knowledge and charges only for guided learning [R28-V07]. Prevalence data exist, 55 % lifetime and 23 % monthly [R8-046] [R8-047], but say nothing about paying demand.

**NFT author-token TAM ([`VAL:338`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L338)).** The TAM is consistent as traded volume only; as revenue it is overstated about a hundredfold. This analysis proposes a change for [C12]: 2025 sales volume of about $5.63 billion [R9-005] sits inside the range, and the upper end equals the 2021 DappRadar peak [R9-006]. These are traded values. At OpenSea's fee [R9-013] the 2025 fee pool is $56,300,000 [S07], which is 0.11 x the page's lower TAM bound [D75]. Applying the page's percentages to 2025 volume gives $563,000 … $28,150,000 [S06]; on the page's own inputs they give $50,000 … $125,000,000 [D96]. The page's NFT base revenue line is $5,000 … $20,000 in year 1 [C19].

**Consciousness-state tokens TAM ([`VAL:339`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L339)).** No evidence. The page places the market "on QRL"; the whole QRL chain had a market capitalisation of $121,656,003 on 2026-12-08 [R9-024] (VERIFIED), so the page's lower bound is 8.22 x the entire chain's market value [D76]. A stock of value against an annual market: an order-of-scale signal, not a contradiction. Regulatory rows bear on feasibility: under AIFC rules an authorised firm may not carry on an activity related to a utility token or NFT [R15-009] [R15-V04]; whether a non-authorised AIFC entity may issue one is unanswered [R15-G07] [R29-G01]. On the page's own inputs the slice implies $1,000,000 … $200,000,000 a year [D97].

**GFS forecast sales TAM ([`VAL:340`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L340)).** No evidence. No row sizes a market for selling forecasts. The nearest rows measure other things: Kalshi's 2025 fee revenue of $263.5 million [R6-028] (SECONDARY), an exchange's trading fees and not forecast sales; Gartner's total revenue of $6.5 billion [R6-032], a whole research and advisory company. Good Judgment does not publish prices or revenue [R18-G01], and a market-size row from an official source is missing [R18-G03]. The page's lower bound is 19.0 x Kalshi's 2025 fee revenue [D77], across different definitions. On the page's own inputs the slice implies $500,000 … $250,000,000 a year [D98].

**Stress correction TAM ([`VAL:341`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L341)).** No evidence. No row sizes this slice; the Global Wellness Institute's mental wellness sector, $300.7 billion in 2025 [R8-015], is a far wider category and cannot be cut down to "stress correction" without an assumption. On the page's own inputs the slice implies $1,000,000 … $50,000,000 a year [D99].


### 6.2 Prices and stated sales

**DAAT Crystal price ([`VAL:371`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L371)).** Partly supported, as price positioning only. The check result is `unconfirmed` [C09] [R12-G08]. The price sits at 8.77 x an Oura Ring 5 [D28], 2.33 x a Sens.ai headset [D66] and 0.86 x a Healy Pro [D67] with its "from" price of $4,049 [R12-007]. A frequency "energy" device at a similar price exists; no like-for-like product was found. Bear views on the product class: FTC action against unproven cognitive claims [R12-V04]; a suggestion explanation for crystal sensations [R12-V05] (SECONDARY). Bull view: FDA's general-wellness policy lists relaxation and stress claims as low-risk [R21-V01], limited to genuinely low-risk products [R21-V02].

**Chocolate price ([`VAL:371`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L371)).** Partly supported as price positioning; the FX rate is an owner assumption. The check result is `unconfirmed` [C08] [S09] [R12-G17]. The bar is 0.61 x To'ak's Signature bar per 100 g [S09]; To'ak's aged reserve bar sells at $240 per 50 g [R17-114], so ASRP's price per 100 g is 0.14 x that top edition [D78]. No product with the same claim was found [R12-G17]. The `1.08` USD/EUR rate has no register row.


### 6.3 Volumes, conversion and revenue lines

**Store volumes ([`VAL:373-375`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L373-L375)).** No evidence for the volumes; the existing benchmark cuts both ways. The check result is `not_checked` [C16], with the base scenario at 89.7 x average Etsy gross merchandise sales per active seller [D59] of $2,128 [D58]. This analysis reads [D59] as not simply "too high": ASRP's owner-stated sales of $38,240, not verified, would be 18.0 x the same Etsy average if confirmed [D79], so an average Etsy seller may be a weak benchmark for ASRP in either direction. [D59] divides group sales including Depop and Reverb [R9-043] by Etsy-marketplace sellers [R9-047], so a marketplace-only multiple would be higher. The base scenario multiplies stated crystal units by 3.60 and stated bars by 20.0 [D80]. No register row speaks to demand for either product [R12-G08] [R12-G17]. The bear view on premium chocolate volumes, that Lindt's price rises cut volumes across the industry [R12-V21] (SECONDARY), with Lindt volume/mix −6.6 % inside 12.4 % organic growth [R12-P22], leans against fast bar growth at a premium price.

**Audience, conversion and store build ([`VAL:377-379`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L377-L379)).** Owner assumptions; no evidence. No row holds ASRP's audience, a conversion benchmark or a storefront build cost. The "≈6%" is the ratio of base year-1 units to the assumed audience, 6.18 % [D81], which counts each chocolate bar as a separate order.

**Media ads and affiliate ([`VAL:275`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L275)).** No evidence for the level; the registers show what it would take. The check result is `not_checked` [C14]: an ASRP line cannot be checked as a fact, but its inputs can be. Amazon's books commission of 4.50 % [R7-006] applied to assumed driven sales [A03] gives $450 … $4,500 … $22,500 a year [S03]. Reaching the base line from affiliate commission alone at that rate would need partner sales of $222,222 … $1,111,111 a year [D82] driven by ASRP links. For YouTube, partners receive 55 % of net long-form ad revenue [R7-017] after a threshold of 1,000 subscribers [R7-019], and videos promoting scientifically unproven remedies earn no ad revenue [R31-105]. Several ad platforms restrict dream-interpretation, esoteric or prediction content: LinkedIn [R25-124] and VK [R31-124]. Bull signals: ad prices rose in 2025 (Meta +9 % per ad [R25-130]; Google cost-per-click +7 % [R25-136]).

**Banner affiliate loop "running today" ([`VAL:343-348`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L343-L348)).** No evidence. No register row records any ASRP affiliate or banner revenue. The repository's own files mark the commission rate UNKNOWN and the affiliate terms "not located", which sits uneasily with "running today" as a revenue statement.

**Education line ([`VAL:276`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L276)).** No evidence for the level; at a comparable's revenue per member it would take a few hundred paying members [D83], which no row shows the school has, while the typical course seller earns far less. The check result is `not_checked` [C15]. At Gaia's revenue per member, $110 a year [D37], the base line needs 182 … 912 paying members [D83]. The assumed member counts [A02] give $54,817 … $219,269 … $1,096,346 a year [S02]. Against that, Kajabi reports a *lifetime* median of $3,653 for experts with at least one sale [R18-058] [R18-V04], so the base line's lower end is 5.47 x a typical seller's lifetime earnings [D84]. Gaia itself lost $4.5 million in FY2025 [R18-084] with selling and operating expenses at 82.7 % of revenue [D110]. Bear views: generative AI as a demand risk for online learning [R14-V03]; members must be continually replaced [R14-V05] [R25-V01].

**Patrons ([`VAL:277`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L277)).** Owner assumption. No row; the patron history is a repository statement, not a register row. Patreon's cumulative creator payouts [R7-046] are a platform total and do not bear on ASRP.

**Licensing and sponsored research ([`VAL:278`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L278)).** No evidence. The registers hold no licensing deal, royalty rate or sponsored-research contract. The deal rows that exist (Kerecis, Stoller) are acquisitions of companies with hundreds of millions in sales. Regulatory cost context: fractionated plasma products need a Biologics License Application in the US [R2-057], and a new drug's capitalised cost including failures averages $879.3 million in 2018 dollars [R13-021].

**GFS forecast sales line ([`VAL:279`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L279)).** No evidence. Forecasting organisations in the registers are funded by grants (Metaculus $3.0 million, $2.75 million and $3.296 million [R18-032] [R18-031] [R18-030]; the funder's fund is no longer active [R18-033]) or by exchange fees [R6-028]. Good Judgment's prices are not disclosed [R18-G01]. Evidence on forecasts sourced from dream or biosensor data was not sought [R6-G14]. Regulatory: Google requires prediction-market advertisers to be licensed [R25-014]; the CFTC proposed factors under which event contracts could be barred [R14-V14].

**DAAT + Inspira-X line ([`VAL:280`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L280)).** No evidence for demand. At the stated price the base line equals 14.3 … 71.4 crystals a year [D85] at $3,500 [C09].

**Chocolate line ([`VAL:281`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L281)).** No evidence for demand. At the stated price the base line equals 278 … 1,667 bars a year [D86] at $54 [C08]. Cocoa input cost has fallen 69.9 % from its Jan 2025 peak to Mar 2026 [D25] but is still 54.3 % above Aug 2023 [D24]: a margin context, not demand evidence.

**DAAT demand at validated efficacy ([`VAL:441`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L441)).** No evidence. The envelope equals 143 … 1,429 crystals a year at the stated price [D87]. For scale only: Oura's FY2025 hardware revenue was $749.4 million [R12-017], a different product, price and stage.

**Token layer revenue ([`VAL:357-359`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L357-L359)).** No evidence for revenue; the registers show costs and gates. The NFT base line [C19] is an ASRP line. Fee levels exist: OpenSea 1.0 % on sales [R9-013] and 10 % on primary mints [R15-005]. If ASRP.exchange had to operate as a licensed AIFC Digital Asset Trading Facility, the application fee is $98,000 [R21-028] and the fixed annual supervision fee $30,000 [R21-030], together above the page's base-year fee revenue. Whether ASRP would need that licence is not established [R29-G01]. Payment and crowdfunding gates: PayPal requires pre-approval for crypto including NFTs [R28-V01]; Indiegogo prohibits token campaigns that may be securities [R28-V04]. Bull view: NFTs and utility tokens for existing services sit outside the MiCA white-paper regime [R29-V06].

**Journal ([`VAL:424-428`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L424-L428)).** The article-fee level has an upper-bound comparable; the subscription price and the re-rating have no evidence. The implied price per subscription is $600 … $1,200 [D94]; no register row holds a journal subscription price. For article fees: the OpenAPC average actually paid is 2,108 EUR [D40]; PLOS ONE charges $2,477 [R18-062]; Frontiers reports a $2,511 average [R7-058] (self-reported); all for indexed journals. Applying the OpenAPC average to the assumed article counts [A01] gives 21,080 … 105,398 … 421,592 EUR a year [S01], flagged as an upper bound. 62.4 % of DOAJ journals charge no fee [D39]. Supporting rows for the infrastructure claims: Crossref membership is $275 a year and $1.00 per current article [R14-031] [R14-032]; Scopus requires an ISSN and a publication record [R7-063]; new journals can enter Web of Science's ESCI on quality alone [R14-V07]. Bear views: paper mills undermine trust in journals [R14-V06]; PLOS commits to move away from article-centred incentives [R18-V07].

**Crowdfunding ([`VAL:37`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L37), [`VAL:401-408`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L401-L408)).** No evidence for the median; partial support that raises of this size happen. The check result is `unconfirmed` [C07] [D60] [D68] [R9-G02] [R12-G04]. The distribution of raises by category could not be read [R9-G02] [R12-G01]. The two health / sleep-wearable campaigns that could be read raised $650,000 (Oura 2015 [R9-055], company page) and $438,574 (Neuroon [R12-039], maker release), 2.60 x and 1.75 x the top of the base goal [D60] [D68], but they were readable because they succeeded [R12-G04]. One correction to the net-proceeds scenario [S08]: it deducts only Kickstarter's 5 % platform fee [R9-052]; payment processing of 3 % + $0.30 per pledge [R21-024] also applies, so net proceeds are at most 92.0 % of the raise before the fixed per-pledge charge [D88]. Delivery risk: over 75 % of funded projects delivered late in a dataset that is now old [R9-056] (PUBLIC BUT OLD); 37 % went over budget [R12-041] (PUBLIC BUT OLD); Neuroon shipped about two years after its campaign [R12-040]. Bull views: Kickstarter's Design & Technology category had its best year in 2025 [R12-V11]; lucid-dream wearables raised money easily on Kickstarter [R12-V14] (SECONDARY).


### 6.4 Funding: probabilities and envelopes

In the terms of an investment analyst, every line in [`VAL:295-307`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L295-L307) is a non-dilutive grant or contract (no equity), except UFOD / Tuttle, which is an investor introduction that would lead to an equity discussion the page excludes.

**Judgement probabilities on a 0/12 record ([`VAL:289-293`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L289-L293)).** The lower part of the probability range sits within public reference rates and its 40 % top is above all of them; ASRP's own record is an owner fact. Reference rates in the registers: NIH competing research project grants 19.1 % [R22-135], 20.7 % [R22-139], 21.3 % [R22-143], 18.5 % [R22-147] and 13 % [R22-151]; EIC Accelerator, 923 full applications at the 1 October 2025 cut-off [R22-078] and 61 selected in an evaluation round announced on 17 February 2026 whose cut-off the page does not print [R22-081], 6.61 % [D89] only if both refer to the same cut-off, with 60 positively assessed applicants unfunded for lack of budget [R22-V05]; Kazakhstan science grants 27.7 % success, 2022–2025 [R22-119]; QazInnovations 2 % to 21.2 % by stage and year [R29-026] [R29-027] [R29-028] [R29-029]. None of these is the programme in the table, and none adjusts for an applicant with a 0/12 history (a repository figure, not a register row).

**Templeton ([`VAL:297`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L297)).** Contradicted, on eligibility. The John Templeton Foundation "generally does not provide grants to individuals or for-profit entities" [R30-117]. It does fund non-US organisations, for up to three and never more than five years [R30-118]; the full-proposal deadline for 2026 was 4 December 2026 [R30-116]. No register row holds a Templeton grant amount; the `$0.5–5M documented` and the WOST / Foundational Answers / Emergence of Time precedents in `FP:89-98` are not in the registers. This line is 25.9 % of the portfolio EV [D90]; without it the EV is $275,574 [D91]. This line is not among the repository claims; it is new.

**DARPA resubmission ([`VAL:298`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L298)).** Eligibility supported; probability and size no evidence. DARPA's Defense Sciences Office BAA HR001126S0015 accepts proposals from non-US sources on a rolling basis to 27 Aug 2027 [R29-046] [R29-V01]. No DARPA success rate was found [R6-G05]. DARPA's FY2026 enacted budget is $4,321,507 thousand [R17-013]; one biomedical programme, BEST, carries $16.725 million in its current year [R17-022], a programme total and not a per-performer award. Model-file note: `FP:19` prints `"ev": 112500` while `FP:21` prints `"ev_usd": 93750`; with p 0.075 and the envelope midpoint the formula gives $93,750 [D92], so the `ev` field is stale.

**Agri grants UA / MD ([`VAL:299`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L299)).** No evidence. No register row covers Ukrainian or Moldovan grant programmes. The Kazakhstan rate of 27.7 % [R22-119] is a different country and requires a Kazakhstan-resident project lead working in Kazakhstan [R22-113] [R22-115].

**NCI SBIR ([`VAL:300`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L300)).** The amount is consistent with the ceiling; eligibility is not evidenced; the page contradicts itself. The `$300,500` ask sits below the SBIR/STTR Phase I limit of $335,937 without waiver [R11-001]. An SBIR awardee must be more than 50 % directly owned and controlled by US citizens or permanent residents [R11-003] [R11-V02], and work must be performed in the US [R29-012]; whether the applicant entity meets this is not in the registers. SBIR/STTR was reauthorised through 2031-09-30, signed 2026-04-13 [R26-019]. NIH's overall research-project success rate was 13 % in FY2025 [R22-151], a different mechanism, given for scale. Independently of the registers, [`VAL:300`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L300) ("pending, 10–20%") and [`VAL:394`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L394) ("systemically cancelled Oct 2025 (documented loss)") describe the same application in opposite terms; one of them must change.

**NSF temporal track ([`VAL:302`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L302)).** No evidence for the probability; the NSF small-business route has evidence but carries US eligibility. NSF's Seed Fund offers up to $2 million non-dilutive to about 400 companies a year [R22-127] [R22-128]; it is the SBIR/STTR route, so [R11-003] applies. Single NSF awards in the registers range from $1,231,501 [R22-049] to $7,394,696 [R22-038], examples and not a distribution. No NSF success-rate row exists.

**IONS referral ([`VAL:305`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L305)).** No evidence on the referral. The registers hold IONS's own Form 990 figures (SECONDARY): total revenue $4,320,931 in tax year 2024, of which programme service revenue $164,965 [R29-071] [R29-073]. They describe the organisation's size, not the referral.

**UAP / defence programme ([`VAL:36`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L36), [`VAL:145-146`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L145-L146)).** The order of magnitude is partly supported by one programme; the AAWSAP detail is contradicted; there is no evidence of a route for ASRP. AARO states that AAWSAP received $22 million in two appropriations, FY2008 and FY2010 [R17-023], and that the programme ended in 2012 [R17-024]; the amounts are $10 million [R6-005] and $12 million [R6-006] (SECONDARY) [D29]. "~$10M/2yr" matches only the FY2008 appropriation; the documented total is 2.20 x that [D93]. The one documented programme does sit inside the `$5–25M` envelope, which is the best support the envelope has. Against it: AARO reported finding no evidence that hidden UAP reverse-engineering programmes exist [R11-014] [R11-V01] (SECONDARY), and found no confirmation that any UAP sighting was extraterrestrial [R17-V01]; the repository's own claim of `~$40M/year per technology line` is unconfirmed [C17] [D30]. Routes and their limits: SBIR/STTR Phase I + II together are capped at $2.58 million without waiver [D74] and require US majority ownership [R11-003]; the European Defence Fund pays no entity from a non-associated third country [R11-012] and its start-up sub-calls cap at €60,000 per company [R22-109]; DARPA DSO is open to non-US sources [R29-046].

**No evidence either way** (no register row bears on them): FQxI ([`VAL:301`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L301)); the Tesla Business Program, Time Travel / Temporal Sciences Foundations and UFOD / Tuttle ([`VAL:303`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L303), [`VAL:304`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L304), [`VAL:306`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L306)); the Temporal Engineering Initiative budget ([`VAL:309`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L309)).


### 6.5 Methods, multiples and conditional envelopes

**Pre-seed comparables ([`VAL:122`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L122)).** No evidence in these registers. The registers hold no pre-seed or seed valuation of any company. The valuation rows that exist are late-stage rounds of companies with hundreds of millions in revenue or billions in valuation (Kalshi, Oura, WHOOP, Neuralink, Anthropic; section 4) and macro venture flows: US venture deal value $339.4 billion in 2025 [R26-059] and global venture funding $425 billion [R31-045], both THIRD-PARTY ESTIMATE. The AION model's comparables live in a sibling repository and were not checked here.

**Scorecard, VC method, traction, IP, audience, validation envelopes, discount rates, FX ([`VAL:122-127`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L122-L127), [`VAL:142-144`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L142-L144), [`VAL:436-445`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L436-L445), [`VAL:472-474`](https://github.com/AdvancedScientificResearchProjects/ASRP_Ecosystem_Marketing/blob/284ece38dccbe66ae58b2f65ec7cbcb69ecc51a4/docs/VALUATION.md#L472-L474)).** Owner assumptions; no register row bears on the scorecard weights, the exit multiple, the traction multiplier, the IP value, the audience value, the validation envelopes, the replication probability or the discount rate. The deal rows in section 4 (Kerecis, Stoller) value commercial companies with revenue, not unreplicated protocols.


<!-- nav-footer:start -->

---

**Related:** [Market analysis hub](../MARKET_ANALYSIS.md) · [Folder map](README.md) · [Sixteen findings](FINDINGS.md) · [Beyond market size](BEYOND_MARKET_SIZE.md) · [Methodology](MARKET_METHODOLOGY.md) · [Direction debates](DIRECTION_DEBATES.md) · [Product segments](PRODUCT_SEGMENTS.md) · [Valuation reconciliation](VALUATION_RECONCILIATION.md) · [Data registers](data/README.md)

[↑ Back to top](#)

**Last updated:** 2026-12-30 · [EN](VALUATION_RECONCILIATION.md) · [RU](VALUATION_RECONCILIATION.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- nav-footer:end -->
