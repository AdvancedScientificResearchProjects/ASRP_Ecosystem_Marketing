#!/usr/bin/env python3
"""Every count the front page shows, computed from the files of this repository (no hand-typed counts).

    python3 tools/hub_numbers.py           # print the numbers as JSON

Used by tools/build_hub_presentation.py (README slots, hub figures), tools/build_visuals.py (banner chips)
and tools/build_knowledge_views.py (corner counts). Each function names the file it reads; if a page changes
its structure so a count cannot be found, the function raises instead of guessing.

Not computed here on purpose (owner-stated or dated check results, kept as the owner left them and labelled as
such on the pages): money figures (valuation, patron totals, stated sales), channel reach, and results of the
17 November 2026 reachability check.
"""
import collections
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def _section(text, heading_rx, level):
    """Lines under the first heading of `level` matching heading_rx, up to the next heading of the same or higher level."""
    lines, out, on = text.split("\n"), [], False
    for ln in lines:
        m = re.match(r"^(#{1,6}) (.*)$", ln)
        if m and len(m.group(1)) <= level and on:
            break
        if m and len(m.group(1)) == level and re.search(heading_rx, m.group(2)):
            on = True
            continue
        if on:
            out.append(ln)
    if not on:
        raise SystemExit("hub_numbers: heading %r not found" % heading_rx)
    return out


def components():
    """docs/ECOSYSTEM.md, section 'Component Status': bullets per stage."""
    t = _read("docs/ECOSYSTEM.md")
    count = lambda rx: sum(1 for ln in _section(t, rx, 3) if ln.startswith("- "))
    research = [ln for ln in _section(t, r"^Research Repositories$", 3) if ln.startswith("- ")]
    return {
        "live": count(r"^Live & Ready to Scale$"),
        "development": count(r"^Active Development$"),
        "planned": count(r"^Planned$"),
        "studies": len(research),
        "studies_linked": sum(1 for ln in research if ln.startswith("- [")),
        "studies_preregistration_planned": sum(1 for ln in research if "preregistration planned" in ln),
    }


def publications():
    """whitepaper/README.md, table 'Complete publication list': rows and their status column."""
    rows = [ln for ln in _section(_read("whitepaper/README.md"), r"^Complete publication list", 2)
            if re.match(r"^\| \d+ \|", ln)]
    status = [ln.rstrip(" |").split("|")[-1] for ln in rows]
    return {"publications": len(rows),
            "journal_articles": sum(1 for s in status if "Article" in s),
            "reports": sum(1 for s in status if "Report" in s)}


def ip():
    """docs/RESEARCH_AND_IP.md, table of 'Research & Patents Portfolio': applications, PCT, copyright, documentation repos."""
    rows = [ln for ln in _section(_read("docs/RESEARCH_AND_IP.md"), r"^Research & Patents Portfolio$", 2)
            if re.match(r"^\| \d+\. ", ln)]
    return {"kz_applications": sum(1 for r in rows if re.search(r"\| KZ ", r)),
            "pct": sum(1 for r in rows if "PCT" in r),
            "us_copyright": sum(1 for r in rows if "US Copyright" in r),
            "ip_doc_repos": sum(1 for r in rows if "github.com/" in r)}


def graph():
    """graph/asrp_kumu.json."""
    d = json.loads(_read("graph/asrp_kumu.json"))
    return {"graph_entities": len(d["elements"]), "graph_connections": len(d["connections"])}


def files():
    """File counts of the repository's own parts."""
    g = lambda pat: [p for p in glob.glob(os.path.join(ROOT, pat), recursive=True)]
    en = lambda paths: [p for p in paths if not p.endswith(".ru.md")]
    tests = sum(len(re.findall(r"^\s+def test_", open(p, encoding="utf-8").read(), re.M)) for p in g("tests/test_*.py"))
    svgs = [p for p in g("**/*.svg") if "/.git/" not in p]
    return {"doc_pages": len(en(g("docs/*.md"))) - 1,  # minus the index docs/README.md
            "market_pages": len(en(g("docs/market/**/*.md"))),
            "figures_svg": len(svgs),
            "tests": tests,
            "tools": len(g("tools/*.py"))}


def _yaml(rel):
    import yaml  # only the knowledge-corner counts need PyYAML; the page counts are standard library only
    return yaml.safe_load(_read(rel))


def findings():
    import yaml
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "knowledge/findings/*.yaml"))):
        page = os.path.splitext(os.path.basename(p))[0]
        for f in (yaml.safe_load(open(p, encoding="utf-8")) or {}).get("findings") or []:
            f["_file"] = page
            out.append(f)
    return out


def self_grade(f):
    """The repository's own grade of a statement, folded to its first words (e.g. 'NOT VERIFIED (per ...)' -> 'NOT VERIFIED')."""
    s = ((f.get("repo_check") or {}).get("status") or "").strip()
    for key in ("NOT VERIFIED", "VERIFIED", "STATED"):
        if s.startswith(key):
            return key
    return "other" if s else None


def corner():
    """knowledge/: documents, findings, claims, sources."""
    fs = findings()
    C = collections.Counter
    claims = (_yaml("knowledge/claims.yaml") or {}).get("claims") or []
    sources = (_yaml("knowledge/sources.yaml") or {}).get("sources") or []
    passed = [c for c in claims if (c.get("verification") or {}).get("semantic") == "pass"]
    status = C(f["record_status"] for f in fs)
    grade = C(g for g in map(self_grade, fs) if g)
    check = C((f.get("check") or {}).get("result") for f in fs if f.get("check"))
    dates = [str(x) for f in fs for x in (f.get("checked"), (f.get("verification") or {}).get("verified_at")) if x]
    dates += [str((c.get("verification") or {}).get("verified_at")) for c in claims if (c.get("verification") or {}).get("verified_at")]
    return {
        "corner_documents": len(glob.glob(os.path.join(ROOT, "knowledge/documents/*.yaml"))),
        "corner_findings": len(fs),
        "corner_proven": status["proven"], "corner_stated": status["stated"], "corner_open": status["open"],
        "corner_refuted": status["refuted"],
        "corner_passed": status["proven"] + status["stated"],
        "corner_core": sum(1 for f in fs if f.get("tier") == "core"),
        "corner_sources": len(sources),
        "corner_claims": len(claims), "corner_claims_passed": len(passed), "corner_claims_open": len(claims) - len(passed),
        "self_graded": sum(grade.values()),
        "self_verified": grade["VERIFIED"], "self_stated": grade["STATED"], "self_not_verified": grade["NOT VERIFIED"],
        "self_other": grade["other"],
        "outside_checks": sum(check.values()),
        "outside_contradicted": check["contradicted"], "outside_unconfirmed": check["unconfirmed"],
        "outside_consistent": check["consistent"], "outside_not_comparable": check["not_comparable"],
        "outside_not_checked": check["not_checked"],
        "corner_as_of": max(dates) if dates else None,
        "evidence_max": max((f.get("evidence_level") or "E0") for f in fs) if fs else None,
    }


def changelog_latest():
    """Latest ISO date in CHANGELOG.md (the date the front page says it was last updated)."""
    dates = re.findall(r"\b(20\d\d-\d\d-\d\d)\b", _read("CHANGELOG.md"))
    return max(dates)


def all_numbers():
    n = {}
    for fn in (components, publications, ip, graph, files, corner):
        n.update(fn())
    n["last_updated"] = changelog_latest()
    return n


if __name__ == "__main__":
    print(json.dumps(all_numbers(), indent=1, ensure_ascii=False))
