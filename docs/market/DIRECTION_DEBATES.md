**English | [Русский](DIRECTION_DEBATES.ru.md)** <!-- nav:start -->

[ASRP ecosystem](../../README.md) → [For partners and patrons](../sections/PARTNERS_AND_PATRONS.md) → [Market analysis hub](../MARKET_ANALYSIS.md) → **Direction debates**

<div align="center">

# ASRP Ecosystem — Market Analysis: Direction Debates

</div>

<picture><source media="(max-width: 600px)" srcset="../assets/sections/header-market-direction-debates-mobile.en.svg"><img src="../assets/sections/header-market-direction-debates.en.svg" width="100%" alt="Sixteen squares represent areas of the ecosystem. ASRP considers the case for and against pursuing each one over the next two years."></picture>

*Sixteen squares represent areas of the ecosystem. ASRP considers the case for and against pursuing each one over the next two years.*

This page sets the strongest arguments for and against each ecosystem direction side by side, each tied to register ids. It is for readers who want to see both sides before deciding what to pursue.

**On this page**

- [How the debates are built](#how-the-debates-are-built)
- [1. Online education](#1-online-education)
- [2. Scholarly publishing](#2-scholarly-publishing)
- [3. Digital media and advertising](#3-digital-media-and-advertising)
- [4. Forecasting and prediction markets](#4-forecasting-and-prediction-markets)
- [5. Blood plasma products and haemostasis](#5-blood-plasma-products-and-haemostasis)
- [6. Yeast and industrial fermentation](#6-yeast-and-industrial-fermentation)
- [7. Aquaculture and caviar](#7-aquaculture-and-caviar)
- [8. Artificial intelligence](#8-artificial-intelligence)
- [9. Art market](#9-art-market)
- [10. Sleep economy and lucid dreaming](#10-sleep-economy-and-lucid-dreaming)
- [11. Wellness economy, workplace wellness and neurofeedback](#11-wellness-economy-workplace-wellness-and-neurofeedback)
- [12. Wellness wearables and crystals](#12-wellness-wearables-and-crystals)
- [13. NFTs, tokenised assets and token issuance](#13-nfts-tokenised-assets-and-token-issuance)
- [14. Bio-based materials and fashion](#14-bio-based-materials-and-fashion)
- [15. E-commerce and crowdfunding](#15-e-commerce-and-crowdfunding)
- [16. Premium chocolate and cocoa](#16-premium-chocolate-and-cocoa)

<!-- nav:end -->

This page takes the sixteen directions of the ecosystem listed in [Ecosystem directions](ECOSYSTEM_DIRECTIONS.md) one by one. For each direction it sets out the three strongest arguments for pursuing it and the three strongest against, one answer from each side to the other, and then a reading of what holds up on each side, what the evidence cannot decide and which facts would have to be established next. The sides get the same care: both are built only from rows of the registers in [`data/`](data/), cited by id in square brackets, so that the reader can open every row. The page does not test whether the group's products work, and it gives no verdict, score or recommendation to invest; where the rows are silent it says so.

## How the debates are built

For every direction the page asks the same question:

> **Question:** does the evidence collected support pursuing this direction over the next two years through at least one of the group's existing entities?

Each direction has the same parts, in this order:

1. **For** — the three strongest arguments in favour.
2. **Against** — the three strongest arguments against.
3. **Rebuttals** — one answer from each side to the other side's best argument.
4. **Reading** — what holds up on the for side, what holds up on the against side, what the rows cannot decide, and the next steps, each with the gap id where the registers record that something was looked for.

### Evidence rules used

- An argument may rest only on rows of the registers in `docs/market/data/`: the figures register (`MARKET_SOURCE_CACHE.csv`), the players register (`MARKET_PLAYERS.csv`, including its `outcome` column), the opposing-views register (`MARKET_VIEWS.csv`), the script-derived rows (`MARKET_DERIVED.csv`), the gaps register (`MARKET_GAPS.csv`) and the register of checked repository claims (`MARKET_REPO_CLAIMS.csv`). Each row is cited by its id in square brackets.
- Numbers are written as the row prints them, including the row's own units and separators.
- **Status.** A row marked VERIFIED was read in its original source and re-checked by an independent verifier. Any other status is named next to the citation: SECONDARY (read in a copy, a press relay or a search excerpt), THIRD-PARTY ESTIMATE (a figure from a research agency or consultant, relayed by someone else), PUBLIC BUT OLD (a real source, but dated), NOT DISCLOSED (the company does not publish it). A company's figure about itself is labelled as the company's own figure, whatever its status.
- **Derived rows** (ids starting with D) are ratios computed by a script from other rows; **scenario rows** (ids starting with S) multiply a sourced price by an assumed quantity and are arithmetic, not forecasts.
- **Gap rows** (ids with a G) record something that was looked for. "Not found" means it was not found in what was opened, not that it does not exist.
- **The project's claims.** What the group says about its own products and entities comes from `docs/TARGET_MARKETS.md`, `docs/PATHS_TO_MONEY_PRODUCTS.md`, `docs/VALUATION.md` and `docs/LEGAL_ENTITIES.md`. These are cited by file name as the project's claims, with the status those pages give themselves. Where a claim was checked against sources, the check has a register id starting with C.

### The entities

According to `docs/LEGAL_ENTITIES.md` (the project's own account), the group consists of a Florida limited liability company (status STATED: a public registry link is given but was not checked), a Kazakhstan limited liability partnership registered in Baikonur in January 2024 (NOT VERIFIED there) and a United Kingdom entity, dissolved in 2019 (the debates below were written while that page still described it as being reinstated; UK routes would need a new company). The question is answered in the affirmative for a direction if any one of the existing entities could carry it.

### A caution that applies to every debate

The players register records, for each company, whether it is known to be profitable, loss-making, acquired, restructuring, wound down or bankrupt, or whether the outcome is unknown. Outcomes are now recorded for fewer than half of the rows (rows, not companies: several companies occupy more than one row) [D115, D119]; the rest are recorded as unknown. Failures leave court filings, press coverage and going-concern notes, while companies that quietly survive leave little, and companies that publish accounts are easier to classify than those that do not, so the recorded outcomes are not a sample of any market. Each direction says which outcomes are recorded for it, and the reading allows for this.

### Routes shared by several directions

Several debates draw on the same funding and market-entry rules. They are listed once here and referred to below.

<details><summary><b>Routes by jurisdiction — 4 entries</b></summary>

- **United States.** Small-business research grants (the SBIR and STTR programmes) pay up to $335,937 in Phase I [R11-001] and $2,239,578 in Phase II [R11-002], but the company must be owned and controlled by US citizens or permanent residents [R22-125] and the work must be done in the United States [R29-012]. Whether the Florida company meets the ownership test was not established. Two routes do not depend on US ownership: DARPA's Defense Sciences Office accepts proposals from non-US sources [R29-046, R29-V01], and the NIH treats foreign organisations like domestic ones for its general grants [R29-045]. In FY2025, 0.13 of competing NIH research project grant applications were funded [R22-151].
- **United Kingdom.** Innovate UK funding requires a Companies House registration number [R29-017], so it would need a new UK company (the group's UK entity was dissolved in 2019); its usual "Smart" grants are closed to new applications [R29-019]. UK entities can take part in Horizon Europe, the EU research programme [R29-021]. Research and development tax relief is 20% for a trading company [R29-040]. The Seed Enterprise Investment Scheme allows up to £250,000 of investor-relieved equity [R29-016]. The EU's flagship start-up grant, the EIC Accelerator, received 923 full applications at its 1 October 2025 cut-off [R22-078] and, in an evaluation round announced on 17 February 2026 whose cut-off the page does not print, selected 61 companies [R22-081]; the EIC prints no funding rate. A company established in an associated country is eligible on the same terms as one from a Member State [R30-110], and the UK has been associated to Horizon Europe since 1 January 2024 [R29-021]; the EIC page sentence about the UK itself could not be opened [R29-G04].
- **Kazakhstan.** Science Committee grants require a resident project lead and work done in Kazakhstan [R22-113, R22-115]; it selected 27.7% of applications over 2022-2025 [R22-119]. The Science Fund offers up to 250 000 000 tenge per project [R29-030] but requires an accredited scientific applicant [R29-033], a technology readiness level of 6 or higher [R29-035] and co-financing of not less than 45% of grant amount for an existing company [R29-032]; its 2026-2028 window closed on January 10, 2026 [R29-031]. QazInnovations grants for commercialisation run up to 80 million tenge at stage 2 [R29-024]; stage 1 requires a completed incubation or acceleration programme and either completed research results, an experimental prototype or an initial design (MVP), together with a team, small-business status and at least 10% co-financing [R29-024, R29-025]; it signed 20 of 990 stage-1 applications in 2024 [R29-026]. Astana Hub participant status, which brings tax benefits, needs at least 90% of income from priority activities [R29-009] set by an order on information and communication technologies [R29-010].
- **The group's own record** (project's claim, `docs/VALUATION.md`): 12 grant applications submitted, 0 awarded.

</details>

<picture><source media="(max-width: 600px)" srcset="../assets/market/market-direction-balance-mobile.en.svg"><img src="../assets/market/market-direction-balance.en.svg" width="100%" alt="Register rows cited under For and Against for each of the sixteen ecosystem directions, with open items and player rows"></picture>

<details><summary>Figure description</summary>

Per direction, register rows cited under For, under Against and as open items. Online education: 30 / 24 / 4; Scholarly publishing: 22 / 12 / 2; Digital media and advertising: 23 / 13 / 3; Forecasting and prediction markets: 16 / 14 / 5; Blood plasma products and haemostasis: 25 / 13 / 2; Yeast and industrial fermentation: 19 / 7 / 1; Aquaculture and caviar: 11 / 8 / 2; Artificial intelligence: 16 / 9 / 3; Art market: 10 / 11 / 1; Sleep economy and lucid dreaming: 25 / 17 / 3; Wellness economy, workplace wellness and neurofeedback: 29 / 18 / 2; Wellness wearables and crystals: 20 / 16 / 3; NFTs, tokenised assets and token issuance: 28 / 23 / 4; Bio-based materials and fashion: 9 / 9 / 2; E-commerce and crowdfunding: 23 / 16 / 3; Premium chocolate and cocoa: 16 / 10 / 2. 16 directions: 322 register rows cited under For and 220 under Against (per direction, summed). For has more rows in 14 directions, Against in 1, equal in 1. A count of citations is not a measure of the strength of an argument. Source: register ids cited on DIRECTION\_DEBATES.md under For, Against and in the rows-cannot-decide and next-steps lines of Reading, counted once per direction and side; registers MARKET\_SOURCE\_CACHE.csv, MARKET\_DERIVED.csv, MARKET\_REPO\_CLAIMS.csv, MARKET\_VIEWS.csv, MARKET\_GAPS.csv, MARKET\_PLAYERS.csv, MARKET\_COMPANY\_ACCOUNTS.csv (player rows R12-P02, R12-P06, R12-P19, R12-P20, R12-P22, R14-P07, R15-P05…R15-P10, R15-P12, R15-P13, R18-P01, R18-P04, R18-P05, R19-P07, R2-P07…R2-P09, R2-P11, R2-P12, R2-P14, R2-P17, R20-P15, R20-P18, R20-P20, R20-P21, R20-P24, R20-P26, R20-P27, R20-P29, R20-P30, R20-P37, R20-P40, R21-P05, R21-P07, R21-P08, R25-P05, R27-P07, R27-P08, R4-P30, R5-P11, R5-P12, R6-P22, R7-P02, R7-P03, R7-P07, R7-P11…R7-P13, R7-P19…R7-P21, R8-P01…R8-P06, R8-P08, R8-P18, R8-P20, R9-P07…R9-P10, R9-P12…R9-P15); retrieved 2026-12-07 and 2026-12-08. Status - rows read by status: VERIFIED: 410; SECONDARY: 33; THIRD-PARTY ESTIMATE: 18; PUBLIC BUT OLD: 2; UNKNOWN: 4.

</details>

*Distinct register ids cited per direction on this page; a count of citations is not a measure of the strength of an argument. Source: the figure's caption and `figures_manifest.json`.*

[↑ Back to top](#)

---

## 1. Online education

*Project component: Arcanum12th school and its bot. The project states about 10 courses in pilot, with course, subscription and certificate prices given in `docs/PATHS_TO_MONEY_PRODUCTS.md` (status STATED), and a base-year education revenue of $20–100K [C15] (a model line, not checked). Outcomes are recorded for about two fifths of the player rows: Gaia loss-making [R7-P07, R14-P07], Coursera loss-making [R20-P18], Udemy acquired by Coursera [R7-P02], Thinkific restructuring, with a net loss of $3.8 million in Q3 2026 after restructuring costs of $4.7 million [R7-P03, SECONDARY; R18-P05; R32-076] and Duolingo profitable [R20-P20].*

### For

**F1. People pay for self-development and spiritual content at scale, and the closest listed comparable earns real revenue.** Gaia, a listed streaming company for spiritual and "conscious living" video, booked $99.0 million [R7-036] from 903,000 members [R7-037], about 110 USD per member per year [D37]. Mindvalley lists a yearly membership at $299 [R19-007] and an undated page, put at about 2021-2022, carries a company statement of yearly revenue of $150 million [R29-135, SECONDARY; the company's own figure]. The larger course platforms are moving towards profit: Udemy reported net income of 3807 thousand USD in FY2025 [R30-071] after a loss of -85288 thousand in FY2024 [R30-072], and its paid consumer subscribers rose to 343 thousand from 170 thousand [R30-077, R30-078]. In filed accounts, Duolingo's revenue rose from 531.109 to 1037.589 USD million between 2023 and 2025 and its operating result turned from -13.259 to 135.57 USD million [R20-571, R20-569, R20-586, R20-584]; Coursera's consumer segment revenue rose from 416.2 to 502.2 USD million [R30-046, R30-044], though Coursera as a whole made an operating loss of -77.4 USD million in 2025 [R20-563]; and Gaia's revenue rose in each year from 80.423 to 98.954 USD million, with an operating loss of -5.104 USD million in 2025 [R20-611, R20-610, R20-609, R20-618].

**F2. The Russian-language and Kazakhstan markets the school would sell into have measured turnover.** Esoteric and astrology courses on the GetCourse platform turned over 18,3 млрд рублей in 2025 [R18-049, SECONDARY], and 62% of the platform's sales were repeat purchases [R18-051, SECONDARY]. A Kazakhstan study puts the local EdTech and corporate-training market at ≈171 млрд тенге in 2025 [R23-078, SECONDARY], and the 90 largest Kazakhstan online schools took 95,4 млрд тенге in 2024, up 20% [R23-079, SECONDARY]. Across the EU the share of people aged 16-74 doing an online course rose from 8.44 in 2019 to 16.21 in 2025 [R24-027, R24-033].

**F3. The project's own revenue target is small relative to what a modest audience yields, and the entry cost is low.** At Gaia's revenue per member, the scenario's lowest case of 500 paying members gives $54,817 a year [S02], which falls inside the project's base-year range [C15]. Course-hosting tools are cheap: Teachable starts at $39 a month [R7-072]. In Kazakhstan, the Science Fund names "quality education and digital technologies in teaching" among its priority areas [R29-034].

### Against

**A1. The comparables lose money and spend most of their revenue on getting and keeping customers.** Gaia made a net loss of $(4.5) million [R18-084] with selling and operating costs at 82.7% of revenue [R18-083], and its filing warns that it must keep replacing members who cancel [R14-V05] and may need significantly higher marketing spending [R25-V01]. Coursera still lost -51.0 million USD in FY2025 [R30-041]; Udemy spent 41% of revenue on sales and marketing [R25-079]; Chegg's revenue fell from 617574 to 376908 thousand USD in a year [R30-084, R30-083]. No comparable discloses a dollar cost of acquiring a customer [R25-G02].

**A2. The specific market is shrinking and its sellers mostly earn little.** Schools on GetCourse earned 158 млрд рублей in 2025, примерно на 6% меньше than a year earlier [R18-047, R18-048, both SECONDARY], and leads on the platform fell 11% while traffic rose [R18-052, SECONDARY]. The esoteric niche itself fell to 18,3 billion roubles in 2025 [R18-049, SECONDARY]. The founder of the Russian rating agency says the market is effectively falling [R18-V03]; adult courses grew 1.8% in the third quarter of 2026 [R14-012, THIRD-PARTY ESTIMATE]. On Kajabi, a large course platform, the typical seller with at least one sale has earned $3,653 in total [R18-058], and the top 1% collect 44.3% of all earnings [R18-060]. Udemy's own filing warns that generative AI may reduce the need for human learning [R14-V03].

**A3. Distribution and payment channels restrict exactly this content, and no paying member is evidenced.** VK's ad platform bans esotericism [R25-054]; LinkedIn bans dream-interpretation ads [R25-124]; the payment processor Paddle excludes pseudo-science services [R25-147]; a ban on advertising on Telegram and YouTube in Russia is reported [R26-032, SECONDARY]. The US Federal Trade Commission obtained $1.5 million over income claims for a self-publishing course [R26-038]. The scenario in F3 rests wholly on assumed member counts [S02]; the registers hold no paying-member count for the school.

### Rebuttals

**For, answering A1.** The losses are narrowing where the evidence is best: Udemy moved to net income [R30-071] and Coursera's net loss fell from -116.6 in FY2023 to -51.0 in FY2025 [R30-043, R30-041]. Duolingo, a consumer learning subscription, is recorded as profitable [R20-P20]. A school selling to an audience it already has would not face Gaia's need to buy new members at scale; across all schools on GetCourse, 62% of 2025 sales were repeat purchases [R18-051, SECONDARY], though the share for the esoteric niche and for the school's own audience is not in the registers.

**Against, answering F1.** The recorded outcomes are mixed and belong to large companies: Gaia and Coursera are loss-making and Thinkific is restructuring [R7-P07, R20-P18, R7-P03, SECONDARY], Udemy was acquired [R7-P02] after reporting net income of 3807 thousand USD in FY2025 [R30-071], and only Duolingo is recorded as profitable [R20-P20]; the Mindvalley revenue is the company's own undated statement [R29-135, SECONDARY]. The typical seller on a course platform earns $3,653 over its lifetime [R18-058], which is the more relevant base rate for a new school than Gaia's $99.0 million.

### Reading

- **Holds up on the for side:** paid demand for this kind of content exists, from filed accounts [R7-036, R7-037], and the larger platforms are moving towards profit [R30-071, R30-043, R30-041]; Duolingo is recorded as profitable [R20-P20].
- **Holds up on the against side:** the closest comparables are loss-making or thin-margined [R18-084, R30-041]; seller outcomes are highly skewed [R18-058, R18-060]. The decline of the Russian niche also appears, but rests on SECONDARY copies of platform data [R18-048, R18-049].
- **The rows cannot decide:** whether the school can reach even the scenario's lowest member count [S02], because the registers hold no paying-member figure for it; whether the Kazakhstan figures (all SECONDARY) describe a market the school can reach; how much it would cost to acquire a member [R25-G02, NOT DISCLOSED by any comparable].
- **Next steps:** (1) record the school's own paid enrolment and 12-month retention, which the registers lack; (2) find a current size for the Russian esoteric and self-development course segment from a primary source [R14-G02]; (3) find a primary benchmark for course completion and conversion [R7-G08].


[↑ Back to top](#)

---

## 2. Scholarly publishing

*Project component: the ASRP.science journal. The project values it on a cost basis and models revenue per year, and <!-- claim:s-mkt-journal-3-articles -->states it holds a Crossref DOI prefix and has 3 published articles<!-- /claim:s-mkt-journal-3-articles --> (`docs/VALUATION.md`, model figures, not checked). Outcomes are recorded for four of the seventeen player rows, covering three incumbents, all profitable: Springer Nature, RELX / Elsevier and Wiley [R7-P11, R7-P12, R7-P13, R20-P21].*

### For

**F1. The market is large, growing and supports a fee-funded non-profit model.** The global scholarly research market is $27.2B USD [R18-068] and grew 3% in 2025 [R18-069, R18-V08], with journals at $10.3bn [R18-071]. The incumbents are profitable: RELX's science segment runs at a 38.1% adjusted operating margin [R7-049, R7-P12], and Springer Nature is a profitable listed publisher [R7-P11]. Wiley's operating income rose from 52.261 to 276.859 USD million between its fiscal years to April 2024 and April 2026, on revenue of 1676.528 USD million in the latest year, and it is recorded as profitable [R20-651, R20-649, R20-640, R7-P13, R20-P21]. A non-profit open-access publisher, PLOS, had revenues of 49.2 million against expenses of $45.5 million in 2025 [R18-064, R18-066].

**F2. Entry is cheap and governed by published rules, not licences.** Crossref membership costs USD 275 for a small publisher [R14-031] and 1.00 USD per article registered [R14-032]. Web of Science evaluates new journals on quality criteria alone, without an impact threshold [R14-V07]. DOAJ, the open-access whitelist, asks for at least five research articles a year [R14-036].

**F3. Author fees have sourced price anchors.** The average fee actually paid in a large European dataset is 2,108 EUR per article [D40]; PLOS ONE charges $2,477 [R18-062]; 44% of articles are now gold open access [R18-074]. At the average fee, even 10 paid articles a year gives €21,080 [S01].

### Against

**A1. A new, unindexed journal has no evidenced pricing power.** 62.4% of DOAJ journals charge no fee [D39], and arXiv took 244,031 free submissions in 2024 [R7-067]. DOAJ will not consider a journal before it has a year of history or ten open-access articles [R14-037]. The scenario in F3 assumes paid articles that do not exist [S01].

**A2. The field's trust crisis punishes newcomers and volume.** Paper-mill output is doubling every 1.5 y [R14-040], and its authors argue this undermines trust in indexed journals [R14-V06]. Wiley's Hindawi unit retracted over 8,000 articles [R14-038, SECONDARY], and Wiley's research revenue decreased $37.6 million, or 3% [R18-078]. PLOS itself calls the article-centred incentive system flawed [R18-V07].

**A3. Scale is with the incumbents.** MDPI alone published more than 260,000 articles in 2025 [R7-065], out of 4.18 million worldwide [R18-072]. What a new independent journal typically publishes per year, and how many journals the main indexes hold, were not found [R14-G09]. No route specific to journals was found for any of the group's entities.

### Rebuttals

**For, answering A1.** Free journals coexist with a large fee market: PLOS took gross publication fees of 44,871 ($000's) in 2025 [R18-065]. The barrier is an editorial record, and the floor for that record is low and published [R14-036, R14-V07]; two years is long enough to meet it.

**Against, answering F1.** The $27.2B [R18-068] and PLOS's revenue belong to publishers with long indexed records; the only outcomes recorded here are three profitable incumbents [R7-P11, R7-P12, R7-P13, R20-P21], which says nothing about the survival of new journals. No row links fee levels to a journal's age or indexing status.

### Reading

- **Holds up on the for side:** the market exists and entry is cheap and rule-based [R14-031, R14-V07]; a non-profit open-access publisher covers its costs from fees [R18-064, R18-066].
- **Holds up on the against side:** an unindexed journal's power to charge fees is not supported by any row [D39, R14-037]; integrity failures carry real revenue costs [R18-078].
- **The rows cannot decide:** whether the journal can earn anything. The question here turns on whether "pursuing" means building a credibility layer or a revenue line, and the registers cannot choose between them. No row links fee levels to a journal's age or indexing status, and no route specific to journals was found for any of the group's entities.
- **Next steps:** (1) acceptance into DOAJ or the Web of Science emerging-sources index (the full criteria text is itself only partly read [R14-G08]); (2) a count of external authors willing to pay a fee, which the registers lack; (3) typical output and survival of new independent journals [R14-G09].


[↑ Back to top](#)

---

## 3. Digital media and advertising

*Project component: ASRP.media and the YouTube channel. The project models base-year ads and affiliate income of $10–50K [C14] (model, not checked), states a TikTok channel (STATED) and describes one affiliate purchase through a banner (NOT VERIFIED), all in `docs/PATHS_TO_MONEY_PRODUCTS.md`. Outcomes are recorded for more than half of the player rows, all profitable and all large platforms or programmes, for example YouTube [R7-P19], Meta [R7-P20] and Amazon Associates [R7-P21].*

### For

**F1. Advertising is large and growing in the group's English-speaking jurisdictions.** US digital advertising revenue was $294.6 billion in 2025 [R7-007]. UK advertising investment rose 6.4% to £46.7 billion in 2025 [R30-002, R30-001] and is forecast at £49.8 billion for 2026 [R30-003]; UK firms revised marketing budgets up at the strongest rate in nine quarters [R30-V01]. Meta's average price per ad rose 9% in 2025 [R25-130]. Among listed ad-funded and content-licensing platforms, Pinterest's operating result went from -125.678 to 319.883 USD million between 2023 and 2025 on revenue rising from 3055.071 to 4221.767 USD million, and Shutterstock's operating income stayed between 68.4 and 75.059 USD million while its revenue rose from 874.587 to 989.925 USD million [R20-718, R20-716, R20-706, R20-704, R20-1263, R20-1261, R20-1251, R20-1249]; these are platforms, not small publishers.

**F2. Platform payout rules let a small publisher earn without selling ads itself.** YouTube pays 55% of net long-form ad revenue [R7-017] and says it paid over $100 billion to creators and media companies in 2022-2025 [R14-042; the company's own figure]. Telegram shares 50% of ad revenue in public channels [R7-020] and passes on 100% of the stars from paid reactions [R14-043]. 84% of US adults use YouTube [R24-186], and online video is among the fastest-growing Russian segments [R14-V11].

**F3. Small publishers carry light regulatory duties and can add affiliate income.** The EU's platform rules exempt micro and small online platforms from their main platform duties [R31-051, R26-114]. Amazon's affiliate programme pays 4.50% on physical books [R7-006].

### Against

**A1. At the group's scale the income is thin, and the project's target sits above its own scenario.** At the book rate, assumed affiliate sales of $100,000 pay $4,500 [S03], below the bottom of the project's $10–50K line [C14]. Full YouTube monetisation requires 1,000 subscribers and 4,000 watch hours in 12 months [R7-019]. No science-media comparable was found [R7-G19], and platforms do not publish advertising prices by subject [R25-G01].

**A2. The Russian-language market is slowing and its main channels are under legal pressure.** Russian advertising growth fell to +5% in Q1 2026 from +30% in 2023 [R14-006], and the industry body says several segments are at or near negative growth [R14-V10]. A ban on advertising on Telegram and YouTube is reported, with a grace period to the end of the year [R26-032, SECONDARY], and rules for 2027-2028 are undecided [R26-033, SECONDARY]. YouTube's monetisation status for Russia is unconfirmed [R7-G17].

**A3. Platform rules cut ad income for the group's subject matter.** YouTube withholds ad earnings from videos promoting scientifically unproven remedies [R31-105]; LinkedIn bans dream-interpretation ads [R25-124]; VK bans esotericism [R25-054].

### Rebuttals

**For, answering A1.** The scenario counts only one affiliate rate on assumed sales [S03]; it leaves out the ad share [R7-017], Telegram's stars [R14-043] and UK advertising growth [R30-002]. The question asks whether the direction can be pursued, not whether it reaches its upper target in year one.

**Against, answering F2.** The payout rules are verified, but the $100 billion is the platform's own aggregate [R14-042] and says nothing about a small channel; creator income for Russian-language channels is unknown [R14-G05], and the recorded outcomes in this direction are for large platforms [R7-P19, R7-P20], not for small channels.

### Reading

- **Holds up on the for side:** the payout mechanisms [R7-017, R7-020, R14-043]; the size and growth of US and UK advertising [R7-007, R30-002]; the large platforms that pay are recorded as profitable [R7-P19, R7-P20].
- **Holds up on the against side:** the project's base line exceeds its sourced scenario [S03, C14]; the Russian channels face legal and platform risk (partly SECONDARY) [R14-006, R26-032]; platform rules cut ad income for this subject matter [R31-105, R25-124].
- **The rows cannot decide:** the group's audience size and revenue per thousand views, which are not in the registers; none of the recorded outcomes concerns a small publisher.
- **Next steps:** (1) the channels' own audited statistics and earnings; (2) science-media comparables [R7-G19]; (3) official confirmation of YouTube's monetisation status for Russia [R7-G17] and of Telegram creator economics [R14-G05].


[↑ Back to top](#)

---

## 4. Forecasting and prediction markets

*Project component: GFS, the Global Forecasting System. The project models base-year forecast sales and notes that the analysis code is private and cannot be measured (`docs/VALUATION.md`, model). Outcomes are recorded for about one fifth of the player rows: Robinhood profitable [R18-P01, R20-P29] and Gartner profitable [R6-P22, SECONDARY]; the Good Judgment row records none [R18-P04].*

### For

**F1. The sector is growing fast and attracting large capital.** Kalshi, a regulated prediction exchange, raised a $1 billion Series G [R20-1389] at a $40 billion post-money valuation [R20-1388] and states over $1 billion in non-sports annualised revenue [R20-1390; the company's own figure]. Robinhood reported event-contract revenue of $173 million in Q3 2026 [R18-025] and 16.4 billion contracts traded [R18-026]. The US regulator counts trading volume on registered prediction markets as exceeding $25 billion in 2025 [R14-044]. Robinhood's total revenue rose from 1865 to 4473 USD million between 2023 and 2025, with net income of 1883000000 USD in 2025 [R20-722, R20-720, R32-018]; these are group-wide figures, not event-contract revenue.

**F2. Regulators, central-bank staff and grant-makers value forecasts.** The CFTC preliminarily considers event contracts a source of economically useful information [R14-V13]; Federal Reserve staff call Kalshi markets a valuable benchmark [R14-V15]. Forecasting platforms have been funded by grants: Metaculus received $3,296,000 in July 2025 [R18-030], and the fund behind it states $50+ MILLION given, but its page lists the forecasting fund as closed [R18-033].

**F3. A non-trading route exists for a research product.** Paid research and advisory is large (Gartner's revenue was $6.5 billion [R6-032], a proxy that covers far more than forecasting), Good Judgment operates and sells subscription forecasts [R18-P04], and DARPA's science office accepts proposals from non-US sources [R29-046].

### Against

**A1. The trading route is closed to a small group, and the regulator is tightening.** A US event-contract venue needs CFTC designation, which Kalshi has held since 2020 [R6-034]; Polymarket paid a $1.4 million penalty for running an unregistered venue [R26-042]. The CFTC has proposed factors under which event contracts can be barred [R14-V14]. Stripe prohibits prediction services related to gambling [R25-025], Google requires a licensed provider for prediction-market ads [R25-014], Telegram Ads bans "tips, odds, forecasts" [R31-114], and Kazakhstan's advertising law restricts bookmaker advertising [R31-097].

**A2. There is no evidence that the system's data source predicts anything.** Evidence on forecasting from dream or biosensor data was not sought [R6-G14], while institutional users judge forecasts against benchmarks [R14-V15], and frontier language models already approach the human crowd though they trail experts [R14-V16].

**A3. The paid-foresight market cannot be sized and prices are not published.** The paid-foresight segment is known only through a proxy [R6-G13, SECONDARY only]; Good Judgment's prices are not disclosed [R18-G01]; official prices for Good Judgment and Metaculus were only partly found [R14-G14]. Much of the sector data is company-stated or press-relayed [R14-G15].

### Rebuttals

**For, answering A1.** The question does not require a trading venue. Grant-funded platforms show a research route that needs no licence [R18-030, R18-033], and the US science office route does not depend on ownership [R29-046].

**Against, answering F1.** The valuations and volumes belong to licensed exchanges; even their fee revenue is about 1.15% of traded volume [D35, from a SECONDARY input]. None of that is addressable without the licence the group does not have, and the recorded outcomes are Robinhood's, which has a licensed exchange venture [R18-P01], and a research-advisory proxy [R6-P22, SECONDARY], not a small forecasting firm.

### Reading

- **Holds up on the for side:** the sector is real, growing and regulated [R18-025, R14-044, R6-034]; grant-funded forecasting exists as a route without a trading licence [R18-030, R18-033].
- **Holds up on the against side:** the trading route is closed without a licence [R26-042]; the regulator is tightening [R14-V14].
- **The rows cannot decide:** whether GFS forecasts are accurate, which every buyer named in the registers tests first. The question turns on this single fact.
- **Next steps:** (1) a benchmarked accuracy record for forecasts built on the group's data source [R6-G14]; (2) the size and prices of paid foresight [R6-G13, R14-G14, R18-G01]; (3) the CFTC's final rule, whose comment period closed on July 27, 2026 [R14-045] but whose outcome is not recorded.


[↑ Back to top](#)

---

## 5. Blood plasma products and haemostasis

*Project component: the Hyperbolic Field Blood Plasma study. The project models licensing and sponsored research (plasma, agriculture, yeast together) as a base-year line (`docs/VALUATION.md`, model) and names Cortical Labs as in active negotiations (`docs/TARGET_MARKETS.md`, NOT VERIFIED there). Outcomes are recorded for five of the twelve player rows: Octapharma, Grifols and ADMA Biologics profitable [R15-P09, R2-P14, R20-P30; R2-P17, UNKNOWN] and Biotest loss-making [R15-P10].*

### For

**F1. The market is large and its leaders are profitable.** Two agencies put plasma fractionation at USD 38.88 billion [R2-052, THIRD-PARTY ESTIMATE] and USD 36.7 billion [R2-054, THIRD-PARTY ESTIMATE]. Octapharma, privately held, reports record sales and profit [R15-V11], with net sales of €3.64 billion [R15-027] and operating income of €577 million [R15-028]. CSL Behring had revenue of $11.4 billion [R2-041]. ADMA Biologics, a listed maker of plasma-derived biologics, raised revenue from 258.215 to 510.173 USD million between 2023 and 2025 and operating income from 21.632 to 191.443 USD million, with net income of 146930 thousand USD in 2025; Grifols' net revenue rose from 7212 to 7524 EUR million and its net profit from 213 to 500 EUR million between 2024 and 2025. Both are recorded as profitable [R20-429, R20-427, R20-444, R20-442, R33-045, R33-201, R33-200, R33-203, R33-202, R20-P30, R2-P14].

**F2. Haemostasis diagnostics, the closer fit for a coagulation study, has a defined and priced US route.** Coagulation analysers are Class II devices [R2-056]; a 510(k) submission costs $28,653 [R21-001] with a decision within 90 days [R21-005]. Sysmex's haemostasis sales were 72,409 (JPY million) in the year to March 2026 [R17-121], and Werfen's diagnostics group sold €2.131 billion [R2-055].

**F3. Research money for this kind of work is open to the group's non-US entities.** The NIH accepts foreign organisations for general grants [R29-045], UK entities can join Horizon Europe [R29-021], and Kazakhstan's Science Fund lists life sciences and biotechnology as priorities [R29-034].

### Against

**A1. The product market is closed to a small supplier.** Fractionated plasma products are regulated as Biologics License Applications [R2-057], and the buyers are vertically integrated groups that run their own collection [R15-029].

**A2. Even established players face weak margins and price pressure.** Biotest's operating result was –51.3 million euros [R15-032, R15-V12]; a CSL coagulation-reversal product declined by 17% on price pressure [R2-043]; Sysmex's haemostasis sales fell from 82,346 to 72,409 (JPY million) [R17-120, R17-121].

**A3. There is no validated result, no confirmed counterparty and no qualifying grant route.** The Cortical Labs negotiation is unconfirmed [R2-G24, R15-G20]; haemostasis revenue for Stago and Siemens is not disclosed [R15-G17]; the EU route for a plasma-related claim is unknown [R15-G18]. Kazakhstan's Science Fund requires readiness level 6 [R29-035] and 45% co-financing [R29-032], and the project itself describes its research programmes as lab-stage (`docs/VALUATION.md`).

### Rebuttals

**For, answering A3.** A sponsored-research or grant route does not need a validated product, only a credible proposal; the NIH [R29-045] and DARPA [R29-046] routes do not depend on US ownership.

**Against, answering F1.** The market figures size plasma-derived medicines, which the group does not make; the profitable leaders are potential buyers, not comparables. Of the four companies with recorded outcomes, three are profitable and one, Biotest, is loss-making [R15-P09, R2-P14, R20-P30, R15-P10]; all make plasma medicines, which the group does not, so they are possible buyers, not comparables for it.

### Reading

- **Holds up on the for side:** a diagnostics route is defined and priced [R2-056, R21-001]; a private plasma leader reports record sales and profit [R15-V11]; research money from non-US sources is open for general science [R29-045, R29-046].
- **Holds up on the against side:** entry into plasma medicines is closed to a small supplier [R2-057]; the claimed counterparty is unconfirmed [R2-G24].
- **The rows cannot decide:** whether the field has any effect on coagulation; the study did not measure clotting, and the registers hold no measurement of it.
- **Next steps:** (1) a direct clotting measurement, then an independent replication (no gap row; not sought by the registers); (2) public confirmation from the named partner [R2-G24]; (3) the size of the haemostasis diagnostics segment beyond Sysmex [R15-G17].


[↑ Back to top](#)

---

## 6. Yeast and industrial fermentation

*Project component: the Hyperbolic Field Yeast study; a context direction. The project's licensing line is the same combined base-year model as above (`docs/VALUATION.md`). Outcomes are recorded for five of the nine player rows: AB Mauri, Angel Yeast and Novonesis (two rows) profitable [R2-P07, R2-P08, R2-P09, R20-P40] and Ginkgo Bioworks, a synthetic-biology platform, loss-making [R20-P15, R33-034].*

### For

**F1. The buyers are large, profitable and growing.** Two agencies size the yeast market at USD 5.83 billion [R2-028, THIRD-PARTY ESTIMATE] and US$5.1 Bn [R2-029, THIRD-PARTY ESTIMATE]. Angel Yeast plans growth of 10% or more [R2-024] and its core segment grew 10.09% in 2025 [R15-V14, SECONDARY]; Novonesis grew 7% organically [R2-025]; ABF's ingredients arm earns an 11.3% margin [D11]. Of the recorded outcomes, AB Mauri, Angel Yeast and Novonesis are profitable, Novonesis with a net profit of 583.6 EUR million in FY2025 [R2-P07, R2-P08, R2-P09, R35-023], and Ginkgo Bioworks is loss-making [R20-P15]. Novonesis reports adjusted net profit up 17% in 2025 [R32-071], and a broker note puts Angel Yeast's 2025 revenue at 167.29 亿元, up 10.08%, with net profit of 15.44 亿元, up 16.60% [R15-038, SECONDARY].

**F2. The buyer set is concentrated, which makes outreach finite.** A few groups dominate: Lesaffre at 3 billion euros [R2-020], Angel Yeast at 167.29 亿元 [R2-023], ABF's ingredients at 2,105 GBP million [R2-021].

**F3. Fermentation assets command value.** Novonesis's alliance stake was sold for €1.5 billion [R20-1403], and fermentation firms still raised $357 million in 2025 [R2-026, THIRD-PARTY ESTIMATE]. Kazakhstan's Science Fund lists biotechnology as a priority [R29-034].

### Against

**A1. Nothing shows what a producer would pay for a kinetics improvement.** The registers hold no price, pilot or buyer statement for such a result, and the industry buys on plant-scale yield.

**A2. Demand and capital are softening.** AB Mauri's profit declined on weak US demand [R17-V05]; fermentation funding fell to $357 million from $651 million [R2-026, R15-035, both THIRD-PARTY ESTIMATE], with profitability questions raised [R15-V13].

**A3. The evidence is thin even at the frame level.** Lallemand's revenue is unknown [R2-G08], Angel Yeast's figures come from a broker note [R15-G21], and a precision-fermentation market size from a non-industry source was not found [R15-G23].

### Rebuttals

**For, answering A2.** A falling funding total for alternative-protein start-ups [R2-026, THIRD-PARTY ESTIMATE] does not touch the incumbents, which still grow [R2-025, R15-V14, SECONDARY].

**Against, answering F1.** Buyer health is irrelevant without a result the buyer can test at plant scale; the registers hold none, and the profitable outcomes are of the buyers, not of suppliers like the group.

### Reading

- **Holds up on the for side:** a real, concentrated and mostly healthy buyer set [R2-020, R2-025, R2-P07, R2-P08, R2-P09], which makes outreach finite.
- **Holds up on the against side:** the registers hold no evidence of willingness to pay for a kinetics improvement; demand and capital are softening [R17-V05, R15-V13].
- **The rows cannot decide:** whether the study's effect holds outside a laboratory.
- **Next steps:** (1) independent replication at pilot scale (not in the registers); (2) one named producer's price or trial terms; (3) a precision-fermentation market size [R15-G23].


[↑ Back to top](#)

---

## 7. Aquaculture and caviar

*Project component: <!-- claim:s-mkt-caviar-planned -->the Hyperbolic Field Fish Caviar study, which is planned, not started<!-- /claim:s-mkt-caviar-planned -->; a context direction. Outcomes are recorded for four of the five player rows: the largest caviar producer profitable [R2-P11, SECONDARY; R15-P12], Benchmark Genetics acquired [R2-P12] and Mowi, the salmon farmer, profitable, with operational EBIT of 727 EUR million in FY2025 [R27-P08, R35-032].*

### For

**F1. Caviar volume is growing and the leader is profitable.** A consultant puts global caviar sales at 808.4 tons in 2025 [R15-039, THIRD-PARTY ESTIMATE] against 389.6 tons in 2020 [R15-040, THIRD-PARTY ESTIMATE], 2.07 times [D70, from THIRD-PARTY ESTIMATE inputs], and forecasts 1,343.9 tons in 2030 [R15-042, THIRD-PARTY ESTIMATE]. The largest producer reported net profit of RMB365.0 million [R15-044].

**F2. Value per kilogram is high enough to pay for a yield gain.** The leader's average price was 2,396 RMB per kg [R15-047] and Beluga 7,486 RMB per kg [R15-048]. The wider aquaculture market is worth USD 313 billion [R2-031], and a salmon producer such as Mowi earns EUR 727 million of operating profit [R27-122] on EUR 5.73 billion turnover [R27-120].

**F3. The buyer set is small and identifiable.** The top five companies hold approximately 57.7% [R15-050, THIRD-PARTY ESTIMATE].

### Against

**A1. Biology rules out a commercial proof within two years.** Females take between 8 and 10 years to mature [R2-035], and about 20 tonnes of sturgeon meat come with each tonne of caviar [R2-034]. The study is only planned.

**A2. The market evidence comes from the market leader's own prospectus.** The growth forecast is the issuer's commissioned consultant [R15-V15, SECONDARY]; the same document warns that the fair value of its fish can swing and make results highly volatile [R15-V16]. Current trade data [R15-G25] and the market's value [R17-G02] are unknown.

**A3. Supply is concentrated where the group has no presence.** China produced 84% of sturgeon in 2020 [R2-033]; the next four producers are anonymised [R15-P13]; no route specific to aquaculture was found for any of the group's entities.

### Rebuttals

**For, answering A1.** A two-year programme could test embryonic development in a hatchery, not caviar output, and the high price per kilogram [R15-047] gives a producer reason to fund such a trial.

**Against, answering F1.** The growth and profit both come from one issuer's filing with its consultant [R15-V15, SECONDARY; R15-044]; independent production data is missing [R15-G26].

### Reading

- **Holds up on the for side:** high value per kilogram [R15-047] and a concentrated buyer set [R15-050, THIRD-PARTY ESTIMATE].
- **Holds up on the against side:** the 8-to-10-year cycle is a hard limit on proof [R2-035]; the market evidence comes from one issuer and its commissioned consultant [R15-V15, SECONDARY].
- **The rows cannot decide:** whether any producer would fund a trial; the study has not begun.
- **Next steps:** (1) a hatchery-level result on egg or embryo development (not in the registers); (2) independent production and trade data [R15-G26, R15-G25].


[↑ Back to top](#)

---

## 8. Artificial intelligence

*Project component: the AI direction of the research cluster; a context direction with no named product. No outcome is recorded for any of the player rows.*

### For

**F1. Capital and adoption are at record levels.** Corporate AI investment was $581.7 billion in 2025 [R5-045], adoption by organisations 88% [R14-052], and generative AI reached 53% of the population within three years [R14-V17]. Venture funding to AI was $211 billion [R31-043, THIRD-PARTY ESTIMATE].

**F2. The cost of building on frontier models is falling.** Anthropic's top model lists at $4 / MTok input against $15 for the previous generation [R14-050], and a mid-tier model at $2 / MTok input [R14-049].

**F3. Public funding routes for AI work exist in every jurisdiction.** The EIC Accelerator gives grants up to €2.5 million [R22-085] to small firms established in a Member State or an Associated Country [R22-095], and a company established in an associated country is eligible on the same terms [R30-110]; the UK has been associated since 1 January 2024 [R29-021]; the US NSF seed fund gives up to $2 million to about 400 companies each year [R22-127, R22-128]; Kazakhstan's Science Fund lists AI [R29-034] and Astana Hub status is built for information-technology income [R29-009, R29-010]. Innovate UK's competition on increasing the energy efficiency of AI systems is open to start-ups, spin-outs and UK-registered SMEs and closes on 20 January 2027 [R30-103].

### Against

**A1. There is no product, customer or price.** The registers hold no data on any segment the group's AI work could serve; investment and spending totals are not sales [R5-045].

**A2. Falling prices and concentrated capital squeeze small entrants.** Lower model prices [R14-050] leave little room for a thin layer on top; half of US venture value went to 0.05% of deals [R26-060, THIRD-PARTY ESTIMATE].

**A3. The funding routes are oversubscribed or conditional.** The EIC received 923 full applications at its 1 October 2025 cut-off [R22-078] and, in an evaluation round announced on 17 February 2026 whose cut-off the page does not print, selected 61 companies [R22-081], leaving 60 positively assessed applicants unfunded [R22-V05]; US seed funding requires US ownership [R22-125]. Documented AI incidents reached 362 [R14-054], and the EU AI Act already applies [R26-001].

### Rebuttals

**For, answering A1.** A research grant does not need a priced product, and the routes in F3 fund research directly.

**Against, answering F3.** Every route in F3 is competitive or conditional [R22-081, R22-125], and none can be applied for without stating the product the registers lack.

### Reading

- **Holds up on the for side:** the scale of capital and adoption [R5-045, R14-052], and public funding routes in every jurisdiction [R22-085, R22-127, R29-034].
- **Holds up on the against side:** the absence of a defined offer; the funding routes are competitive or conditional [R22-081, R22-125].
- **The rows cannot decide:** anything about the group's AI work, because it is not specified.
- **Next steps:** (1) state an AI product, customer and price; (2) confirm on the EIC's own page that UK-established companies are eligible, which the association rule implies [R30-110, R29-021, R29-G04].


[↑ Back to top](#)

---

## 9. Art market

*Project component: ASRP.art and its sensing platform for viewer reactions. The project plans paid certification within 3–6 months and cites a $600 B market (`docs/PATHS_TO_MONEY_PRODUCTS.md`; the figure is marked NOT VERIFIED there and contradicted [C01]). Outcomes are recorded for four of the eight player rows: Christie's [R8-P18, R35-044] and the art insurer Hiscox [R15-P05, R35-042] profitable, Artnet taken over by its main shareholder [R20-P37, R35-040] and Auction Technology Group loss-making after a goodwill impairment [R27-P07, R35-034].*

### For

**F1. The market is large, recovering and centred where the group's US entity is.** Global art sales were $59.6 billion in 2025 [R8-001], up 4% [R8-002], and the US accounts for 44% by value [R8-008]. Online-only sales were $9.2 billion [R8-006].

**F2. Collectors are open to new formats.** 51% of surveyed wealthy collectors bought a digital artwork in 2025 [R15-V05]. Two auction houses alone report $7.1 billion [R8-010] and $6.2 billion [R8-011] of sales, so a handful of counterparties could carry a pilot.

**F3. Data and online intermediaries do earn revenue.** Artnet reported total revenue of 22,242 k [R20-1383], and Auction Technology Group's revenue rose to 190151 from 174148 thousand [R27-023, R27-024].

### Against

**A1. The repository overstates the market tenfold and the digital niche is small.** The project's figure is 10.1 times the sourced one [D44, C01]; digital, film and video art are 3% of dealer sales [R15-017]; NFT art sales at auction are not disclosed [R15-G10].

**A2. The intermediaries closest to a data layer lose money.** Auction Technology Group booked a goodwill impairment of -150863 and a loss before tax of (145,779) thousand [R27-029, R27-096, R27-V01]; Artnet's operating result was –1,136k [R20-1385], blamed on weaker collector appetite [R20-V06]. The smallest dealers saw the sharpest decline [R18-V01].

**A3. No buyer, price or validation exists for a neurophysiological valuation layer.** No such source was found, and the obvious comparators for authentication were not verified [R8-P20, status UNKNOWN].

### Rebuttals

**For, answering A1.** Correcting $600 B [C01] to $59.6 billion [R8-001] leaves a market far larger than any certification service needs; the correction changes the pitch, not the question.

**Against, answering F3.** The two intermediaries with revenue are also the two with losses [R27-096, R20-1385]; revenue without profit is not support for a new entrant.

### Reading

- **Holds up on the for side:** the corrected market size is large and recovering [R8-001, R8-002]; collectors are open to digital formats [R15-V05].
- **Holds up on the against side:** the project's own market figure is contradicted [C01, D44]; the nearest data intermediaries are loss-making [R27-096, R20-1385].
- **The rows cannot decide:** whether a reaction score predicts or explains sale prices; no validation exists in the registers.
- **Next steps:** (1) a validation study comparing scores with sale outcomes (not in the registers); (2) a priced pilot with a gallery; (3) the authentication comparators' pricing [R8-G15].


[↑ Back to top](#)

---

## 10. Sleep economy and lucid dreaming

*Project components: the "Banchenko-Market" concept and the school. The project cites a $400–600B sleep economy [C02] (unconfirmed), a 5.6% growth in research interest [C05] and a retail slice of $3,000,000 to $100,000,000 [S04] built from its own judgement inputs [C10, C11]. Outcomes are recorded for about two thirds of the player rows: Oura, ResMed and Somnigroup profitable [R8-P06, R8-P01, R8-P02], Sleep Number loss-making [R8-P03], Eight Sleep operating without published accounts [R8-P05] and an agreement for Headspace to be acquired [R19-P07].*

### For

**F1. The need is common and people already spend on it.** 15.4% of US adults have trouble falling asleep on most days [R24-161], 48% have used a sleep tracker [R24-152], and 16% spent $200–500 on sleep products in a year, with 6% spending over $500 [R24-156, R24-155]. 55% of people report at least one lucid dream [R8-046] and 23% one a month or more [R8-047].

**F2. Companies selling into sleep reach revenue, and lucid-dream offers are priced.** Oura's revenue was $907.9 million [R12-014] with net income of $60.8 million in nine months [R12-019]; Eight Sleep reports over $500 million of cumulative sales [R29-133; the company's own figure]. Russian lucid-dreaming courses sell at 11 800 руб. [R28-033] and 9 999 ₽ [R28-035]; a dream headband lists at $449 and $1299 [R19-032, R19-033]. A systematic review finds mnemonic techniques the most effective induction route [R12-V15], which suits teaching. ResMed's revenue rose from 4685.297 to 5653.443 USD million and its operating income from 1319.893 to 1886.715 USD million between its fiscal years to June 2024 and June 2026 [R20-736, R20-734, R20-748, R20-746].

**F3. Sleep research funding is rising, and its general grants are open to foreign applicants.** NIH sleep-research support rose from 493 to 614 million USD between FY2021 and FY2025 [R23-001, R23-005]; the NIH treats foreign organisations like domestic ones for its general grants, each funding notice setting its own eligibility [R29-045]. Its small-business programme shows 27 Phase II sleep project records in FY2024, including continuation years [R22-058], and 795 SBIR records match "sleep" across all years [R23-035], but SBIR requires a firm owned and controlled by US citizens or permanent residents [R11-003]. FDA's wellness guidance names relaxation and stress among permitted claims [R26-015].

### Against

**A1. The project's market figures do not hold.** The $400–600B range has no primary source [C02, R8-G01] and is 3.33 times the only method-publishing figure [D50]; the "5 of 18 subjects" test is contradicted by the essay cited [R8-G03].

**A2. Induction devices are unproven, and free methods compete.** No induction technique had been shown to work reliably [R12-V16]; EEG-based devices' accuracy is unproven [R12-V17, SECONDARY]; whether an earlier headband shipped is unknown [R8-P04, SECONDARY], as are the fates of earlier masks [R8-P08, status UNKNOWN]. A long-running Russian school gives its methods away and says it sells no knowledge [R28-V07].

**A3. The closest comparables run deficits and the channels restrict the topic.** The Monroe Institute's expenses exceeded revenue in 2023, 5,274,465 against 4,221,775 USD [R29-094, R29-091, both SECONDARY]; the dream-research association took in 294,512 against expenses of 325,128 USD in 2024 [R29-119, R29-122, both SECONDARY]. LinkedIn bans dream-interpretation ads [R25-124] and VK bans esotericism [R25-054]. The largest Russian lucid-dreaming Telegram channels found have 24.4K and 12.1K subscribers [R28-005, R28-006].

### Rebuttals

**For, answering A1.** Wrong top-down totals do not remove bottom-up demand [R24-161, R24-152]; Oura's membership model keeps about 85% of paid members over 12 months [R20-1293].

**Against, answering F2.** The recorded outcomes are for sleep-tracking, bedding and respiratory-device companies [R8-P06, R8-P02, R8-P01], and one smart-bed company is loss-making [R8-P03]; none is for induction or teaching, and the closest comparables in consciousness education run deficits [R29-094, R29-122, SECONDARY].

### Reading

- **Holds up on the for side:** common sleep problems, existing spending and lucid-dream experience [R24-161, R24-156, R8-046]; priced lucid-dreaming offers and profitable sleep-tracking companies [R28-033, R12-014].
- **Holds up on the against side:** the project's market-size claims fail their checks [D50, R8-G03]; there is no controlled evidence for induction devices [R12-V16].
- **The rows cannot decide:** whether a paid lucid-dreaming offer earns more than free methods, and at what price.
- **Next steps:** (1) price points and sales of lucid-dreaming apps and courses [R8-G10]; (2) outcomes of earlier dream devices [R8-G08]; (3) a second method-publishing sleep-economy figure [R12-G10].


[↑ Back to top](#)

---

## 11. Wellness economy, workplace wellness and neurofeedback

*Project components: ASRP.drift (neurointegrative platform), GMS and ASRP.dance. The project says ASRP.drift will seek institutional partnerships after clinical validation and that ASRP.dance has no published study (`docs/PATHS_TO_MONEY_PRODUCTS.md`, STATED). Outcomes are recorded for two of the player rows: ZOE, loss-making [R12-P19], and Hims & Hers, profitable [R12-P20].*

### For

**F1. Spending is very large and growing, and employers buy.** The wellness economy reached $7.5 trillion in 2025 [R8-013], growing 8.9% [R8-014, R12-V18]; workplace wellness is $55.9 billion [R8-018]; 83% of large US firms offered a programme in 2025 [R8-024]. US fitness membership reached a record 81 million [R19-064, R19-V13], and NIH support for complementary and integrative health rose from 551 to 696 million USD [R23-011, R23-015].

**F2. Several funding routes could apply to this direction, each with conditions.** Kazakhstan's QazInnovations grants up to 80 million tenge with 10% co-financing [R29-V08, R29-024]; the Science Fund up to 250 000 000 tenge, though its 2026-2028 window closed on 10 January 2026 [R29-030, R29-031]; the UK offers a 20% research tax credit [R29-040] and investor relief on up to £250,000 [R29-016].

**F3. Wellness-only offers are already sold at known prices.** Neurofeedback practitioner sessions run between $75 and $150 [R8-032]; a consumer EEG headband sells at $474.99 [R19-027]; one neurofeedback app shows 41,000+ members [R8-031]. Peloton's operating result turned from -529.0 in FY2024 to 160.7 million USD in FY2026 [R27-094, R27-092]. A 2026 meta-analysis pooled 19 randomised trials of dance and depressive symptoms [R8-028]. Hims & Hers, a consumer health subscription platform, raised revenue from 872 to 2347.637 USD million between 2023 and 2025 and reported net income of 128365 thousand USD in 2025 [R20-536, R20-534, R33-162, R12-P20]; Peloton's subscription gross margin rose from 67.8 % to 69.1 % between FY2024 and FY2025 [R27-079, R27-078]; Beachbody's operating result reached 5.528 USD million in 2025 after -140.988 in 2023 [R20-827, R20-825].

### Against

**A1. The evidence that buyers get results is negative.** A randomised trial across 160 worksites found no significant differences in health, spending or employment after 18 months [R8-025, R12-V19]; the Illinois study rules out 83 percent of earlier estimates [R8-026]; a meta-analysis fails to support neurofeedback for ADHD [R8-027].

**A2. Consumer wellness revenue is volatile.** ZOE's revenue fell 48.5% [D63] and it is recorded as loss-making [R12-P19], while Hims & Hers, the other player with a recorded outcome, is profitable [R12-P20, R33-162]; Peloton's paid subscriptions fell from 2.976 to 2.553 million [R27-070, R27-068].

**A3. The funding routes have conditions the group has not shown it meets.** QazInnovations signed 20 of 990 applications [R29-026] and needs a completed accelerator plus completed research results, a prototype or an MVP [R29-025]; the Science Fund needs an accredited applicant [R29-033], readiness level 6 [R29-035] and 45% co-financing [R29-032], and its window closed on January 10, 2026 [R29-031]; Innovate UK needs a registered UK company [R29-017] and its Smart grants are closed [R29-019]. The group's own record is 0 awards from 12 applications (project's claim).

### Rebuttals

**For, answering A1.** The trials judge clinical and cost outcomes of employer programmes; the routes in F3 sell wellness training priced at the session level [R8-032], which does not need those outcomes.

**Against, answering F2.** Every route in F2 is conditional (see A3), and the success rate where printed is 20 of 990 [R29-026].

### Reading

- **Holds up on the for side:** a large market and existing priced offers [R8-013, R8-032]; several conditional funding routes could apply [R29-024, R29-030, R29-040, R29-016].
- **Holds up on the against side:** negative trial evidence for employer outcomes [R8-025]; strict grant conditions whose fulfilment by the group was not checked [R29-026, R29-032, R29-035].
- **The rows cannot decide:** whether the group meets any grant's eligibility, or whether its programmes produce measurable results.
- **Next steps:** (1) pilot data with outcome measures (not in the registers); (2) the Science Fund's success rate and competitions open to legal entities [R29-G06]; (3) neurofeedback's regulatory status [R8-G14].


[↑ Back to top](#)

---

## 12. Wellness wearables and crystals

*Project components: the DAAT Crystal and the Inspira-X breathing sensor. The project states 10 crystals ordered at $3,500 under contracts or prepayments, shipment pending (owner-reported, not verified; not delivered, so not recognised revenue) (`docs/VALUATION.md`, NOT VERIFIED there) and prices the crystal at $3,500 [C09]. Outcomes are recorded for about two fifths of the player rows: Oura and Garmin profitable [R5-P11, R5-P12], WHOOP operating without published accounts [R12-P02] and Hapbee under a failure-to-file cease trade order since May 2026 [R12-P06, R32-077].*

### For

**F1. Two wellness-wearable makers with filed accounts, Oura and Garmin, are growing and profitable, Oura partly on subscription revenue.** Oura's revenue grew 123% [D64] to $907.9 million [R12-014], with net income of $60.8 million in nine months [R12-019] and about 85% paid-member retention [R20-1293]. WHOOP states a $1.1B bookings run rate and positive operating cash flow [R20-1402; the company's own figures]. 41.1% of US adults used a wearable for health in 2024 [R24-190]. Garmin's revenue rose from 5228.252 to 7245.519 USD million between 2023 and 2025 and its operating income from 1092.16 to 1876.076 USD million [R20-774, R20-772, R20-789, R20-787]; its Fitness segment grew 32.8 % in FY2025 [D27]. Apple describes its wearables category as relatively flat [R19-V12].

**F2. The US has a clear wellness-only lane, and sales channels exist in Kazakhstan.** FDA does not intend to review low-risk wellness products as devices [R21-V01, R5-044], and closed its matter with WHOOP once the product and labelling changed [R12-V02]. Kazakhstan's main marketplace sells natural stones at a 12,5% commission [R21-020].

**F3. Price points near the project's exist.** A frequency device lists from $4,049.00 [R12-007] and a bundle at $6,400.00 [R12-009]; large quartz specimens list at $3125.00 [R12-011]. The project's price is 0.86 times the first [D67].

### Against

**A1. There is no efficacy evidence and no like-for-like comparable.** People holding real or fake crystals reported similar sensations [R12-V05, SECONDARY]; no crystal sold for cognition with a published basis was found [R12-G08]; the price is 8.77 times an Oura ring [D28], and Oura itself warns its prices may be seen as too high [R20-V02].

**A2. Claims have been enforced in the US and the UK, and Kazakhstan's rules restrict them.** The FTC took $2 million from Lumosity [R12-045] and at least $4 million over the Quell wearable [R12-046]; FDA warned WHOOP [R12-V01] and NeuroField [R12-V03]; the UK advertising regulator ruled against a magnetic bracelet [R26-100], a health scanner [R26-101] and a bio-resonance device [R31-061]; Kazakhstan's rules forbid exaggerating a medical device's area of use [R31-093]. FDA's lane covers only low-risk, wellness-only products [R21-V02].

**A3. The crystal market is unsized and the hardware market is flattening.** Crystal market sizes are agency estimates without trade data [R5-G14]; Apple's wearables category was relatively flat [R19-V12]; Healy's sales are unknown [R28-G03].

### Rebuttals

**For, answering A2.** All the enforcement cases are about claims; FDA's own closure for WHOOP [R12-V02] and its guidance on non-invasive sensing [R31-082] show the lane stays open if claims stay within wellness.

**Against, answering F1.** Oura sells a measuring device at $349 to $499 [R20-1295]; a $3,500 crystal [C09] without measured effect is a different product; the recorded outcomes are for measuring-device makers, and none is for a crystal seller.

### Reading

- **Holds up on the for side:** the growth of measuring wearables [R12-014, D64, R24-190]; a defined wellness-only lane in the US [R21-V01].
- **Holds up on the against side:** claim-driven enforcement in the US and the UK and restrictive rules in Kazakhstan [R12-045, R26-100, R31-093]; the absence of any comparable for the crystal [R12-G08].
- **The rows cannot decide:** whether the owner-reported orders and sales occurred, and whether the crystal has any measurable effect.
- **Next steps:** (1) results of the crystal study, which the project says is recruiting; (2) sales data for comparable crystal or energy devices [R5-G14, R12-G08]; (3) Kazakhstan's device registration route [R31-G04].


[↑ Back to top](#)

---

## 13. NFTs, tokenised assets and token issuance

*Project components: ASRP.exchange and Kapusta.money. The project models NFT publication-token sales of $5–20K [C19] and a token sale as base-year lines, and <!-- claim:s-mkt-exchange-not-live -->states no token is issued and no exchange is live<!-- /claim:s-mkt-exchange-not-live --> (`docs/VALUATION.md`). Outcomes are recorded for two of the player rows, both large platforms and both profitable: Coinbase [R20-P24] and the Apple App Store [R21-P08].*

### For

**F1. Legal paths exist in the EU and the US.** Unique NFTs fall outside the EU crypto-asset regulation [R9-022, R29-005]; utility tokens for an existing service and offers under 1 million EUR are exempt from its white-paper duties [R29-006, R29-007, R29-V06]. The SEC and CFTC treat digital collectibles as a separate class in a taxonomy [R15-011, R15-V03], and the SEC chair has said, as a personal opinion, that he does not see them as securities [R9-023]; neither settles how a project token sale would be treated. Kazakhstan's financial centre offers a time-limited sandbox licence, though whether a token issuer qualifies is not stated [R29-042, R29-V07], and a national digital-asset regime came into force on 1 May 2026 [R26-029].

**F2. Activity and users persist.** 2025 NFT sales volume was about $5.63 billion [R9-005, SECONDARY]; a record 18.1 million NFTs sold in one quarter of 2025 [R18-019]; 10 percent of US adults used crypto in 2025 [R24-109] and 13% of euro-area consumers own crypto-assets [R24-167].

**F3. Major channels allow NFT sales and ads.** Meta's crypto policy page, read in its Russian-locale version, lists NFTs among products that need no written permission [R31-039, R28-V06], though an English-page reading could not confirm the grouping [R25-G04]; Apple allows NFT sales through in-app purchase [R25-029]; the Bank for International Settlements calls tokenisation transformative [R15-V01]. Coinbase's revenue rose from 3108.383 to 7181.325 USD million between 2023 and 2025, with an operating result of -161.662 in 2023 and 1435.441 USD million in 2025, and Exodus, a self-custody wallet company, grew revenue from 56.185 to 121.551 USD million [R20-833, R20-831, R20-842, R20-840, R20-857, R20-855]; TikTok lists NFTs among products that may be allowed in US and Canada ads, for licensed advertisers and when not presented as investments [R31-034, R25-111].

### Against

**A1. In Kazakhstan, the planned jurisdiction, licensed firms may not touch NFTs or utility tokens.** The rules bar authorised firms from any related activity except custody [R15-009, R15-V04, R29-004], define an NFT as an Investment [R29-002], and say nothing that permits an unlicensed issuer [R29-003, R29-G01, R15-G07].

**A2. The market has collapsed and its volumes are inflated.** Sales fell 76.2% from 2022 [D53, SECONDARY inputs]; 2024 was among the worst years [R18-V05]; wash trading is present [R15-001, R15-V02]; NFT.NYC attendance fell from 18,000+ to 1,000+ [R28-039, R28-042]; UK crypto holding fell from 12% to 8% [R24-009].

**A3. Enforcement and payment gates are tight.** The SEC took $1 million [R26-036], more than $6.1 million [R26-037] and $750,000 [R26-073] over NFT offerings, and a class action settled for $4,000,000 [R26-099]. Stripe prohibits secondary NFT sales [R31-119]; PayPal requires pre-approval [R31-010]; Kickstarter and Indiegogo prohibit NFT projects [R18-002, R31-026]; the UK regime starts only on 25 October 2027 [R31-075].

### Rebuttals

**For, answering A1.** The question needs only one entity; the US entity can use the EU exemptions [R29-006, R29-007] or the US collectibles treatment [R15-011].

**Against, answering F1.** The exemptions cover unique items; NFTs in a series may fall inside the EU rules [R15-007], and fungible rating tokens would be inside. No row shows any buyer for consciousness-state or rating tokens, and the recorded outcomes are for two large platforms [R20-P24, R21-P08], not for an issuer of such tokens.

### Reading

- **Holds up on the for side:** narrow EU and US paths exist [R29-006, R15-011]; activity and users persist (partly SECONDARY) [R18-019, R24-109, R9-005].
- **Holds up on the against side:** the Kazakhstan restriction [R15-009]; the collapse in volume (SECONDARY figures) [D53]; tight enforcement and payment gates [R26-036, R31-119].
- **The rows cannot decide:** how the group's tokens would be classified, and whether anyone would buy them.
- **Next steps:** (1) a legal opinion or regulator answer on issuance outside an authorised firm [R29-G01, R15-G07]; (2) the share of NFT volume that is wash trading [R15-G02]; (3) Meta's treatment of NFT ads confirmed by a browser read [R25-G04].


[↑ Back to top](#)

---

## 14. Bio-based materials and fashion

*Project component: ASRP.fashion, described as "fully-living biocompatible textiles" with an anti-thrombosis mechanism that the project marks NOT VERIFIED (`docs/PATHS_TO_MONEY_PRODUCTS.md`). Outcomes are recorded for six of the seven player rows: Renewcell bankrupt [R15-P08; R9-P08, SECONDARY], Bolt Threads loss-making with a going-concern warning [R15-P06, R15-V08], MycoWorks acquired by DFX Corp after closing its growing plant [R9-P07, R15-P07, R35-016], and LVMH, a buyer of such materials, profitable [R9-P09, R35-029]; only the Bain & Company / Altagamma row has none [R9-P10].*

### For

**F1. The end markets are vast and dominated by the materials this would replace.** Personal luxury goods are €364 billion [R9-026, THIRD-PARTY ESTIMATE]; fibre production was 132 million tonnes in 2024 [R9-031], 69% synthetic [R15-026, SECONDARY]. Medical textiles are estimated at $48.04 billion by 2030 [R9-034, THIRD-PARTY ESTIMATE].

**F2. One maker kept its technology after closing production, which is close to the project's stated licensing channel.** MycoWorks closed its growing plant but kept its tanning technology [R15-V10, SECONDARY] and was then acquired by DFX Corp [R35-016]; no row shows licensing revenue for any bio-material maker; the project's channel is pilot collections with designers and licensing (project's claim).

**F3. Research support exists in the group's jurisdictions.** The UK research tax credit is 20% [R29-040]; Kazakhstan's Science Fund lists biotechnology [R29-034]. Innovate UK's Engineering Biology fund offers up to £6 million to collaborations led by a UK-registered business and closes on 3 February 2027 [R30-102].

### Against

**A1. Two of the three material makers with recorded outcomes failed, and the third was acquired after closing its plant.** Renewcell filed for bankruptcy after failing to secure financing [R15-P08, R15-V09, SECONDARY]; Bolt Threads warns of going-concern doubt [R15-V08] with an accumulated deficit of $472.3 million [R15-020] and cash of $1.0 million [R15-021]; MycoWorks closed its plant citing cost of capital [R15-V10, SECONDARY].

**A2. No price, buyer or test exists for a living textile.** The registers hold no source that prices such a material or names a buyer, and the project's mechanism is its own and unverified.

**A3. Claim rules are tightening and sector data is thin.** EU rules against misleading environmental claims apply from 27 September 2026 [R26-022]; funding and status of most bio-material firms are unknown [R15-G12, R9-G14].

### Rebuttals

**For, answering A1.** The failures were capital-heavy plants [R15-V10, SECONDARY]; a licensing route avoids that cost, and failures are easier to document than quiet survivals.

**Against, answering F2.** The licensing survivor still has to sell a tested material; the group has neither a test nor a licensee in the registers.

### Reading

- **Holds up on the for side:** the end markets are vast and dominated by materials this would replace [R9-026, THIRD-PARTY ESTIMATE; R9-031]; one maker kept its technology after closing production and was then acquired [R15-V10, SECONDARY; R35-016], which is close to the project's stated licensing channel, though no row shows licensing revenue.
- **Holds up on the against side:** sector failures are tied to capital and price [R15-V08, R15-V09, SECONDARY]; the registers hold no evidence for the product itself.
- **The rows cannot decide:** whether the material exists in a testable form.
- **Next steps:** (1) an independent wear-and-wash test of the material (not in the registers); (2) one designer's sampling agreement; (3) sector funding by year [R15-G11, R9-G12].


[↑ Back to top](#)

---

## 15. E-commerce and crowdfunding

*Project components: the planned ASRPshop store and an Inspira-X crowdfunding campaign. The project models a base year-1 store at $190,800 [C16] and a campaign goal of $50–250K [C07] (`docs/VALUATION.md`, models). Outcomes are recorded for about half of the player rows: Oura, Shopify, Etsy, Kaspi and Amazon's marketplace profitable [R9-P15, R9-P13, R9-P14, R21-P05, R21-P07], Paddle loss-making [R25-P05] and Indiegogo acquired by Gamefound [R9-P12, SECONDARY].*

### For

**F1. Comparable wellness and sleep devices raised at or above the project's goal.** Oura raised $650,000 [R9-055], 2.60 times the top of the goal [D60]; Neuroon $438,574 [R12-039]; Sleep Shepherd Blue a campaign total of $675,184 from 3,233 backers [R28-045] (a later pledge-manager header prints 864 089 $); Hapbee's campaign 421 401,00 $ from 938 backers [R28-043] (551 576 $ with the pledge manager); Somnee 676.93% of its goal [R28-046]. Kickstarter says design and technology had its biggest year in 2025 [R12-V11]. The Muse brain-sensing headband campaign shows 287 677 $ total funded by 1568 backers [R28-044]. These campaigns were found because they succeeded; no distribution of raises could be read [R12-G04].

**F2. Online selling is growing in all three jurisdictions.** E-commerce was 14,3% of Kazakhstan's retail in 2025 [R21-043], on a series that counts marketplace sales from 2022, with retail e-commerce volume of 3 768 821,8 million tenge in 2025 against 1 963 493,2 million in 2022 [R21-042, R21-036], and its main marketplace claims более 14 миллионов пользователей [R21-027]; US e-commerce was 17.9% of retail [R9-048]; online spending in Great Britain grew 8.9% [R30-008]. A Shopify plan costs €19/mo [R9-058]. Shopify's operating result turned from -1418 to 1468 USD million between 2023 and 2025 [R20-878, R20-876].

**F3. Fees and a UK equity route are known.** Kickstarter charges 5% [R21-023] plus 3% + $0.30 per pledge [R21-024]; the base goal nets $47,500 to $237,500 after the 5% platform fee alone [S08], and 92.0% of pledges remain after the platform and payment-processing fees [D88], before the per-pledge charge, production and fulfilment. Crowdcube accepts UK limited companies [R29-047].

### Against

**A1. The store model sits far above a typical seller.** It is 89.7 times average sales per Etsy seller [D59]; in Kazakhstan, 99,8% of marketplace sales come from large enterprises [R30-023]; Etsy spends 31.7% of revenue on marketing [R25-088].

**A2. Delivery and claim risks are high.** Over 75% of funded projects delivered late [R9-056, PUBLIC BUT OLD] and 37% went over budget [R12-041, PUBLIC BUT OLD]; Neuroon took about two years to deliver [R12-040]; the FTC acted against a creator who delivered nothing [R12-043, R12-V12]. Kickstarter bans disease claims [R9-053] and heavily regulated projects [R25-071]; Indiegogo bans class III devices and miracle cures [R31-025]. A Russian campaign raised 750 of 1 968 912 roubles and was cancelled [R28-047].

**A3. The project's benchmark is unconfirmed.** The median-raise claim could not be checked [R9-G02, R12-G04]; Kickstarter success rates by category were unreadable [R12-G01]; Crowdcube generally looks for raises of £200,000 or more [R29-049].

### Rebuttals

**For, answering A1.** The Etsy average includes millions of hobby sellers [R9-047]; the relevant base is campaigns for working devices [R9-055, R28-045], which exceeded the goal.

**Against, answering F1.** All five campaigns had a working product, and they are the campaigns that were found; failed campaigns are under-recorded, as the cancelled Russian campaign shows [R28-047].

### Reading

- **Holds up on the for side:** comparable campaigns reached the goal range [R9-055, R28-045, R28-043]; online selling is growing in all three jurisdictions [R21-043, R9-048, R30-008]; fees are known [R21-023, R21-024].
- **Holds up on the against side:** the store model is far above a typical seller [D59]; claim and delivery rules bind [R9-053; R9-056 and R12-041, both PUBLIC BUT OLD].
- **The rows cannot decide:** whether Inspira-X is a working product with an audience.
- **Next steps:** (1) Kickstarter's success distribution for technology projects [R12-G01, R9-G03]; (2) current delivery-failure rates [R12-G03]; (3) a working prototype and a pre-launch audience count (not in the registers).


[↑ Back to top](#)

---

## 16. Premium chocolate and cocoa

*Project component: a 19-channel chocolate bar, 80 g, at 54 USD [C08]; the project states bars sold at €50 (`docs/VALUATION.md`, NOT VERIFIED there) and that cocoa rose about 90% after its article [C06] (unconfirmed). Outcomes are recorded for about half of the player rows; those read from accounts are Lindt & Sprüngli [R12-P22], Hershey [R20-P26] and Mondelez [R20-P27], all profitable, while for Ferrero a consolidated turnover of €19.3 billion for the year to August 2025 was read but no profit figure [R4-P30, UNKNOWN; R32-089].*

### For

**F1. Premium positioning is growing value.** Lindt & Sprüngli grew organically +12.4% [R4-107] and says it outgrew the market [R12-V20, SECONDARY]. Two agencies size premium chocolate at USD 32.9 billion [R4-110, THIRD-PARTY ESTIMATE] and USD 25.91 billion [R4-113, THIRD-PARTY ESTIMATE]. Through the cocoa price peak, Tootsie Roll kept operating income at 101.828, 100.505 and 100.939 USD million in 2023, 2024 and 2025 on revenue of 769.365 and 732.524 USD million in the first and last of those years [R20-973, R20-972, R20-971, R20-961, R20-959].

**F2. The project's price sits inside the range of top-end bars, though none carries the same claim.** To'ak lists a 50 g bar at $55.00 [R4-108] and a reserve edition at $240.00 [R17-114]; the project's price per 100 g is 0.61 times To'ak's [S09].

**F3. Input costs have eased from the peak, and channels exist.** The cocoa price fell 69.9% from its peak to March 2026 [D25]; ICCO estimates a surplus [R12-036] and expects recovery [R12-V22]. Kazakhstan's marketplace charges 7,3% on chocolate bars [R21-016].

### Against

**A1. Cocoa cost remains volatile and above its old level.** The price stood at 5.34 per kg in November 2026 [R4-097], 54.3% above August 2023 [D24]; Lindt's growth came from price rises of 19.0% with volume down -6.6% [R12-030, R12-031]; the 2025/26 balance is unknown [R12-G15].

**A2. Any effect claim is a regulated health claim.** In the UK only authorised health claims may be made [R31-056]; the project's cocoa-price claim is unconfirmed [C06, R4-G01].

**A3. The local market is concentrated.** In Kazakhstan the two largest confectioners hold около 70% [R23-060, THIRD-PARTY ESTIMATE]; no product with the same claim was found [R12-G17].

### Rebuttals

**For, answering A1.** A bar priced at the top of the market [S09] carries cocoa cost better than mass products, as Lindt's price-led growth shows [R12-030].

**Against, answering F2.** To'ak sells provenance; the project's bar sells an effect claim it cannot lawfully state without authorisation [R31-056].

### Reading

- **Holds up on the for side:** premium pricing power [R4-107, R12-030]; a price below the top of the market's range [S09]; easing input costs [D25].
- **Holds up on the against side:** cocoa volatility [D24]; strict claim rules [R31-056].
- **The rows cannot decide:** the unit economics of the bar at current cocoa prices, and repeat demand.
- **Next steps:** (1) the bar's unit cost and repeat-purchase rate (not in the registers); (2) the 2025/26 cocoa balance [R12-G15]; (3) whether any comparable claimed product exists [R12-G17].

<!-- nav-footer:start -->

---

**Related:** [Market analysis hub](../MARKET_ANALYSIS.md) · [Folder map](README.md) · [Sixteen findings](FINDINGS.md) · [Beyond market size](BEYOND_MARKET_SIZE.md) · [Methodology](MARKET_METHODOLOGY.md) · [Direction debates](DIRECTION_DEBATES.md) · [Product segments](PRODUCT_SEGMENTS.md) · [Valuation reconciliation](VALUATION_RECONCILIATION.md) · [Data registers](data/README.md)

[↑ Back to top](#)

**Last updated:** 2026-12-30 · [EN](DIRECTION_DEBATES.md) · [RU](DIRECTION_DEBATES.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- nav-footer:end -->
