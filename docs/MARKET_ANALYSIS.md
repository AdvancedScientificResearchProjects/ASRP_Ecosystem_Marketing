**English | [Русский](MARKET_ANALYSIS.ru.md)**

[← ASRP Ecosystem](../README.md) · [Documentation index](README.md)

<div align="center">

# ASRP Ecosystem — Market Analysis

</div>

> Every figure on this page and the pages behind it was collected from an external source on 2026-12-07 or 2026-12-08 (the date is in each row) and is stored with its URL, locator and verbatim quote in [`market/data/MARKET_SOURCE_CACHE.csv`](market/data/MARKET_SOURCE_CACHE.csv). Ids in square brackets point to register rows. Figures stated elsewhere in this repository are the project's claims; here they appear only as claims that were checked. Facts and scenarios are kept apart: anything headed *scenario* or *implications* is judgement.

---

## What this analysis covers

ASRP is a hub of an ecosystem, so it has many markets, not one. The analysis takes every vertical named in [Target markets](TARGET_MARKETS.md) and every direction of the ecosystem named in the [README](../README.md) and the [ecosystem map](ECOSYSTEM.md). Verticals that the repository lumps together were split wherever the parts have different buyers and different sources (for example "pharma, supplements and probiotics" became three markets), which gives thirty markets in two groups.

- **[Target verticals](market/VERTICALS.md)** — the fourteen markets ASRP wants to sell its growth-modulation technology or nutrition products into.
- **[Ecosystem directions](market/ECOSYSTEM_DIRECTIONS.md)** — the sixteen markets that ASRP's own products and channels sit in: education, science publishing, media, deep-tech research tracks, consciousness technology, commerce.
- **[Claim checks and scenarios](market/CLAIM_CHECKS_AND_SCENARIOS.md)** — repository claims set against sourced figures, the scenario arithmetic, the current state of every company TARGET_MARKETS names.
- **Opposing views** — for every market the section pages carry a table of sourced positions for and against, from [`MARKET_VIEWS.csv`](market/data/MARKET_VIEWS.csv). They are other parties' positions, quoted; this analysis does not adjudicate them in the facts.
- **[Methodology](market/MARKET_METHODOLOGY.md)** — the evidence rule, the status vocabulary, what must not be compared.

### How depth was allocated

Depth follows two criteria: how close a market is to something ASRP states it already sells or plans to launch next, and how much primary data is public. *Core* markets carry company filings, regulatory routes and, where they exist, two independent size estimates. *Context* markets (pharma as a whole, vertical farming, mushrooms, yeast, aquaculture, AI, the art market, premium chocolate) carry the frame only: they are either too large for ASRP's entry point to matter against the total, or already analysed in depth elsewhere (the art market in the ASRP.art repository), or peripheral to a single small product. The work ran in two rounds. The first built the registers; the second went back to every market for what was missing — primary filings behind press-relayed figures, regulatory and eligibility rules, price comparables, the Russian-language market, and positions that disagree with each other.

### The register in numbers

<!-- gen:counts -->
| Status | Rows |
|---|---|
| VERIFIED | 2001 |
| SECONDARY | 235 |
| THIRD-PARTY ESTIMATE | 193 |
| PUBLIC BUT OLD | 15 |
| NOT DISCLOSED | 7 |
| **Total figures** | **2451** |
| Key players | 418 |
| Gaps and unconfirmed claims | 368 |
| Opposing views (optimistic / mixed / sceptical: 63 / 29 / 80) | 172 |
| Derived rows (script) | 83 |
<!-- /gen -->

Every row marked VERIFIED, in both rounds, was re-opened by an independent verifier that tried to refute it, and so was every opposing view; the verdicts are in [`MARKET_VERIFICATION_LOG.csv`](market/data/MARKET_VERIFICATION_LOG.csv). No wrong number or magnitude was found in either round. Rows read from a mirror, an aggregator or a relayed agency figure were downgraded, one figure row with an unclear period and one view whose quote was not in the source were removed, and about a hundred rows had a field (scope, period, source URL, locator, basis) corrected. Rows still marked SECONDARY, with what was tried to confirm each, are listed in [`MARKET_SECONDARY_RECHECK.csv`](market/data/MARKET_SECONDARY_RECHECK.csv).

![Evidence coverage by market](assets/market/market-evidence-coverage.en.svg)

---

## Target verticals at a glance

The anchor figure is the single best-sourced number that frames the market. It is not always a market size: where no defensible size exists the anchor is a leader's segment revenue, a funding flow or a production volume, and the column next to it says which.

