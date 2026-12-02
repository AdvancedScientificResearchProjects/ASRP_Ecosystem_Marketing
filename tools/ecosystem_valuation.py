#!/usr/bin/env python3
"""Ecosystem-wide measured valuation for the ASRP repositories.

    python3 tools/ecosystem_valuation.py            # measure local clones, write committed JSON
    python3 tools/ecosystem_valuation.py --check    # re-derive and compare with the committed JSON

What it does
    Walks the local clones of the ASRP repositories (sibling directories of this repository by
    default, override with ASRP_GITHUB_ROOT), measures tracked bytes per class, and applies the
    same cost approach the sibling valuations use (COCOMO II nominal effort with an AI-rebuild
    factor and a labour rate of $12,020 per person-month, plus a documentation-hours channel),
    then applies a per-repository maturity discount. Every parameter is a disclosed judgement,
    none is hidden: see MEASURES below and the JSON output.

Honesty rules baked in
    * code = first-party programming languages only (.py .c .h .cpp .js .ts .sh .rs .go .lua
      .sql .css). Downloaded .html source archives and structured data (.json/.yaml/.yml) are
      NOT counted as code: archived third-party pages and model/evidence data are not assets
      ASRP owns.
    * documentation/authored text = .md/.mdx/.txt/.rst bytes, priced as authored pages.
    * media/data archives (photos, videos, 3D models, datasets) are evidence, not valued here.
    * AION and the Agents Hierarchy are NOT re-valued here: their published P50 figures from
      their own live models are carried over as-is.
    * empty/non-git directories are reported as measured ($0), never guessed.

The committed JSON (docs/valuation/ecosystem_valuation.json) is the source for the tables in
docs/VALUATION(.ru).md; regenerate after any sibling-repository change.
"""
import json
import math
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GITHUB_ROOT = os.environ.get("ASRP_GITHUB_ROOT", os.path.dirname(ROOT))
JSON_OUT = os.path.join(ROOT, "docs", "valuation", "ecosystem_valuation.json")
DATE = "2026-12-01"

# --- model constants (all from the sibling valuations, not invented) --------------------------
RATE_PPM = 12020          # labour rate per person-month, AION v2 blend
AI_CODE = 0.10            # AI rebuild effort factor (AION v2 calibration, mode of the triangle)
AI_DOC = 0.6              # documentation authoring AI factor (AION v2)
HOURS_PER_PM = 152
BYTES_PER_LINE = 38       # logical-line proxy used by the Agents Hierarchy valuation
PHYS_TO_LOGICAL = 0.75
BYTES_PER_PAGE = 4500     # ~4.5 kB per authored markdown page
HOURS_PER_PAGE = 2
COCOMO_A = 2.94
COCOMO_E = 1.0786

CODE_EXT = (".py", ".c", ".h", ".cpp", ".js", ".ts", ".sh", ".rs", ".go", ".lua", ".sql", ".css")
DOC_EXT = (".md", ".mdx", ".txt", ".rst")

