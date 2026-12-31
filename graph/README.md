**English | [Русский](README.ru.md)**

[ASRP ecosystem](../README.md) → [Memory and hubs](../docs/sections/REPOSITORIES.md) → **Interactive Graph**

# ASRP Ecosystem — Interactive Graph

<!-- section-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

<picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/header-graph-readme-mobile.en.svg"><img src="../docs/assets/sections/header-graph-readme.en.svg" width="100%" alt="A circular drawing of the graph: all 147 nodes and 246 connections come from the graph&#x27;s data file, and each arc groups the nodes of one of 16 types. Light traces the five connections that lead into the Global Mental System (GMS) node. This is an archive as of Q2 2026: the drawing does not claim that these connections operate today."></picture>

*A circular drawing of the graph: all 147 nodes and 246 connections come from the graph's data file, and each arc groups the nodes of one of 16 types. Light traces the five connections that lead into the Global Mental System (GMS) node. This is an archive as of Q2 2026: the drawing does not claim that these connections operate today.*

<picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/facts-graph-readme-mobile.en.svg"><img src="../docs/assets/sections/facts-graph-readme.en.svg" width="100%" alt="In short. 147 knots: people, projects, papers; 246 links: what connects to what; In the browser: no sign-up (running); 2 languages: English and Russian (running)"></picture>