<!-- gen:summary_vertical -->
| Market | Depth | Anchor figure (as printed) | What it measures | Status | V / S / T / other | Gaps |
|---|---|---|---|---|---|---|
| [Cultured meat and cell-based nutrition](market/VERTICALS.md#cultured-meat-and-cell-based-nutrition) | core | $73.9 million (2025) `R1-001` | investment flow: GFI / global cultivated meat sector | **VERIFIED** | 52 / 5 / 10 / 0 | 17 |
| [Agri-holdings: seeds, crop protection, biostimulants](market/VERTICALS.md#agri-holdings-seeds-crop-protection-biostimulants) | core | $28.4 billion (FY2025) `R1-016` | company revenue: Syngenta Group | **VERIFIED** | 34 / 4 / 17 / 1 | 10 |
| [Vertical farming](market/VERTICALS.md#vertical-farming) | context | USD 6.27 billion (2025) `R10-022` | market size estimate: Mordor Intelligence / global vertical farming market | **THIRD-PARTY ESTIMATE** | 8 / 11 / 4 / 0 | 5 |
| [Mushrooms and mycoprotein](market/VERTICALS.md#mushrooms-and-mycoprotein) | context | $922 million (2025-2026 season) `R1-026` | market size estimate: USDA NASS / US mushroom crop | **VERIFIED** | 20 / 2 / 3 / 0 | 8 |
| [Bioreactors: spirulina, chlorella, microalgae](market/VERTICALS.md#bioreactors-spirulina-chlorella-microalgae) | core | approximately 64 000 tonnes (2020) `R2-007` | production: FAO / world microalgae cultivation | **VERIFIED** | 42 / 6 / 9 / 1 | 13 |
| [Pharma and bioprocess](market/VERTICALS.md#pharma-and-bioprocess) | context | $2.6Tn (by 2030 (forecast)) `R3-001` | forecast: IQVIA Institute / global medicines | **VERIFIED** | 24 / 2 / 6 / 0 | 5 |
| [Dietary supplements and nutrition ingredients](market/VERTICALS.md#dietary-supplements-and-nutrition-ingredients) | core | USD 209.5 billion (2025) `R3-010` | market size estimate: Grand View Research / global dietary supplements | **THIRD-PARTY ESTIMATE** | 145 / 8 / 6 / 0 | 15 |
| [Probiotics](market/VERTICALS.md#probiotics) | core | USD 76.59 billion (2025) `R3-020` | market size estimate: MarketsandMarkets / global probiotics | **THIRD-PARTY ESTIMATE** | 87 / 9 / 2 / 1 | 14 |
| [Neurotechnology, BCI and biohybrid compute](market/VERTICALS.md#neurotechnology-bci-and-biohybrid-compute) | core | $7.3 billion (2020) `R5-001` | investment flow: UNESCO / global neurotechnology sector | **VERIFIED** | 77 / 9 / 10 / 3 | 18 |
| [Gut-health functional beverages](market/VERTICALS.md#gut-health-functional-beverages) | core | USD 4.8 billion (2025) `R3-036` | market size estimate: Grand View Research / global kombucha | **THIRD-PARTY ESTIMATE** | 27 / 11 / 5 / 0 | 7 |
| [Defense R&D funding](market/VERTICALS.md#defense-rd-funding) | core | $143.7 billion (FY2025) `R6-001` | budget: US DoD (all components) | **VERIFIED** | 91 / 9 / 0 / 0 | 16 |
| [Wound care (military and civilian)](market/VERTICALS.md#wound-care-military-and-civilian) | core | 1,793 (FY2025 (year ended 31…) `R6-008` | segment revenue: Smith+Nephew plc | **VERIFIED** | 73 / 5 / 6 / 0 | 10 |
| [Sports nutrition](market/VERTICALS.md#sports-nutrition) | core | USD 71.6 billion (2025) `R4-015` | market size estimate: Grand View Research | **THIRD-PARTY ESTIMATE** | 33 / 3 / 9 / 0 | 12 |
| [Personalised nutrition](market/VERTICALS.md#personalised-nutrition) | core | USD 16.32 billion (2025) `R4-032` | market size estimate: Mordor Intelligence | **THIRD-PARTY ESTIMATE** | 37 / 8 / 7 / 0 | 12 |
<!-- /gen -->

## Ecosystem directions at a glance

<!-- gen:summary_ecosystem -->
| Market | Depth | Anchor figure (as printed) | What it measures | Status | V / S / T / other | Gaps |
|---|---|---|---|---|---|---|
| [Online education](market/ECOSYSTEM_DIRECTIONS.md#online-education) | core | $757.5 million (FY2025) `R7-023` | company revenue: Coursera, Inc. | **VERIFIED** | 194 / 22 / 14 / 3 | 19 |
| [Scholarly publishing](market/ECOSYSTEM_DIRECTIONS.md#scholarly-publishing) | core | Scientific, Technical & Medical 2,624 2,714 (FY2025) `R7-047` | segment revenue: RELX / Elsevier (STM segment) | **VERIFIED** | 55 / 26 / 0 / 0 | 11 |
| [Digital media and advertising](market/ECOSYSTEM_DIRECTIONS.md#digital-media-and-advertising) | core | $294.6 billion (2025 calendar) `R7-007` | market size estimate: IAB / PwC US internet advertising | **VERIFIED** | 66 / 4 / 5 / 1 | 11 |
| [Forecasting and prediction markets](market/ECOSYSTEM_DIRECTIONS.md#forecasting-and-prediction-markets) | core | exceeded $40 billion (CY2025) `R6-029` | GMV / traded volume: Kalshi + Polymarket (combined) | **THIRD-PARTY ESTIMATE** | 36 / 2 / 3 / 0 | 10 |
| [Blood plasma products and haemostasis](market/ECOSYSTEM_DIRECTIONS.md#blood-plasma-products-and-haemostasis) | core | $11.4 billion (fiscal year ended 202…) `R2-041` | segment revenue: CSL Limited - CSL Behring | **VERIFIED** | 25 / 0 / 5 / 1 | 11 |
| [Yeast and industrial fermentation](market/ECOSYSTEM_DIRECTIONS.md#yeast-and-industrial-fermentation) | context | USD 5.83 billion (2025) `R2-028` | market size estimate: Mordor Intelligence | **THIRD-PARTY ESTIMATE** | 18 / 3 / 4 / 0 | 10 |
| [Aquaculture and caviar](market/ECOSYSTEM_DIRECTIONS.md#aquaculture-and-caviar) | context | USD 313 billion (2022) `R2-031` | GMV / traded volume: FAO SOFIA 2024 | **VERIFIED** | 38 / 4 / 6 / 0 | 12 |
| [Artificial intelligence](market/ECOSYSTEM_DIRECTIONS.md#artificial-intelligence) | context | $344.7 billion (2025) `R5-046` | investment flow: Stanford HAI AI Index 2026 | **VERIFIED** | 49 / 2 / 13 / 0 | 11 |
| [Art market](market/ECOSYSTEM_DIRECTIONS.md#art-market) | context | $59.6 billion (calendar 2025) `R8-001` | market size estimate: Art Basel & UBS / Arts Economics - global art and a… | **VERIFIED** | 34 / 0 / 0 / 0 | 8 |
| [Sleep economy and lucid dreaming](market/ECOSYSTEM_DIRECTIONS.md#sleep-economy-and-lucid-dreaming) | core | $120.3 billion (2025) `R8-034` | market size estimate: Global Wellness Institute (Monitor 2026) - see well… | **VERIFIED** | 109 / 55 / 6 / 3 | 16 |
| [Wellness economy, workplace wellness, neurofeedback](market/ECOSYSTEM_DIRECTIONS.md#wellness-economy-workplace-wellness-neurofeedback) | core | $7.5 trillion (2025) `R8-013` | market size estimate: Global Wellness Institute - Global Wellness Economy… | **VERIFIED** | 127 / 1 / 4 / 1 | 9 |
| [Wellness wearables and crystals](market/ECOSYSTEM_DIRECTIONS.md#wellness-wearables-and-crystals) | core | 2,357,000 (fiscal year ended 202…) `R5-027` | segment revenue: Garmin Ltd. | **VERIFIED** | 162 / 3 / 10 / 2 | 17 |
| [NFTs, tokenised assets and token issuance](market/ECOSYSTEM_DIRECTIONS.md#nfts-tokenised-assets-and-token-issuance) | core | about $5.63 billion (2025) `R9-005` | GMV / traded volume: CryptoSlam / global NFT market | **SECONDARY** | 138 / 13 / 8 / 1 | 19 |
| [Bio-based materials and fashion](market/ECOSYSTEM_DIRECTIONS.md#bio-based-materials-and-fashion) | core | €364 billion (2024) `R9-026` | market size estimate: Bain & Company / Altagamma | **THIRD-PARTY ESTIMATE** | 15 / 4 / 8 / 0 | 11 |
| [E-commerce and crowdfunding](market/ECOSYSTEM_DIRECTIONS.md#e-commerce-and-crowdfunding) | core | $378.4 billion (FY2025) `R9-039` | GMV / traded volume: Shopify Inc. | **VERIFIED** | 96 / 2 / 0 / 4 | 16 |
| [Premium chocolate and cocoa](market/ECOSYSTEM_DIRECTIONS.md#premium-chocolate-and-cocoa) | context | USD 32.9 billion (2025) `R4-110` | market size estimate: Grand View Research | **THIRD-PARTY ESTIMATE** | 89 / 2 / 13 / 0 | 11 |
<!-- /gen -->

---

## What the sources show — sixteen findings

**1. The cultivated-meat window has narrowed.** Private investment in the sector fell to $73.9 million in 2025 [R1-001] from $139 million a year earlier [R1-002]. Seven companies had regulatory clearance to sell by April 2026 [R1-007], but only three had sustained sales in 2025 [R1-008], and seven US states restrict sales [R1-009]. The cost ASRP's pitch targets, culture medium, is still the largest operating cost according to GFI, which also reports that it has fallen by over 99 percent in a decade [R1-011]; in CE Delft's model on 2021 prices the medium was the vast majority of production cost, about 80 percent of it recombinant proteins [R10-046, R17-029]. A further cut would still be worth money, but ASRP would be competing to reduce a cost that others have already cut sharply.

**2. Several named targets are no longer what TARGET_MARKETS says.** Mycorena went bankrupt and was bought by Naplasol [R1-G10]; AlgaTech has been owned by Solabia since 2019 [R2-G25]; Chr. Hansen merged into Novonesis [R3-P01]; Cyanotech is going private [R2-P01]; Corteva is splitting into two companies [R1-P11]; AeroFarms went through Chapter 11 [R1-P14]. The list of all thirty-odd companies with their sourced state is on the [claim checks page](market/CLAIM_CHECKS_AND_SCENARIOS.md).

**3. "Market size" from research agencies is a range, sometimes a wide one.** Two agencies differ by 2.15 x on sports nutrition [D17], by 1.87 x on sleep aids [D49] and by 8.54 x on scar treatment [D14]. Where the spread is that large the definitions differ and neither number is used as a TAM.

**4. The art market is a tenth of what the repository states.** Art Basel & UBS put 2025 global sales at $59.6 billion [R8-001]; `docs/PATHS_TO_MONEY_PRODUCTS.md` says about $600 B [C01], a 10.1 x overstatement [D44].

**5. The NFT market is about half of the repository's "now" figure.** Two trackers put 2025 NFT volume at about $5.63 billion [R9-005] and $5.5 billion annualised [R9-011], against the repository's "now ~$10B" [C04], about 1.8 times as much [D54]; the 2025 figure is 76.2 % below the 2022 figure of the same series [D53]. The repository's figure lies between the two trackers' 2024 figures, $8.83 billion and $13.7 billion [R9-004, R9-010], so it describes 2024, not 2025. All these figures are press-relayed (SECONDARY), and they are traded volume, not marketplace revenue.

**6. No method-publishing source supports a $400–600B sleep economy.** The Global Wellness Institute measures a "senses, spaces, and sleep" segment of $120.3 billion [R8-034]; agency estimates for sleep aids are $49.1 billion [R8-037] and $91.76 billion [R8-040]. A $585 billion figure [R8-035] exists only second-hand. The repository's range [C02] is unconfirmed.

**7. Cocoa did rise sharply after August 2023 — and the sources give the reason.** The World Bank monthly price was up 21.7 % by December 2023 [D21] and 182 % by April 2024 [D22], then fell 69.9 % from the January 2025 peak to March 2026 [D25]. The World Bank attributes the surge to lower production in Côte d'Ivoire after heavy rains [R4-098]; no source connects it to the article the repository cites [R4-G01].

**8. Wound care has large incumbents, and one product class is in a US payment shock.** Smith+Nephew's Advanced Wound Management made $1,793 million [R6-008] and Solventum's Advanced Wound Care $1,883 million [R6-013] (company segments, not a market total). Medicare spent over $10 billion on skin substitutes in 2024 [R6-023] and has moved to a flat rate of $127.14 per cm² for 2026 [R6-025]; two makers of skin substitutes guide to 2026 revenue 31.6 % [D33] and 16.5 % [D34] below 2025. Outside that product class, Mölnlycke's wound care grew 6 % [R11-025] and Solventum's advanced wound care 2.6 % [R6-013] in 2025.

**9. A new journal enters a field where most open-access journals charge nothing.** 62.4 % of journals in the Directory of Open Access Journals (DOAJ) charge no publication fee [D39]; in a dataset of fees reported by mostly European institutions, the average fee paid was 2,108 EUR [D40]. No row relates fee level to a journal's age or indexing. Entry routes exist on published criteria: Web of Science evaluates new journals on 24 quality criteria, without guaranteeing entry [R14-035, R14-V07]; DOAJ requires at least five research articles a year [R14-036]; Scopus sets formal criteria [R7-063].

**10. ASRP's stated prices are far above mass-market comparables and within the price range of niche ones; none is like-for-like.** The stated DAAT Crystal price [C09] is 8.77 x the Oura Ring 5 [D28], 2.33 x a Sens.ai neurofeedback headset [D66] and 0.86 x the 'from' price of a Healy Pro frequency device [D67]; one dealer lists large natural quartz specimens from $3,125 [R12-011]. The stated chocolate price per 100 g is 0.61 x To'ak's Signature bar and far above ordinary premium bars [S09]. No comparable with the same product claim was found for either [R12-G08, R12-G17]. The base year-1 store scenario [C16] is 89.7 x the average sales of an active Etsy seller [D59], an average over 5.6 million sellers [R9-047]: it shows how far the plan sits above a typical small seller, not whether it is reachable. Gaia, the closest listed company in consciousness media, earns about 110 USD per member per year [D37].

**11. US small-business research grants turn on who owns and controls the applicant.** SBIR/STTR awards run up to $335,937 for Phase I [R11-001] and $2,239,578 for Phase II [R11-002]; the awardee must be more than 50% owned and controlled by US citizens or permanent residents [R11-003] and have a place of business in the United States [R11-004]. The repository states that the group has a US company, a Kazakhstan company and a United Kingdom entity ([Legal entities](LEGAL_ENTITIES.md)); whether the US company meets the ownership condition is a fact about its owners that this analysis did not establish, so the route is conditional, not closed. The work must also be performed in the United States [R29-012]; the programme's own answer on a 50-50 joint venture with a foreign firm is that it "would not likely" qualify [R29-013]. Other US routes do not depend on ownership: DARPA's Defense Sciences Office accepts proposals from US and non-US sources until 27 August 2027 [R29-046], and the NIH treats foreign organisations like domestic ones for its general grants [R29-045]. The European Defence Fund lets entities from non-associated third countries take part only without receiving funding [R11-012]. No public source supports the repository's statement that DARPA proposal-portal access is "already active" [R6-G03].

**12. In the planned jurisdiction, licensed firms may not deal in utility tokens or NFTs, and no rule says how an issuer may proceed.** The AIFC rules on digital-asset activities say an authorised firm may not carry on an activity related to a utility token or non-fungible token, except custody [R15-009]; the AIFC defines an NFT as an Investment [R29-002]; its list of regulated activities does not name issuing, and no rule expressly permitting an unlicensed issuer was found [R29-003, R29-G01] — the rules are silent, which is not a permission. In the EU, unique NFTs fall outside MiCA, the EU crypto-asset regulation [R9-022], but NFTs that are part of a series or collection may fall within it [R15-007]; utility tokens for a service that already exists and offers under 1 million EUR over 12 months are exempt from its white-paper duties [R29-006, R29-007]. Promoting crypto-assets to UK consumers is lawful only through four routes set by the Financial Conduct Authority [R29-023].

**13. "Gut-healing" and "probiotic" are regulated words.** In the EU no health claim on probiotics is authorised [R13-013], and the Commission treats the word "probiotic" on a food as a health claim in itself [R13-014]. In the US a supplement that carries a disease claim is regulated as a drug [R13-003], and FDA warning letters have applied this to probiotic products marketed for ulcerative colitis and inflammatory bowel disease [R13-007]. Poppi, bought by PepsiCo for $1.95 billion in cash [R13-025], agreed to an $8.9 million settlement over its gut-health advertising according to press reports [R13-058].

**14. The nearest priced comparables for the crystal are frequency and neurofeedback devices, and enforcement in that category has followed specific claims.** A Sens.ai headset lists at $1,500 [R12-004] and a Healy Pro from $4,049 [R12-007]; the stated DAAT Crystal price [C09] is 2.33 x the first [D66] and 0.86 x the second [D67]. None is like-for-like, and no crystal sold for cognition with a published basis was found [R12-G08]. The FTC obtained $2 million from Lumosity [R12-045] and at least $4 million over the Quell wearable [R12-046] over claims it called deceptive; FDA warned WHOOP in 2025 over a blood-pressure feature and closed the matter after the product and labelling were changed [R12-V02]. FDA's 2026 general-wellness guidance, which is not binding, lists relaxation, stress management and mental acuity among general-wellness claims for low-risk products [R26-015, R26-013, R21-V01]; Oura warns in its own filing that regulators could reject its wellness positioning [R12-V08].

**15. The closest comparables with public accounts include both losses and profits, and the register records outcomes for few companies.** Outcomes are recorded for about one in eight rows of the players register; failures leave more public records than quiet survival, so these are not a sample of the field. Among the closest comparables: ZOE's revenue fell 48.5 % in a year [D63] with a loss of 20.0 million GBP [R13-050]; Quorn's maker ran an operating margin of -7.86 % [D69]; Bolt Threads' parent reports an accumulated deficit of $472.3 million [R15-020] and stopped developing its mycelium leather [R15-023]; Gaia grew revenue 11 % to $99.0 million and still lost $4.5 million [R7-036, R18-084]; of the vertical farms the press tallies, Plenty had raised $940 million+ [R10-029] and Bowery $938 million [R10-030] before failing (SECONDARY). On the other side, Oura's revenue was $907.9 million in fiscal 2025 [R12-014], up 123 % [D64], with membership at 17.5 % of revenue [D65] and net income of $60.8 million in the nine months to June 2026 [R12-019]; BioGaia, a probiotics specialist, earned a profit of SEK 332.8 million [R27-095]; Kerecis reached DKK 510 million of revenue and break-even before Coloplast agreed to buy it for up to $1.3 billion [R20-1308, R20-1307].

**16. The Russian-language market now has numbers.** AKAR puts 2025 advertising at 981.6 billion RUB [R14-001], of which internet services are 510.1 billion [R14-002], or 52.0 % [D71]. Smart Ranking, an agency, puts the top-100 EdTech companies' third-quarter 2026 revenue at 43,5 billion RUB [R14-010]. No market-wide current size was found for the esoteric and self-development course segment that the school sells into [R14-G02]; one platform figure, relayed by an agency news site, puts esoteric and astrology course turnover on GetCourse at 18.3 billion RUB in 2025, down from 21.6 billion in 2024 [R18-049, SECONDARY]. Russia's competition authority is reported to be banning advertising on Telegram and YouTube after a grace period to the end of 2026 [R26-032, SECONDARY], and VK's ad platform bars esotericism [R25-054].

---

## What the evidence supports in the project's favour, and which routes are open

The sixteen findings above record what the sources say against the repository's claims. This section records what the same registers show in the project's favour: demand that exists, funding and market routes open to the group's three entities, and comparable organisations that reached revenue, set beside the losses the same rows show. A "route" here means a published rule under which an entity like one of the group's can apply, raise money or sell; it says nothing about the chance of success. The group's entities — a Florida LLC, a Kazakhstan LLP and a United Kingdom entity that the repository says is being reinstated — are as stated in [Legal entities](LEGAL_ENTITIES.md), which is the project's own account.

**Demand that exists**

1. Large numbers of US adults already do what several ASRP directions address. In August 2021 to August 2023, 60.2 % of US adults used a dietary supplement in the past 30 days; 41.1 % used a wearable device for health in 2024, up from 30.2 % in 2020; 17.3 % used meditation in 2022, up from 7.5 % in 2002; and 15.4 % had trouble falling asleep on most days in 2024. These figures measure use, not willingness to buy an ASRP product. [R24-172, R24-189, R24-190, R24-021, R24-022, R24-161]

2. Sleep tracking and lucid dreaming are common experiences. In an online survey of 2,007 US adults commissioned by the American Academy of Sleep Medicine, 48 % said they have used a sleep-tracking device; a meta-analysis of 34 studies puts the share of people who have had at least one lucid dream at 55 %, and of 25 studies the share who have one monthly or more often at 23 %. [R24-152, R8-046, R8-047]

3. The Russian-language and Kazakhstan markets that the school and the store would sell into have measured activity. Russia's supplement market, measured from mandatory labelling data, was 279 billion RUB at retail in 2025; esoteric and astrology courses on one Russian course platform, GetCourse, turned over 18.3 billion RUB in 2025, down from 21.6 billion in 2024 (an agency news site relaying the platform's data; SECONDARY); and online sales rose from 3.6 % of Kazakhstan's retail trade in 2021 to 14.3 % in 2025. [R23-065, R18-049, R21-035, R21-043]

4. Public research money flows to the project's research themes, and competition for it is stiff. US National Institutes of Health (NIH) support rose between FY2021 and FY2025 for sleep research (493 to 614 USD million), the microbiome (864 to 1,095 USD million) and complementary and integrative health (551 to 696 USD million); the categories overlap. In FY2025, 13 % of competing NIH research project grant applications were funded. [R23-001, R23-005, R23-016, R23-020, R23-011, R23-015, R22-151]

**Routes that are open, by jurisdiction, with their conditions**

5. United States, small-business research grants (SBIR and STTR, the federal programmes that set aside research money for small firms): a Florida LLC meets the location test on its face, because the programme looks at the country, not the state. The conditions are that the firm be more than 50 % owned and controlled by US citizens or permanent residents, and that the work be performed in the United States; the programme says a 50-50 joint venture with a foreign firm "would not likely" qualify, and eligibility is certified only at the time of award. Award ceilings without a waiver are 335,937 USD for Phase I and 2,239,578 USD for Phase II, and the programmes are reauthorised to 30 September 2031. Whether the Florida LLC meets the ownership test is a fact about its owners that this analysis did not establish. [R29-011, R29-012, R29-013, R29-014, R29-044, R11-001, R11-002, R26-019]

6. United States, routes that do not depend on US ownership: DARPA's Defense Sciences Office accepts proposals from US and non-US sources on a rolling basis until 27 August 2027, subject to export-control, security and non-disclosure rules; the NIH treats applications from foreign organisations like domestic ones for its general (non-SBIR) grants, so the Kazakhstan or UK entity could apply directly, each funding notice setting its own eligibility. A joint Space Florida and UK Space Agency call funds partnerships of one Florida for-profit company and one UK for-profit company, but it is limited to space projects, has a total of 200,000 USD from Space Florida and 150,000 GBP from the UK Space Agency for up to two projects, requires two of three activities (operations, research, manufacturing) to be in Florida, and closes on 11 January 2027. [R29-046, R29-V01, R29-045, R29-036, R29-037, R29-038]

7. United Kingdom, grants and research programmes: Innovate UK funding needs a Companies House number of a fully registered UK business, so it depends on the UK entity's reinstatement; Innovate UK's usual open "Smart" grants are closed to new applications; minimal financial assistance is capped at 315,000 GBP per organisation over three financial years. The UK Defence Innovation programme (formerly DASA) says that in most cases there are no nationality restrictions. UK entities have access to calls across Horizon Europe, the EU research programme, under conditions similar to member states; equity from the EIC Fund is conditional on an amendment to the UK's association agreement, and whether UK companies can receive EIC Accelerator grants was not checked. [R29-017, R29-019, R29-018, R29-020, R29-V03, R29-021, R29-022, R29-G04]

8. United Kingdom, tax relief and equity: a trading UK company with qualifying research can claim a research and development expenditure credit at 20 %, and a loss-making small company whose research spending is at least 30 % of its total spending can claim a payable credit worth up to 14.5 % of the surrenderable loss, with restrictions on work done overseas. The Seed Enterprise Investment Scheme lets a company raise up to 250,000 GBP from investors with tax relief, but only if it has gross assets of no more than 350,000 GBP, fewer than 25 full-time employees and is not controlled by another company — a condition a subsidiary of the group would fail. Crowdcube accepts UK or Irish limited companies with an active Companies House number, requires a group to raise for its top company, charges a minimum fee of 4,995 GBP and generally looks for raises of 200,000 GBP or more. Promoting crypto-assets to UK consumers is lawful only through one of four routes set by the Financial Conduct Authority. [R29-040, R29-041, R29-016, R29-047, R29-048, R29-049, R29-023]

9. Kazakhstan, science and innovation grants: the Science Committee funds projects led by a Kazakhstan resident and carried out in Kazakhstan, and selected 27.7 % of applications in 2022-2025. The Science Fund's 2026-2028 competition offers up to 250 million KZT per project from a 9 billion KZT envelope for life sciences, biotechnology, ICT and education among other priorities, but requires an accredited scientific applicant, technology readiness level 6 or higher, cash co-financing of at least 45 % (30 % for a start-up created with a university or scientific organisation), and, for an existing company, three years of operation with average annual tax payments ("tax deductions" in the English text) of at least 5 million KZT; its 2026-2028 window closed on 10 January 2026. QazInnovations funds technology commercialisation with up to 20 million KZT (stage 1) and 80 million KZT (stage 2) and at least 10 % co-financing, for small businesses that have completed an incubation or acceleration programme and have a prototype; it signed 20 contracts from 990 stage-1 applications in 2024. The repository dates the Kazakhstan LLP to January 2024. [R22-113, R22-115, R22-119, R29-030, R29-031, R29-032, R29-033, R29-034, R29-035, R29-024, R29-025, R29-026]

10. Kazakhstan, technology-park status and digital assets: Astana Hub participant status, which carries tax benefits, is open to Kazakhstan-registered entities that earn at least 90 % of income from a list of priority activities that covers ICT only, so it could apply to software activities but not to the biotechnology, food or device lines. In the Astana International Financial Centre (AIFC), licensed firms may not carry on any activity related to a utility token or an NFT except custody, an NFT is defined as an Investment, and no rule expressly permitting an unlicensed issuer was found; the AIFC's FinTech Lab offers a time-limited test licence, but whether a token issuer qualifies is not stated. For sales into the EU, unique NFTs and utility tokens for an existing service fall outside the EU crypto-asset regulation's white-paper regime, and offers under 1 million EUR over 12 months are exempt from it. [R29-009, R29-010, R29-050, R29-004, R29-002, R29-003, R29-G01, R29-042, R29-005, R29-006, R29-007]

11. Claim wording that the rules leave open: FDA's 2026 general-wellness guidance, which is not binding, lists relaxation, stress management and mental acuity among general-wellness claims and says FDA does not intend to examine low-risk wellness products as devices; FDA closed its 2025 warning to WHOOP once the product and labelling were changed. US supplements may carry structure/function statements with a mandatory disclaimer, though conventional foods and drinks may make such claims only for effects from nutritive value. Web of Science evaluates new journals for its Emerging Sources Citation Index on 24 quality criteria, without guaranteeing entry. [R26-015, R26-013, R21-V01, R12-V02, R13-004, R13-005, R14-035, R14-V07]

**Comparable organisations that reached revenue, with what the same rows show about losses**

12. Non-profits closest to the project's research and education directions have run for years on mixed income, often with expenses above revenue (all figures from IRS Form 990 data as republished by ProPublica, not the filings themselves; SECONDARY). The Monroe Institute had program service revenue of 5,317,166 USD and total revenue of 5,975,703 USD against expenses of 5,650,201 USD in 2024, but expenses exceeded revenue in 2021, 2022 and 2023 (for example 4,221,775 USD revenue against 5,274,465 USD expenses in 2023). The Institute of Noetic Sciences' program service revenue fell from 2,975,165 USD in 2019 to 164,965 USD in 2024, when contributions of 2,143,733 USD made up about half of its 4,320,931 USD total revenue. The International Association for the Study of Dreams took in 294,512 USD in 2024 against expenses of 325,128 USD. [R29-097, R29-095, R29-098, R29-083, R29-086, R29-087, R29-090, R29-091, R29-094, R29-053, R29-073, R29-072, R29-071, R29-119, R29-122]

13. Paid consciousness and self-development media reached revenue at scale, not always profit. Gaia's revenue rose 11 % to 99.0 million USD in 2025 with 903,000 members, but it made a net loss of 4.5 million USD, and selling and operating costs took 82.7 % of revenue. A Mindvalley employee states yearly revenue of 150 million USD on a payment vendor's undated page (the company's claim, unaudited; SECONDARY), and the same page says refunds were cut from 17 % to 12 % of purchases. On the course platform Kajabi, the typical seller with at least one sale has earned 3,653 USD in total. [R7-036, R7-037, R18-084, R18-083, R29-135, R29-136, R18-058]

14. In consumer sleep and wellness hardware, a membership model has reached revenue and profit, and one personalised-nutrition model has shrunk. Oura's revenue was 907.9 million USD in fiscal 2025, up 123 %, with membership at 17.5 % of revenue and net income of 60.8 million USD in the nine months to June 2026; Oura's own filing warns that regulators could reject its wellness positioning. Eight Sleep says it has passed 500 million USD of cumulative sales of its smart mattress cover and raised 100 million USD (the company's claims). ZOE's revenue fell 48.5 % in the year to August 2025, with a loss after tax of 20.0 million GBP. [R12-014, D64, D65, R12-019, R12-V08, R29-133, R29-134, D63, R13-050]

15. Specialists with established revenue have been bought by larger companies, and the register also records closures. Kerecis reached DKK 510 million of revenue and break-even before Coloplast agreed to buy it for up to 1.3 billion USD; PepsiCo bought poppi for 1.95 billion USD in cash; Herbalife bought Bioniq's core business for 55 million USD plus contingent payments. Against these, Bayer closed the personalised-vitamin brand Care/of four years after buying it, and DayTwo shut after raising 85 million USD (both press reports; SECONDARY). Outcomes — profit, loss, sale or failure — are recorded for only about one in eight rows of the players register; failures leave filings and press coverage that quiet survivors do not, so the recorded outcomes are not a sample of the field. [R20-1308, R20-1307, R13-025, R4-044, R4-P16, R13-P11]

**What the project's structure gives it**

16. Holding entities in three jurisdictions lets the group meet the entity tests of routes in each one, and each route ties the funded work to its own country. The Florida LLC meets the SBIR location test and the Florida side of the Space Florida call; a Kazakhstan-registered entity meets Astana Hub's registration test (its activity test covers ICT only); a UK entity, once fully registered, can apply to Innovate UK and take part in Horizon Europe; and DARPA's office-wide call and the NIH's general grants accept foreign applicants directly. But SBIR work must be done in the United States, Kazakhstan science-grant projects must be carried out in Kazakhstan, and UK research tax credits restrict overseas spending, so the routes fund work in the country of the entity that applies; none of them was checked against the group's actual ownership or documents. [R29-012, R29-038, R29-009, R29-010, R29-017, R29-021, R29-046, R29-045, R29-044, R22-115, R29-040]

---

## Opposing views

The second round collected sourced positions that disagree about where each market is going — more of them sceptical than optimistic — from regulators, peer-reviewed reviews, company filings and industry bodies. Every market's section sets them side by side and the narrative's last fact paragraph summarises them. Three patterns recur. Where an industry body is optimistic, the sceptical side is usually a regulator or a systematic review (probiotics, supplements, personalised nutrition, lucid-dream induction). Where a company is optimistic, the sceptical side is often the same company's risk disclosure or accounts (plasma, caviar, bio-materials). And in several markets only one side was found; the section says so.

## Figures

All figures are generated by [`tools/gen_market_figures.py`](../tools/gen_market_figures.py) from the registers; the ids behind each one are in [`assets/market/figures_manifest.json`](assets/market/figures_manifest.json).

![Repository claims against sourced figures](assets/market/market-claim-checks.en.svg)

![Cocoa price, monthly](assets/market/market-cocoa-price.en.svg)

![NFT market by year](assets/market/market-nft-volume.en.svg)

![Where research agencies disagree](assets/market/market-estimate-spread.en.svg)

![Lucid-dreaming research output](assets/market/market-lucid-dream-research.en.svg)

![Scenarios](assets/market/market-scenarios.en.svg)

![One anchor figure per market](assets/market/market-anchor-figures.en.svg)

![Opposing views by market](assets/market/market-opposing-views.en.svg)

![One optimistic and one sceptical position for eight markets](assets/market/market-opposing-views-positions.en.svg)

![Regulatory and eligibility gates](assets/market/market-regulatory-gates.en.svg)

![What the closest comparables reported](assets/market/market-company-outcomes.en.svg)

![Russian-language market: advertising and EdTech](assets/market/market-russian-market.en.svg)

![Target companies: current state (1)](assets/market/market-target-companies-1.en.svg)

![Target companies: current state (2)](assets/market/market-target-companies-2.en.svg)

![Target companies: current state (3)](assets/market/market-target-companies-3.en.svg)

![Gaps by market and verification verdicts](assets/market/market-gaps-and-verification.en.svg)

Figures that belong to one market (cultivated meat, wound care, defence R&D, scholarly publishing, wearable prices) are shown in that market's section.

---

## Discrepancies with existing documents

Nothing in the existing pages was rewritten. The table lists where this analysis contradicts or fails to confirm them; the full list with sources is on the [claim checks page](market/CLAIM_CHECKS_AND_SCENARIOS.md).

<!-- gen:claim_checks -->
| id | Check | Result | Formula |
|---|---|---|---|
| D28 | DAAT Crystal stated price as a multiple of the Oura Ring 5 price | **8.77 x** | `C09 / R5-032` |
| D30 | Repository's '~$40 M / year per technology line' vs the whole documented AAWSAP funding | **1.82 x** | `C17 / (R6-005 + R6-006)` |
| D44 | Repository's art-market figure as a multiple of Art Basel & UBS global sales 2025 | **10.1 x** | `C01 / R8-001` |
| D50 | Repository's sleep-economy range vs the only method-publishing figure found (GWI segment) | **3.33 x** | `C02.lo / R8-034` |
| D54 | Repository's 'now ~$10B' NFT figure vs 2025 sales volume | **1.78 x** | `C04 / R9-005` |
| D59 | Repository's base store scenario as a multiple of average Etsy GMS per active seller | **89.7 x** | `C16 / (R9-043 * 1e6 / (R9-047 * 1e6))` |
| D60 | Oura's 2015 Kickstarter raise as a multiple of the upper end of the repository's base goal | **2.60 x** | `R9-055 / C07.hi` |
| D66 | DAAT Crystal stated price as a multiple of the Sens.ai headset price | **2.33 x** | `C09 / R12-004` |
| D67 | DAAT Crystal stated price as a multiple of the Healy Pro 'from' price | **0.86 x** | `C09 / R12-007` |
| D68 | Neuroon's Kickstarter raise as a multiple of the upper end of the repository's base goal | **1.75 x** | `R12-039 / C07.hi` |
| S09 | Stated chocolate price per 100 g vs To'ak Signature per 100 g | **0.61 x** | `(C08 / 80 * 100) / (R4-108 / 50 * 100)` |
<!-- /gen -->

Further points that are not arithmetic:

- **[Target markets](TARGET_MARKETS.md)**: UPSIDE Foods is described as "FDA-cleared"; the FDA completed a pre-market consultation, which is not a clearance [R1-G11]. Promyc is described as "rebranded after 2024 reorganisation"; it was a bankruptcy and an acquisition [R1-G10]. AlgaTech [R2-G25] and Chr. Hansen [R3-P01] are listed as independent companies. A drink marketed for ulcers or bowel disease would be making a drug claim; the regulator's general rule is recorded, the specific wording was not retrieved [R3-G15].
- **[Valuation](VALUATION.md)**: the "5/18 subjects dreamed the product" statement is attributed to an MIT/Harvard/Montreal essay that does not contain it [R8-G03]. The lucid-dreaming "5.6%/yr" figure [C05] exists: Pepe (2020) reports an annual growth rate of 5.60 for lucid-dreaming documents in Scopus from 1966 to 2019 [R8-049, SECONDARY; R8-G02]. It measures research output averaged over that period, not current interest or demand; PubMed records grew 10.7 % a year from 2010 to 2025, from very small counts [D51]. The crowdfunding benchmark could not be compared with platform statistics, which were not openable [R9-G02].
- **[Valuation data](valuation/data/banchenko_market.json)**: the "ASRP-reachable" percentages, applied to the file's own TAM range, imply 3,000,000 … 100,000,000 USD per year [S04] for sleep retail alone, while the revenue model in the same document puts media and affiliate at $10–50K in the base year [C14]. The two cannot both describe the same business.
- **[Paths to money: research](PATHS_TO_MONEY_RESEARCH.md)**: no public source was found for the "~$40 M / year" figure [C17]; the documented AAWSAP amounts total 22.0 USD million [D29], and they come from a third-party copy of a DIA document (SECONDARY).

---

## Scenarios (not facts)

A serviceable or obtainable market is computed only where the registers hold a sourced unit price and the missing quantity can be stated as an explicit assumption. The results are on the [claim checks and scenarios page](market/CLAIM_CHECKS_AND_SCENARIOS.md); assumptions are in [`MARKET_SCENARIO_ASSUMPTIONS.csv`](market/data/MARKET_SCENARIO_ASSUMPTIONS.csv).

- Subscription education at Gaia's revenue per member gives 54,817 … 219,269 … 1,096,346 USD per year for the assumed member counts [S02] [A02].
- Publication fees at the average paid fee give 21,080 … 105,398 … 421,592 EUR per year for the assumed article counts [S01] [A01] — an upper bound on price for a journal that is not indexed.
- Affiliate commission at the Amazon books rate gives 450 … 4,500 … 22,500 USD per year for the assumed driven sales [S03] [A03].
- For the B2B verticals (cultured meat, agri inputs, microalgae, probiotics, wound care and the rest) **SAM and SOM are not computable**: there is no price, no pilot and no independent validation of the technology to anchor them.

---

## Gaps

Gaps are listed per market on the two section pages and in [`MARKET_GAPS.csv`](market/data/MARKET_GAPS.csv). The ones that matter most:

- No primary size for cultivated-meat sales, the global seed and crop-protection market, haemostasis diagnostics, STM publishing, or the Kickstarter distribution by category. Vertical farming and world caviar volume now have agency or consultant estimates only.
- Official documents that exist but refuse automated requests: Corteva segments, US Census e-commerce, Kickstarter statistics, the NFT trackers' own pages, the DIA document behind the AAWSAP amounts — recorded as SECONDARY. Bayer, Abbott and PepsiCo were confirmed in primary sources in the second round.
- Nothing primary on crystals or "spiritual products": two agency estimates only, and no comparable price for the stated DAAT Crystal price.
- DARPA and Biological Technologies Office budget lines were not retrieved (the budget documents refuse automated requests); SBIR award limits and ownership rules were.
- Revenue of the closest private comparables (Mindvalley, ZOE, Oura, Calm, Headspace, Poppi, Olipop) is not disclosed or only press-reported.

---

## Assumptions made in this work

1. Thirty markets: broad verticals in TARGET_MARKETS were split by buyer and source; ecosystem directions were mapped to the nearest external market (for example ASRP.exchange and Kapusta.money to NFTs and tokenised assets, GFS to prediction markets and paid forecasting).
2. Registers live in `docs/market/data/`, mirroring `docs/valuation/data/`, not in a root `data/` folder as in the reference repository.
3. Section pages are generated from the registers so that the English and Russian tables cannot drift; only the narrative, this hub and the methodology are hand-written.
4. Source quotes are kept in the original language and are never translated.
5. A figure relayed by an official body from a research agency is THIRD-PARTY ESTIMATE, not VERIFIED; a company release read in a mirror copy is SECONDARY.
6. Independent verification covered rows marked VERIFIED and all opposing views; SECONDARY and THIRD-PARTY figure rows keep the researchers' reading.
7. Scenario volumes (members, articles, driven sales) are placeholders chosen to show scale; they are not forecasts and have no evidence behind them.
8. Existing documents were not edited apart from adding links to this analysis; contradictions are shown here.
9. Opposing views are other parties' positions. Which positions to record was the researchers' choice; the register does not claim to be a complete survey of opinion, and a market with one stance recorded means only one was found.
10. Figures on live pages (price lists, the tokenised-asset tracker, PubMed counts) drift; the row holds what the page showed on its retrieval date.
11. Two company accounts were scanned filings read by OCR (Marlow Foods, ZOE); the rows say so.
12. A site that refused automated requests was left alone; the figure stays SECONDARY or becomes a gap.