# per-repository judgements: unique share of the bytes (template/shared content excluded) and
# maturity discount (working structure, commits; self-verified evidence is discounted, never
# promoted). Labels: en / ru.
REPOS = [
    # key, code_bytes(None=measure), doc_bytes(None=measure), unique, maturity, en, ru, note
    ("ASRP_AION_Command_Center", None, None, 0.20, 0.804,
     "AION Command Center", "AION Command Center",
     "not re-valued here: published P50 carried over from its live model"),
    ("ASRP_Agents_Hierarchy", None, None, 0.20, 0.50,
     "ASRP Agents Hierarchy", "Иерархия агентов ASRP",
     "not re-valued here: published P50 carried over from its live model"),
    ("ASRP_Arcanum12th_Extrasensory_Course", None, None, 0.10, 0.70,
     "Arcanum12th course platform (school)", "Платформа курса Arcanum12th (школа)",
     "platform tools are small; most tracked bytes are authored course text and downloaded "
     "third-party source archives (not counted)"),
    ("ASRP_ASRP.media_Newsroom_Drafts", None, None, 0.35, 0.40,
     "ASRP.media newsroom drafts (media)", "Черновики ньюсрума ASRP.media (СМИ)",
     "single-commit draft workspace"),
    ("ASRP_Axionetic_Sensing_Reactions_Platform_in_Art", None, None, 0.35, 0.60,
     "ASRP.art platform (Axionetic Sensing Reactions in Art)",
     "Платформа ASRP.art (аксионетическое считывание в искусстве)",
     "docs + automation + publications pipeline"),
    ("ASRP_Crowdfunding_Research", None, None, 0.30, 0.60,
     "Crowdfunding research & campaign tooling", "Краудфандинг: исследования и инструменты кампании",
     "large authored corpus (campaign plans, analytics) + small tooling"),
    ("ASRP_Hyperbolic_Field_DAAT_Crystal_Study", None, None, 0.35, 0.60,
     "DAAT Crystal study (protocols, analysis, evidence data)",
     "Исследование DAAT Crystal (протоколы, анализ, данные-свидетельства)",
     "analysis scripts are small; most bytes are evidence JSON/JSON-models and media (not valued)"),
    ("ASRP_Hyperbolic_Field_Agricultural_Study", None, None, 0.35, 0.60,
     "Agricultural study", "Агроисследование",
     "field-trial docs; media evidence not valued"),
    ("ASRP_Hyperbolic_Field_Emitter_Programs", None, None, 0.35, 0.30,
     "Emitter programs archive", "Архив программ эмиттера",
     "large media/data archive with a small authored layer"),
    ("ASRP_Hiperbolic_Emitter_Generator", 0, 0, 0, 0,
     "Emitter generator (3D models, photos, videos; not a git repository)",
     "Генератор эмиттера (3D-модели, фото, видео; без git)",
     "non-git working folder; media evidence, not valued"),
    ("ASRP_The_Hypercomplexs_Numbers_and_Hyperbolic_Fields", None, None, 0.35, 0.50,
     "Hypercomplex numbers & hyperbolic fields knowledge base (1,176 authored cards + curated corpus)",
     "База знаний «гиперкомплексные числа и гиперболические поля» (1 176 авторских карточек + курируемый корпус)",
     "ONLY docs/ counted as authored (1,176 cards, ~10 MB); the 72 MB corpus/ is extracted text of "
     "THIRD-PARTY PDFs and is excluded; Site/ is generated output; raw-corpus discount retained"),
    ("ASRP_All_Memory", None, None, 0.30, 0.50,
     "All Memory (organisational knowledge base)", "All Memory (организационная база знаний)",
     "brain/decisions/pages knowledge base"),
    ("ASRP_Universal_Operating_System", None, None, 0.35, 0.30,
     "Universal OS concept", "Концепт Universal OS",
     "early concept docs + tooling stubs"),
    ("ASRP_Legal_Entities_and_Contracts_Registry", None, None, 0.30, 0.50,
     "Legal entities & contracts registry (bilingual legal-dossier portal: 14 sections × 2 langs on origin/main, 2,083 files)",
     "Реестр юрлиц и контрактов (двуязычный портал юрделопроизводства: 14 разделов × 2 языка на origin/main, 2 083 файла)",
     "local clone diverged from origin/main (owner commits ahead; origin adds portal/) — local measure understates; see RECOMMENDATIONS"),
    ("ASRP_Investment_Due_Diligence_and_Deal_Analysis", None, None, 0.35, 0.60,
     "Investment due-diligence & deal analysis (19 canonical cases, FINANCIAL_LEDGER, 14 DD agents)",
     "Инвестиционный due diligence и анализ сделок (19 кейсов, FINANCIAL_LEDGER, 14 DD-агентов)",
     "evidence base for the funding-participation forecast; 12 submitted / 0 awarded recorded"),
    ("ASRP_Time_Machine", 0, 0, 0, 0,
     "Time Machine direction (empty working folder)", "Направление Time Machine (пустая рабочая папка)",
     "declared direction, no measured content yet"),
    ("ASRP_Ecosystem_Marketing", None, None, 0.30, 0.60,
     "Ecosystem marketing hub (this repository)", "Маркетинговый хаб экосистемы (этот репозиторий)",
     "this repository itself"),
]

# third-party content directories excluded from the authored-doc channel (their bytes belong to
# other authors; carrying them would overstate the asset)
THIRD_PARTY_DIRS = {
    "ASRP_The_Hypercomplexs_Numbers_and_Hyperbolic_Fields": ["corpus/"],
    "ASRP_Arcanum12th_Extrasensory_Course": ["knowledge/research/"],  # curated third-party research archive notes
}

