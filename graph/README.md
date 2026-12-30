**English | [Русский](README.ru.md)**

[ASRP ecosystem](../README.md) → [Memory and hubs](../docs/sections/REPOSITORIES.md) → **Interactive graph**

<!-- section-nav:start -->
In this section: [Every public repository](../docs/WHERE_THINGS_ARE.md) · **Interactive graph** · [Figures and their sources](../docs/MEMORY_FACTS.md) · [Old links](../docs/OLD_README_LINKS.md) · [Repository review](../docs/RECOMMENDATIONS.md) · [For maintainers](../docs/MAINTAINERS.md) · [Open knowledge for AI](../docs/KNOWLEDGE_LAYER.md)

<!-- section-nav:end -->

<div align="center">

# ASRP Ecosystem — Interactive Graph

</div>

> Statuses and figures on this page are as of 2026-Q2 unless a date is given, and are stated by the project; they have not been independently re-verified. The graph data describe Q2 2026; the current picture of how ASRP earns is the [Money wheel](../docs/MONEY_WHEEL.md).

---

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

| Type | Count | What it is |
|---|---:|---|
| `project` | 26 | All ASRP products as graph nodes: live (4), active-dev (13 nodes; the component list counts 12), planned (3), research repos (6 nodes; the ASRP Research Hub counts 14 studies in 8 families, 5 public) |
| `channel` | 24 | Social channels — TikTok / YouTube / Telegram / LinkedIn / Facebook / X / IG / RG |
| `institution` | 21 | DARPA, Tesla, NIH/NCI, DoE/LANL, Stanford, Cortical Labs, NSWC IHD, VA, Boeing, JINR Dubna, etc. |
| `person · external` | 11 | Contacts at NSWC IHD, Stanford (2), NIH/NCI and Cortical Labs, shown by role (private individuals are not named) |
| `person · team` | 10 | People of the project and co-authors of its papers. The team today is three: Banchenko, Ovseannicova, Kapustin. Co-authors: Bilovodenko, Savelev, Sepehri, Grivtsova |
| `patent` | 9 | 6 KZ national applications listed in the ASRP Research Hub (none granted; the 7th, PCT/KZ2026/000010, deemed withdrawn, has no node) + GMS and Banchenko-Technology entries + 1 of the 3 US copyright registrations (works, not patents) |
| `publication` | 8 | 8 canonical ASRP works on ResearchGate — the ResearchGate subset of the Research Hub's 11 publications and reports, 10 with a DOI (Inspira-X, BCI report, GMS/GFS, Grivtsova, Forecasting, Dream-sync, Banchenko-Market, Lucid-dream induction) |
| `outreach` | 8 | Cortical Labs, NSWC IHD, a Stanford laboratory, NCI SBIR, DoE first-read (inferred), investor log — contacts, not partnerships |
| `funding-source` | 7 | Patrons, investors, crowdfunding, gov-contracts, grants, affiliate, direct sales |
| `theory-anchor` | 5 | Temporal-desync hypothesis, 3D-Time framework, Channel-19/21 taxonomy, hyperbolic-dispersion paper |
| `cluster` | 5 | Target-company groups: cultured-meat, big-pharma / functional foods, bioreactor / algae producers, seeds & agri-inputs, sports nutrition |
| `event` | 4 | Theta Hackathon Berlin, AstanaHub Pitch Battle, ECP-2026-04-04 |
| `legal-entity` | 3 | US LLC (Florida) + KZ ТОО ПНИР + UK entity (dissolved in 2019) |
| `tooling-class` | 3 | Classes of content-factory tooling: AI video production, multi-platform publishing, Pinterest hourly automation |
| `accreditation` | 2 | DARPA BAA portal access + Tesla Business Program |
| `legal-disclosure` | 1 | UBO clause |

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

---

## Support

If this graph helps you understand or evaluate ASRP — investor walk-throughs, OSINT work, partner pitches — please support the work behind it. The patron tiers fund the labs, the open-source tooling, and keep this graph maintained and bilingual.

→ **<https://asrp.tech/en/patrons>** · **<https://asrp.tech/ru/patrons>** · **<https://asrp.tech/ru/donate/asrp>** (Inspira-X pre-launch)

<!-- page-nav:start -->
<!-- generated by tools/build_nav.py from docs/data/site_map.json; do not edit by hand -->

---

[← Where things are](../docs/WHERE_THINGS_ARE.md) · [Memory and hubs](../docs/sections/REPOSITORIES.md) · [Memory facts →](../docs/MEMORY_FACTS.md)

[↑ Main page](../README.md) · [ASRP in five minutes](../docs/ASRP_IN_FIVE_MINUTES.md) · [All pages](../docs/README.md)

**Last updated:** 2026-12-30 · [↑ Back to top](#asrp-ecosystem--interactive-graph) · [EN](README.md) · [RU](README.ru.md)

**Support:** if this work is valuable to you — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)

<!-- page-nav:end -->