**On this page:** [What's inside](#whats-inside) · [Option 1 — Open the live deploy](#option-1--open-the-live-deploy) · [Option 2 — Run locally](#option-2--run-locally) · [Option 3 — Import into Kumu.io for a hosted, shareable map](#option-3--import-into-kumuio-for-a-hosted-shareable-map) · [Graph structure](#graph-structure) · [Updating the graph](#updating-the-graph) · [What this is good for](#what-this-is-good-for) · [Notes / open items](#notes--open-items) · [Support](#support) · [Where next](#where-next)

<!-- section-nav:end -->

> Statuses and figures on this page are as of 2026-Q2 unless a date is given, and are stated by the project; they have not been independently re-verified. The graph data describe Q2 2026; the current picture of how ASRP earns is the [Money wheel](../docs/MONEY_WHEEL.md).

> 🌐 **Live URL:** **<https://asrp-graph.surge.sh/preview.html>** — open on any device, no signup.
>
> 147 entities · 246 connections · bilingual EN ⇄ RU · 16 entity types · fcose label-aware layout · per-type emoji icons · type filter / search / PNG export.

> 💛 **Like the graph? Support the work behind it:** **<https://asrp.tech/en/patrons>** · **<https://asrp.tech/ru/patrons>**

## What's inside

```
asrp_kumu.json     — the graph data (Kumu blueprint format)
preview.html       — self-hosted interactive viewer (no signup needed)
build_blueprint.py — Python source that generates asrp_kumu.json
libs/              — vendored cytoscape.js + fcose + cose-bilkent (~700 KB)
README.md          — this file
```

## Option 1 — Open the live deploy

<picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/open-graph-readme-mobile.en.svg"><img src="../docs/assets/sections/open-graph-readme.en.svg" width="100%" alt="A cobweb with people, studies, papers and websites at its knots. The real map has 147 of them: click one and it shows what it is connected to. The map describes spring 2026."></picture>

*A cobweb with people, studies, papers and websites at its knots. The real map has 147 of them: click one and it shows what it is connected to. The map describes spring 2026.*

**<https://asrp-graph.surge.sh/preview.html>**

Hosted on Surge.sh free tier (24/7, unlimited bandwidth, HTTPS, CDN edge in 10 cities). No account required to view.

## Option 2 — Run locally

```bash
cd graph/
python3 -m http.server 8765
# then open http://localhost:8765/preview.html in a browser
```

**What you can do in the preview:**
- Click any node → see all fields + connections (in/out arrows + relationship type)
- Type-filter chips (top-right) → toggle whole categories on/off
- Search box → highlights matching nodes + their immediate neighbours
- Three layouts: `cose` (force-directed), `concentric` (hubs in centre), `tree`
- **PNG export** button → saves a 2× resolution screenshot of the current view
- Drag, zoom, pan the canvas
- All 16 entity types colour-coded (see legend in the panel)

## Option 3 — Import into Kumu.io for a hosted, shareable map

Step-by-step:

1. Sign up for Kumu (free for public projects): https://kumu.io/signup
2. New Project → name it e.g. *ASRP Marketing Ecosystem* → choose **Public** (free) or Private (trial)
3. Click the green **+** at the bottom of the empty map → **Import** → **Advanced** → **Import JSON file** → upload `asrp_kumu.json`
4. Kumu auto-renders the graph. You can:
   - Use the legend / decorate panel to set per-type colours and shapes
   - Add custom fields, view filters, perspectives
   - Get a public shareable URL (any browser, no Kumu account needed by viewers)
   - Export to PNG/SVG/PDF directly from Kumu's download menu
5. Re-import workflow: edit `build_blueprint.py`, regenerate `asrp_kumu.json`, drag-drop the new file into the Kumu project (Kumu deduplicates by `id`)

## Graph structure

<sub>Type · Count · What it is</sub>

<img align="left" width="64" src="../docs/assets/sections/in-box-repos-92.svg" alt=""> **`project`** · 26<br>*What it is:* All ASRP products as graph nodes: live (4), active-dev (13 nodes; the component list counts 12), planned (3), research repos (6 nodes; the ASRP Research Hub counts 14 studies in 8 families, 5 public)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-chat-repos.svg" alt=""> **`channel`** · 24<br>*What it is:* Social channels — TikTok / YouTube / Telegram / LinkedIn / Facebook / X / IG / RG<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-shelf-repos.svg" alt=""> **`institution`** · 21<br>*What it is:* DARPA, Tesla, NIH/NCI, DoE/LANL, Stanford, Cortical Labs, NSWC IHD, VA, Boeing, JINR Dubna, etc.<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-globe-repos.svg" alt=""> **`person · external`** · 11<br>*What it is:* Contacts at NSWC IHD, Stanford (2), NIH/NCI and Cortical Labs, shown by role (private individuals are not named)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-person-repos-92.svg" alt=""> **`person · team`** · 10<br>*What it is:* Participants and co-authors as of Q2 2026. On 30 December 2026 the team is three: Banchenko, Ovseannicova, Kapustin. Co-authors of papers: Bilovodenko, Savelev, Sepehri, Grivtsova. Team members of that time: Zmiienko, Kryliuk, Gromyko<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-seal-repos-116.svg" alt=""> **`patent`** · 9<br>*What it is:* 6 KZ national applications listed in the ASRP Research Hub (none granted; the 7th, PCT/KZ2026/000010, deemed withdrawn, has no node) + GMS and Banchenko-Technology entries + 1 of the 3 US copyright registrations (works, not patents)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-page-repos-116.svg" alt=""> **`publication`** · 8<br>*What it is:* 8 canonical ASRP works on ResearchGate — the ResearchGate subset of the Research Hub's 11 publications and reports, 10 with a DOI (Inspira-X, BCI report, GMS/GFS, Grivtsova, Forecasting, Dream-sync, Banchenko-Market, Lucid-dream induction)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-out-repos.svg" alt=""> **`outreach`** · 8<br>*What it is:* Cortical Labs, NSWC IHD, a Stanford laboratory, NCI SBIR, DoE first-read (inferred), investor log — contacts, not partnerships<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-coin-repos.svg" alt=""> **`funding-source`** · 7<br>*What it is:* Patrons, investors, crowdfunding, gov-contracts, grants, affiliate, direct sales<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-bulb-repos.svg" alt=""> **`theory-anchor`** · 5<br>*What it is:* Temporal-desync hypothesis, 3D-Time framework, Channel-19/21 taxonomy, hyperbolic-dispersion paper<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-map-repos.svg" alt=""> **`cluster`** · 5<br>*What it is:* Target-company groups: cultured-meat, big-pharma / functional foods, bioreactor / algae producers, seeds & agri-inputs, sports nutrition<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-clock-repos.svg" alt=""> **`event`** · 4<br>*What it is:* Theta Hackathon Berlin, AstanaHub Pitch Battle, ECP-2026-04-04<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-doc2-repos.svg" alt=""> **`legal-entity`** · 3<br>*What it is:* US LLC (Florida) + KZ ТОО ПНИР + UK entity (dissolved in 2019)<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-gear-repos.svg" alt=""> **`tooling-class`** · 3<br>*What it is:* Classes of content-factory tooling: AI video production, multi-platform publishing, Pinterest hourly automation<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-medal-repos.svg" alt=""> **`accreditation`** · 2<br>*What it is:* DARPA BAA portal access + Tesla Business Program<br clear="left">

<img align="left" width="64" src="../docs/assets/sections/in-eye-repos.svg" alt=""> **`legal-disclosure`** · 1<br>*What it is:* UBO clause<br clear="left">

Counts computed from `asrp_kumu.json` on 17 November 2026.

**Total: 147 entities, 246 connections, average degree 3.3.**

Top hubs (most-connected nodes): ASRP LLC (Florida) (23), ASRP ТОО ПНИР (Kazakhstan) (21), DAAT Crystal (17), Denis Y. Banchenko (14), UAP_Reverse_Engineering_Study (14), ASRP.media (13), GFS — Global Forecasting System (11), Arcanum12th.education (10).

## Updating the graph

Edit `build_blueprint.py` (Python — adds entities + connections via two helper functions `E()` and `C()`), then run:

```bash
python3 build_blueprint.py
```

Re-imports keep IDs stable, so Kumu / preview pick up only the deltas.

## What this is good for

- **Investor / partner walk-throughs**: open the preview, click on Cortical Labs → see plasma study → see Valeria as reproducer → see GMS/GFS whitepaper → see Banchenko-Market commercial layer → all in one screen.
- **OSINT-style exploration**: filter to just `outreach` + `person · external` + `institution` → see the engagement web (Cortical Labs / Stanford / NSWC IHD / DoE / NCI; contacts, not partnerships).
- **Coverage check**: filter to `patent` and verify each patent-application node links to its product project.
- **Data completeness**: filter to `publication` and check authorship lines — every paper has at least Denis as co-author, plus the right team members.

## Notes / open items

- **JINR Dubna + element 115** entity is included as institutional context for the UAP work, but the full UAP-repo graph (Lazar timeline, Chernobrov archive, Kazatomprom, etc.) deliberately lives in the separate `UAP_Reverse_Engineering_Study` repo per Denis's routing. This graph references the institution but does not duplicate the UAP-internal entity web.
- **Two LinkedIn companies + project groups**: the second company page and additional project groups (`ASRP.fashion` / `ASRP.drift` / `Arcanum12th`) are skeletons; populate when you confirm the live URLs.
- **Investor outreach log**: the placeholder node is in the graph; populate once Denis sends the source list of fund/individual contacts.
- **Mewery Brno**: included as a placeholder pending Denis's confirmation that the Czech cultured-meat partner can be named publicly.

## Support

If this graph helps you understand or evaluate ASRP — investor walk-throughs, OSINT work, partner pitches — please support the work behind it. The patron tiers fund the labs, the open-source tooling, and keep this graph maintained and bilingual.

→ **<https://asrp.tech/en/patrons>** · **<https://asrp.tech/ru/patrons>** · **<https://asrp.tech/ru/donate/asrp>** (Inspira-X pre-launch)

<!-- page-nav:start -->
<!-- written by tools/build_doors.py from docs/data/doors.json; do not edit by hand -->

## Where next

The map shows connections. The next page lets you check where each figure about ASRP comes from. **[Figures and their sources →](../docs/MEMORY_FACTS.md)**

<a href="../docs/MEMORY_FACTS.md"><picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/go-memory-facts-mobile.en.svg"><img src="../docs/assets/sections/go-memory-facts.en.svg" width="100%" alt="Figures and their sources"></picture></a>

**More behind this door**

<a href="../docs/WHERE_THINGS_ARE.md"><img src="../docs/assets/sections/mini-where-things-are.en.svg" width="148" alt="Every public repository"></a> <img src="../docs/assets/sections/here-graph-readme.en.svg" width="148" alt="Interactive graph (you are here)"> <a href="../docs/MEMORY_FACTS.md"><img src="../docs/assets/sections/mini-memory-facts.en.svg" width="148" alt="Figures and their sources"></a> <a href="../docs/OLD_README_LINKS.md"><img src="../docs/assets/sections/mini-old-readme-links.en.svg" width="148" alt="Old links"></a> <a href="../docs/RECOMMENDATIONS.md"><img src="../docs/assets/sections/mini-recommendations.en.svg" width="148" alt="Repository review"></a> <a href="../docs/MONEY_ENGINE_TZ.md"><img src="../docs/assets/sections/mini-money-engine-tz.en.svg" width="148" alt="Founder&#x27;s specification"></a> <a href="../docs/MAINTAINERS.md"><img src="../docs/assets/sections/mini-maintainers.en.svg" width="148" alt="For maintainers"></a> <a href="../docs/KNOWLEDGE_LAYER.md"><img src="../docs/assets/sections/mini-knowledge-layer.en.svg" width="148" alt="Open knowledge for AI"></a>

[Every public repository](../docs/WHERE_THINGS_ARE.md) · **Interactive graph** · [Figures and their sources](../docs/MEMORY_FACTS.md) · [Old links](../docs/OLD_README_LINKS.md) · [Repository review](../docs/RECOMMENDATIONS.md) · [Founder's specification](../docs/MONEY_ENGINE_TZ.md) · [For maintainers](../docs/MAINTAINERS.md) · [Open knowledge for AI](../docs/KNOWLEDGE_LAYER.md)

**Back to the door:** [Memory and hubs](../docs/sections/REPOSITORIES.md)

<a href="../docs/sections/REPOSITORIES.md"><picture><source media="(max-width: 600px)" srcset="../docs/assets/sections/gate-repos-mobile.en.svg"><img src="../docs/assets/sections/gate-repos.en.svg" width="100%" alt="Memory and hubs"></picture></a>

**All ten doors:** [About ASRP](../docs/sections/COMPANY.md) · [Research and patents](../docs/sections/RESEARCH.md) · [Media](../docs/sections/MEDIA_AND_JOURNAL.md) · [School](../docs/sections/SCHOOL.md) · [Consciousness economy](../docs/sections/GMS_AND_GFS.md) · [Art, devices, objects](../docs/sections/ART_AND_GOODS.md) · [How ASRP earns](../docs/sections/HOW_ASRP_EARNS.md) · [For partners and patrons](../docs/sections/PARTNERS_AND_PATRONS.md) · [Technology and AI](../docs/sections/TECHNOLOGY_AND_AI.md) · [Memory and hubs](../docs/sections/REPOSITORIES.md)

[Main page](../README.md) · [All pages](../docs/README.md)

---

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--interactive-graph) · [EN](README.md) · [RU](README.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