# Published web properties measured live on 2026-12-01 (HTTP crawl of sitemaps + sample pages;
# crawls are re-runnable, samples in docs/valuation/web_inventory.json). Authored unique pages
# are priced like documentation (hours per page), localizations at assisted-translation speed
# (AI factor), platform code that is NOT in any local clone is estimated by measured analogy
# and is explicitly labelled as such.
WEB_LANGS = {"asrp.tech": 2, "asrp.science": 14, "asrp.media": 14, "arcanum12th.education": 14}
WEB_PAGES = {  # unique authored pages (EN master), measured from sitemaps
    "asrp.tech": 29,             # 11 project pages + 5 research pages + 13 core/legal
    "asrp.science": 26,          # journal sections, 3 published articles, 9 author pages
    "asrp.media": 47,            # 9 articles + 21 interviews + 2 researches + 15 core/payment
    "arcanum12th.education": 32, # LMS sections + 8 open research articles + 4 open course pages (crawled)
}
WEB_TEXT_CHARS = {"asrp.tech": 160000, "asrp.science": 52000, "asrp.media": 90000,
                  "arcanum12th.education": 68000}  # measured EN text of sampled pages
WEB_DEEP_PAGES = {"asrp.media": 30, "asrp.science": 3, "arcanum12th.education": 12}  # articles/interviews need extra depth hours
HOURS_PER_WEBPAGE = 1.5      # authored+layout per unique page
HOURS_PER_DEEP_PAGE = 2.0    # additional depth for articles/interviews
HOURS_PER_LOCALIZATION = 0.3 # assisted translation per localized page (AI factor applies)
WEB_MATURITY = 0.60
# platform-code analogy estimates (NOT measured; analogue named; excluded from measured totals
# and kept as a separate disclosed line)
WEB_PLATFORM_ANALOGY = [
    ("asrp.science journal platform", "analogy: measured Arcanum12th LMS repo ($122,400), journal is simpler", 50000),
    ("asrp.media platform (membership/payments)", "analogy: measured Arcanum12th LMS repo ($122,400)", 40000),
    ("asrp.tech corporate site platform", "analogy: measured Arcanum12th LMS repo ($122,400), static content site", 25000),
]

# Owner-stated product sales (2026-12-01, owner correction #2; NOT independently verified):
# DAAT Crystal: 10 units x $3,500 = $35,000 booked as contracts/prepayments, shipment pending;
# of the 10, three were sold below full price / with prepayment terms (owner disclosure).
# 19-channel irradiated chocolate (80 g bar, for lucid-dreaming practitioners):
# 60 bars x EUR 50 = EUR 3,000 (~$3,240 at ~1.08 USD/EUR; rate judgement, disclosed).
OWNER_STATED_SALES = [
    {"item_en": "DAAT Crystal (units, contracts/prepayments; shipping pending)",
     "item_ru": "DAAT Crystal (шт., контракты/предоплаты; отгрузка не произведена)",
     "units": 10, "unit_price_usd": 3500, "total_usd": 35000,
     "note_en": "of 10, three below full price / prepayment terms; owner-stated, not verified",
     "note_ru": "из 10 — три не по полной цене / на условиях предоплаты; заявлено владельцем, не верифицировано"},
    {"item_en": "19-channel irradiated chocolate, 80 g bar (lucid-dreaming practitioners)",
     "item_ru": "Облучённый 19-каналом шоколад, плитка 80 г (для практикующих осознанные сновидения)",
     "units": 60, "unit_price_usd": 54, "total_usd": 3240,
     "note_en": "EUR 50/bar, 60 bars = EUR 3,000; USD at ~1.08 judgement; owner-stated, not verified",
     "note_ru": "EUR 50/плитка, 60 плиток = EUR 3 000; USD по ~1,08 — суждение; заявлено владельцем, не верифицировано"},
]

# published P50s carried over verbatim from the sibling live models (2026-12-01)
PUBLISHED_P50 = {
    "ASRP_AION_Command_Center": 739287,
    "ASRP_Agents_Hierarchy": 425308,
}
# published separate-asset point values from AION v2 section A2 (2026-12-01)
SEPARATE_ASSETS = [
    ("UAP course content", "Контент курса UAP", 64000),
    ("Open AI Models Vault (curation)", "Open AI Models Vault (курация)", 32000),
    ("UAP Study knowledge base", "База знаний UAP Study", 20000),
    ("AION brand", "Бренд AION", 2000),
]


