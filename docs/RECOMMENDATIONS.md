**English | [Русский](RECOMMENDATIONS.ru.md)**

[ASRP ecosystem](../README.md) → [Memory and hubs](sections/REPOSITORIES.md) → **Agents Sweep — Repository Recommendations**

# Agents Sweep — Repository Recommendations

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="assets/sections/header-recommendations-mobile.en.svg"><img src="assets/sections/header-recommendations.en.svg" width="100%" alt="The columns group 14 recommendations by priority. Six rank high, five medium and three low."></picture>

*The columns group 14 recommendations by priority. Six rank high, five medium and three low.*

<picture><source media="(max-width: 600px)" srcset="assets/sections/facts-recommendations-mobile.en.svg"><img src="assets/sections/facts-recommendations.en.svg" width="100%" alt="In short. 17 archives: checked on 1 December; 14 pieces of advice: what to fix and why; 3 levels: from urgent to minor"></picture>

**On this page:** [Priority findings](#priority-findings) · [Money engine implementation status](#money-engine-implementation-status) · [What the sweep did NOT find](#what-the-sweep-did-not-find) · [Method](#method) · [Where next](#where-next)

<!-- section-nav:end -->

**What this page is.** The result of an agents-hierarchy sweep across every repository of the
ecosystem (17 local clones measured on 2026-12-01, see [Valuation → Repo map](VALUATION.md#measured-repository-by-repository-valuation)):
analysis corps walked each repository and produced improvement recommendations — what to fix, what
to build, and how each fix affects the valuation. Priorities: 🔴 high (blocks value), 🟡 medium
(raises value), 🟢 low (hygiene).

## Priority findings

<picture><source media="(max-width: 600px)" srcset="assets/sections/open-recommendations-mobile.en.svg"><img src="assets/sections/open-recommendations.en.svg" width="100%" alt="A robot shines a torch on boxes with ASRP&#x27;s archives. Four are full and one is still empty: places like that are what the AI agents were looking for. An AI agent is a program given one role, such as checking files."></picture>

*A robot shines a torch on boxes with ASRP's archives. Four are full and one is still empty: places like that are what the AI agents were looking for. An AI agent is a program given one role, such as checking files.*

**1.** **ASRP_Time_Machine** · Priority: 🔴 high

- *Finding:* Empty working folder — a declared direction with zero content
- *Recommendation:* Init the repository: README, concept one-pager, preregistration of the research plan
- *Valuation impact:* $0 → measurable asset; directions with content are investable, empty ones are not

**2.** **ASRP_Hiperbolic_Emitter_Generator** · Priority: 🔴 high

- *Finding:* Not a git repository: 101 files (3D models, photos, videos of devices) live unversioned
- *Recommendation:* `git init` + commit; move large media to Git LFS or releases
- *Valuation impact:* Device evidence becomes citable/verifiable → strengthens the DAAT/chocolate product story

**3.** **gfs-model (remote, private)** · Priority: 🔴 high

- *Finding:* The flagship forecasting system is invisible to this valuation because its code is private
- *Recommendation:* Publish a sanitized public docs page (architecture, method, sample outputs) — code can stay private
- *Valuation impact:* A public GFS page converts the "not measurable" line into a measured asset
- *Update, 29 December 2026:* Partly addressed: the public page [GFS](PRODUCT_GFS.md) describes the product and its stage; architecture, method and sample outputs are still to be published

**4.** **ASRP.shop / ASRP.market** · Priority: 🔴 high

- *Finding:* Store is planned but has no repository or product pages
- *Recommendation:* Create the storefront repo: product pages for DAAT Crystal ($3,500) and chocolate (€50), units-sold counter, order flow
- *Valuation impact:* Store is the year-1 sales channel of the model ($61K–$595K modelled scenarios, not revenue); without a repo it does not exist for investors
- *Update, 29 December 2026:* Partly addressed: [Goods and crowdfunding](GOODS_AND_CROWDFUNDING.md) describes the goods, prices and launch dates, and [Money wheel](MONEY_WHEEL.md) shows how a sale is paid; the storefront is still in development

**5.** **Hypercomplexs repo** · Priority: 🟡 medium

- *Finding:* 72 MB `corpus/` is extracted text of third-party PDFs mixed with 1,176 authored cards
- *Recommendation:* Move the corpus to a separate `corpus` release/archive with clear third-party attribution; keep cards as the authored core
- *Valuation impact:* Clean separation could re-rate the authored core upward (currently $106K)

**6.** **Arcanum12th course repo** · Priority: 🟡 medium

- *Finding:* 301 MB `knowledge/research/` third-party archives inside the platform repo
- *Recommendation:* Same: archive to releases/LFS with attribution; keep authored course text as the core
- *Valuation impact:* Same principle: authored core re-rating

**7.** **ASRP.media Newsroom** · Priority: 🟡 medium

- *Finding:* Single-commit draft workspace (180 files) — no history
- *Recommendation:* Commit drafts regularly; add an editorial calendar file
- *Valuation impact:* Editorial discipline raises the media lens from $2.3K toward the platform analogy

**8.** **asrp.science** · Priority: 🟡 medium

- *Finding:* <!-- claim:s-rec-science-no-board-issn -->No editorial-board page, no ISSN number published, indexing pending<!-- /claim:s-rec-science-no-board-issn -->
- *Recommendation:* Add editorial board + ISSN + DOAJ/OpenAIRE applications; publish the Crossref DOI prefix 10.66082 on the site
- *Valuation impact:* Each step re-rates the journal platform analogy ($50K → $80–100K per the valuation)

**9.** **ASRP_Crowdfunding_Research** · Priority: 🟡 medium

- *Finding:* Campaign plans exist but Inspira-X is not launched
- *Recommendation:* Ship the campaign: the research is done ($85K measured), the storefront is recommendation #4
- *Valuation impact:* Launch converts research into the modelled base line ($50–250K goal — a target, not income)
- *Update, 29 December 2026:* Launch dates are set: the DAAT crystal on 12 January 2027, Inspira-X on 13 April 2027; see [Goods and crowdfunding](GOODS_AND_CROWDFUNDING.md)

**10.** **ASRP_The_Hypercomplexs_Numbers_and_Hyperbolic_Fields** · Priority: 🟢 low

- *Finding:* Only 16 commits for a 4 GB corpus — no version history
- *Recommendation:* Commit incrementally (weekly snapshots); tag releases of the authored cards
- *Valuation impact:* Version history is what raises maturity from 0.5 → 0.7+ (measurable in dollars)

**11.** **All repos** · Priority: 🟢 low

- *Finding:* No unified top-level navigation between the 17 repositories
- *Recommendation:* One "ecosystem index" README page listing all repos with statuses (this hub is close — link the missing ones)
- *Valuation impact:* Investor onboarding time drops; nothing changes in dollars directly

**12.** **CI** · Priority: 🟢 low

- *Finding:* `tools/ci/verify.yml` exists but CI has not been observed running
- *Recommendation:* Enable the workflow on main; add the visual acceptance gate to CI
- *Valuation impact:* Prevents regressions like the mixed-style visuals incident

**13.** **ASRP_Investment_Due_Diligence_and_Deal_Analysis** · Priority: 🔴 high

- *Finding:* Strong asset (19 canonical cases, FINANCIAL_LEDGER.csv, 14 DD agents) but the recorded learning shows only 2.5/10 lesson tests applied between cases; 12 submitted / 0 awarded
- *Recommendation:* Enforce the repo's own NEXT_TIME_PLAYBOOK gates (calendar + second reviewer + pre-submission gate) before every new submission; keep the ledger as the calibration source for the [funding forecast](VALUATION.md#funding-participation-forecast--tenders-darpa-tesla-foundations)
- *Valuation impact:* Win-rate above 0/12 converts the forecast EV (~$372K/cycle) into real awards; every +5pp win rate ≈ +$100–150K EV

**14.** **ASRP_Legal_Entities_and_Contracts_Registry** · Priority: 🔴 high

- *Finding:* Local clone has diverged from origin/main (owner commits ahead); origin/main adds a bilingual legal-dossier portal (14 sections × 2 langs, 2,083 files) that the local measure missed
- *Recommendation:* Owner: reconcile local main with origin/main (merge/rebase); publish the portal build (GitHub Pages) — it is the single strongest due-diligence trust signal for the [funding forecast](VALUATION.md#funding-participation-forecast--tenders-darpa-tesla-foundations)
- *Valuation impact:* A public legal-dossier portal directly raises DD pass rates with Templeton/NSF/DARPA reviewers

## Money engine implementation status

The accepted direction is now an evidence-linked graph rather than the rejected flat poster:

- [Open official GitHub Pages WebGL app](https://advancedscientificresearchprojects.github.io/ASRP_Ecosystem_Marketing/) · [source files](assets/interactive/money-engine/index.html)
- [EN system SVG](assets/infographics/money-engine-v2.en.svg) · [financial-flow SVG](assets/infographics/money-engine-financial.en.svg) · [PNG](assets/infographics/money-engine-financial.en.png)
- [Machine-readable graph](valuation/data/money_engine_v2.json)
- [Financial edges](valuation/data/money_engine_financial_edges.json)
- [Gate 0 visual review](qa/gate0_visual_review.md)

The graph distinguishes verified repository evidence, owner-stated/not verified,
modelled potential, target, concept and unknown commission terms. It must not be
read as a realized-revenue statement.

## What the sweep did NOT find

- No broken links or missing image references in the markdown corpus (checked automatically).
- No invalid XML across all 34+ SVG assets; language twins present.
- No unexplained license files: proprietary with exceptions, consistent.

## Method

Sweep produced by the ASRP agents hierarchy: per-repository analysis corps walked the local clones
(sizes, git history, structure, content classes), the valuation corps priced each finding's impact,
and the review corps approved the list. The measurements behind every number live in
[docs/valuation/data/](valuation/data/manifest.json).

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Where next

You have seen what the agents advise. Next: the founder's task from which the money scheme was drawn. **[Founder's specification →](MONEY_ENGINE_TZ.md)**

<a href="MONEY_ENGINE_TZ.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/go-money-engine-tz-mobile.en.svg"><img src="assets/sections/go-money-engine-tz.en.svg" width="100%" alt="Founder&#x27;s specification"></picture></a>

**More behind this door**

<a href="WHERE_THINGS_ARE.md"><img src="assets/sections/mini-where-things-are.en.svg" width="148" alt="Every public repository"></a> <a href="../graph/README.md"><img src="assets/sections/mini-graph-readme.en.svg" width="148" alt="Interactive graph"></a> <a href="MEMORY_FACTS.md"><img src="assets/sections/mini-memory-facts.en.svg" width="148" alt="Figures and their sources"></a> <a href="OLD_README_LINKS.md"><img src="assets/sections/mini-old-readme-links.en.svg" width="148" alt="Old links"></a> <img src="assets/sections/here-recommendations.en.svg" width="148" alt="Repository review (you are here)"> <a href="MONEY_ENGINE_TZ.md"><img src="assets/sections/mini-money-engine-tz.en.svg" width="148" alt="Founder&#x27;s specification"></a> <a href="MAINTAINERS.md"><img src="assets/sections/mini-maintainers.en.svg" width="148" alt="For maintainers"></a> <a href="KNOWLEDGE_LAYER.md"><img src="assets/sections/mini-knowledge-layer.en.svg" width="148" alt="Open knowledge for AI"></a>

[Every public repository](WHERE_THINGS_ARE.md) · [Interactive graph](../graph/README.md) · [Figures and their sources](MEMORY_FACTS.md) · [Old links](OLD_README_LINKS.md) · **Repository review** · [Founder's specification](MONEY_ENGINE_TZ.md) · [For maintainers](MAINTAINERS.md) · [Open knowledge for AI](KNOWLEDGE_LAYER.md)

**Back to the door:** [Memory and hubs](sections/REPOSITORIES.md)

<a href="sections/REPOSITORIES.md"><picture><source media="(max-width: 600px)" srcset="assets/sections/gate-repos-mobile.en.svg"><img src="assets/sections/gate-repos.en.svg" width="100%" alt="Memory and hubs"></picture></a>

**All ten doors:** [About ASRP](sections/COMPANY.md) · [Research and patents](sections/RESEARCH.md) · [Media](sections/MEDIA_AND_JOURNAL.md) · [School](sections/SCHOOL.md) · [Consciousness economy](sections/GMS_AND_GFS.md) · [Art, devices, objects](sections/ART_AND_GOODS.md) · [How ASRP earns](sections/HOW_ASRP_EARNS.md) · [For partners and patrons](sections/PARTNERS_AND_PATRONS.md) · [Technology and AI](sections/TECHNOLOGY_AND_AI.md) · [Memory and hubs](sections/REPOSITORIES.md)

[Main page](../README.md) · [All pages](README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#agents-sweep--repository-recommendations) · [EN](RECOMMENDATIONS.md) · [RU](RECOMMENDATIONS.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