def measure(repo):
    """Tracked bytes per class of a local clone; degraded measurements are marked."""
    import time
    d = os.path.join(GITHUB_ROOT, repo)
    out = {"path_checked": d, "is_git": False, "tracked": 0, "code_bytes": 0, "doc_bytes": 0}
    # NFS mounts on this drive have been seen to hiccup; retry a few times before giving up
    for attempt in range(4):
        if os.path.isdir(d):
            break
        time.sleep(3)
    if not os.path.isdir(d):
        out["status"] = "missing"
        return out
    try:
        fl = subprocess.run(["git", "-C", d, "ls-files"], capture_output=True,
                            text=True, timeout=120).stdout.split("\n")
        fl = [f for f in fl if f]
        out["is_git"] = True
    except Exception as e:
        out["status"] = "measure-failed: %s" % str(e)[:80]
        return out
    if not fl:
        # not a git repository or an empty one: measure the working tree directly
        out["is_git"] = False
        for root, _, files in os.walk(d):
            if ".git" in root:
                continue
            for f in files:
                p = os.path.join(root, f)
                try:
                    sz = os.path.getsize(p)
                except OSError:
                    continue
                low = f.lower()
                out["tracked"] += 1
                if low.endswith(CODE_EXT):
                    out["code_bytes"] += sz
                elif low.endswith(DOC_EXT):
                    out["doc_bytes"] += sz
        out["status"] = "non-git working folder measured directly"
        return out
    out["tracked"] = len(fl)
    skip = THIRD_PARTY_DIRS.get(repo, [])
    for f in fl:
        p = os.path.join(d, f)
        try:
            sz = os.path.getsize(p)
        except OSError:
            continue
        low = f.lower()
        if any(f.startswith(sd) for sd in skip):
            out.setdefault("third_party_bytes", 0)
            out["third_party_bytes"] += sz
            continue
        if low.endswith(CODE_EXT):
            out["code_bytes"] += sz
        elif low.endswith(DOC_EXT):
            out["doc_bytes"] += sz
    out["status"] = "git measured"
    return out


def code_value(code_bytes, unique, maturity):
    ksloc = code_bytes / BYTES_PER_LINE * PHYS_TO_LOGICAL * unique / 1000
    if ksloc <= 0:
        return 0.0, 0.0
    pm = COCOMO_A * ksloc ** COCOMO_E
    return pm * AI_CODE * RATE_PPM * maturity, ksloc


def doc_value(doc_bytes, maturity):
    pages = doc_bytes / BYTES_PER_PAGE
    if pages <= 0:
        return 0.0, 0.0
    return pages * HOURS_PER_PAGE / HOURS_PER_PM * AI_DOC * RATE_PPM * maturity, pages


def compute():
    rows = []
    for repo, code_b, doc_b, unique, mat, en, ru, note in REPOS:
        if code_b is None or doc_b is None:
            m = measure(repo)
            cb = m.get("code_bytes", 0)
            db = m.get("doc_bytes", 0)
            tp = m.get("third_party_bytes", 0)
            status = m.get("status", "")
        else:
            cb, db, tp, status = code_b, doc_b, 0, "fixed inputs (declared)"
        cv, ksloc = code_value(cb, unique, mat)
        dv, pages = doc_value(db, mat)
        total = cv + dv
        # nominal human-team channel (no AI discount): disclosed alongside, never summed
        cv_nom, _ = code_value(cb, unique, 1.0)
        dv_nom = db / BYTES_PER_PAGE * HOURS_PER_PAGE / HOURS_PER_PM * 1.0 * RATE_PPM * 1.0
        total_nom = cv_nom + dv_nom
        if repo in PUBLISHED_P50:
            total = float(PUBLISHED_P50[repo])
            total_nom = float(PUBLISHED_P50[repo])
        rows.append({
            "repo": repo, "en": en, "ru": ru, "note": note, "status": status,
            "tracked_or_declared": None if code_b is None else "declared",
            "code_bytes": cb, "doc_bytes": db, "third_party_bytes_excluded": tp,
            "unique_share": unique, "maturity": mat,
            "ksloc": round(ksloc, 1), "pages": int(pages),
            "code_value": round(cv), "doc_value": round(dv),
            "value": round(total), "value_source": "published P50" if repo in PUBLISHED_P50
                                                    else "cost approach (this script)",
            "human_team_nominal": round(total_nom),
        })
    # web properties
    web_rows = []
    for site in WEB_PAGES:
        langs = WEB_LANGS[site]
        uniq = WEB_PAGES[site]
        locs = uniq * (langs - 1)
        deep = WEB_DEEP_PAGES.get(site, 0)
        hours = uniq * HOURS_PER_WEBPAGE + deep * HOURS_PER_DEEP_PAGE + locs * HOURS_PER_LOCALIZATION * AI_DOC
        value = hours / HOURS_PER_PM * RATE_PPM * WEB_MATURITY
        chars = WEB_TEXT_CHARS[site]
        web_rows.append({
            "site": site, "unique_pages": uniq, "languages": langs,
            "localized_urls": uniq * langs, "text_chars_en": chars,
            "deep_pages": deep, "hours": round(hours), "value": round(value),
            "value_source": "cost approach on live crawl (2026-12-01)",
        })
    web_total = sum(r["value"] for r in web_rows)
    analogy_total = sum(v for _, _, v in WEB_PLATFORM_ANALOGY)
    measured = [r["value"] for r in rows if r["repo"] not in PUBLISHED_P50]
    separate = sum(v for _, _, v in SEPARATE_ASSETS)
    core = sum(PUBLISHED_P50.values()) + separate
    human_nominal = sum(r["human_team_nominal"] for r in rows)
    result = {
        "date": DATE, "rate_per_pm": RATE_PPM, "ai_code_factor": AI_CODE, "ai_doc_factor": AI_DOC,
        "bytes_per_line": BYTES_PER_LINE, "bytes_per_page": BYTES_PER_PAGE,
        "hours_per_page": HOURS_PER_PAGE, "hours_per_pm": HOURS_PER_PM,
        "third_party_dirs_excluded": THIRD_PARTY_DIRS,
        "rows": rows,
        "web": {"rows": web_rows, "content_total": web_total,
                "platform_analogy": [{"item": a, "basis": b, "value": v} for a, b, v in WEB_PLATFORM_ANALOGY],
                "platform_analogy_total": analogy_total,
                "total_disclosed": web_total + analogy_total},
        "totals": {
            "measured_new_repos": sum(measured),
            "published_core_incl_separate": core,
            "measured_ecosystem_total": core + sum(measured),
            "web_content_and_platforms_disclosed": web_total + analogy_total,
            "grand_total_with_web": core + sum(measured) + web_total + analogy_total,
            "human_team_nominal_repos": human_nominal,
            "owner_stated_sales_usd": sum(x["total_usd"] for x in OWNER_STATED_SALES),
        },
        "owner_stated_sales": OWNER_STATED_SALES,
    }
    return result


def markdown_table(res, lang):
    rows = res["rows"]
    t = res["totals"]
    if lang == "en":
        head = ("| Repository | Value | Basis |\n|---|---:|---|")
        fmt = "| %s | **$%s** | %s |"
        tot = ("| **Measured ecosystem total (incl. published core)** | **$%s** | cost approach + published P50s, %s |"
               % ("{:,}".format(int(t["measured_ecosystem_total"])), DATE))
        newtot = ("| Measured this run (16 sibling repos + this one, cost approach) | **$%s** | replacement cost, maturity-discounted |"
                  % ("{:,}".format(int(t["measured_new_repos"]))))
    else:
        head = ("| Репозиторий | Значение | Основа |\n|---|---:|---|")
        fmt = "| %s | **$%s** | %s |"
        tot = ("| **Итого по экосистеме (вкл. опубликованное ядро)** | **$%s** | затратный подход + опубликованные P50, %s |"
               % ("{:,}".format(int(t["measured_ecosystem_total"])), DATE))
        newtot = ("| Измерено в этом прогоне (16 смежных репо + этот, затратный подход) | **$%s** | стоимость замещения со скидкой на зрелость |"
                  % ("{:,}".format(int(t["measured_new_repos"]))))
    lines = [head]
    for r in rows:
        label = r["en"] if lang == "en" else r["ru"]
        src = "published P50, live model" if r["value_source"].startswith("published") else "cost approach"
        lines.append(fmt % (label, "{:,}".format(r["value"]), src))
    lines.append(newtot)
    lines.append(tot)
    return "\n".join(lines)


def main():
    res = compute()
    if "--check" in sys.argv:
        try:
            old = json.load(open(JSON_OUT, encoding="utf-8"))
        except Exception:
            print("CHECK FAIL: %s missing or unreadable" % JSON_OUT)
            return 1
        if old == res:
            print("CHECK OK: committed JSON matches a fresh derivation")
            return 0
        print("CHECK FAIL: committed JSON differs from a fresh derivation")
        return 1
    os.makedirs(os.path.dirname(JSON_OUT), exist_ok=True)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print(json.dumps(res["totals"], indent=1))
    print("\n--- EN table ---\n%s" % markdown_table(res, "en"))
    print("\n--- RU table ---\n%s" % markdown_table(res, "ru"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
