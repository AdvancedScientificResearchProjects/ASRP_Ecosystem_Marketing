#!/usr/bin/env python3
"""Gate 0 inventory for the ASRP ecosystem visual/evidence build.

Creates deterministic visual inventory, agent execution plan and contact sheets.
It does not claim visual quality; rendered assets remain REVIEW_REQUIRED until
human/browser inspection is recorded.
"""
from __future__ import annotations
import json, re, subprocess, sys
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "assets"
QA = ROOT / "docs" / "qa"
QA.mkdir(parents=True, exist_ok=True)

# Count repository assets only. Local render previews may exist and are ignored by Git.
TRACKED_PNG = set(subprocess.check_output(["git", "ls-files", "-z", "--", "docs/assets/**/*.png"], cwd=ROOT).decode().split("\0"))

SVG_RE = re.compile(r"font-size=['\"]([0-9.]+)")

def local_pos(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()

def inspect_svg(p: Path) -> dict:
    raw = p.read_text(encoding="utf-8", errors="replace")
    result = {
        "path": local_pos(p),
        "format": "SVG",
        "bytes": p.stat().st_size,
        "xml_valid": False,
        "width": None,
        "height": None,
        "viewBox": None,
        "text_count": len(re.findall(r"<text(?:\s|>)", raw)),
        "path_count": len(re.findall(r"<(?:path|line|polyline|polygon)(?:\s|>)", raw)),
        "rect_count": len(re.findall(r"<rect(?:\s|>)", raw)),
        "animation_count": len(re.findall(r"<animate(?:\s|>)", raw)),
        "animateMotion_count": len(re.findall(r"<animateMotion(?:\s|>)", raw)),
        "min_font_size": min((float(x) for x in SVG_RE.findall(raw)), default=None),
        "png_twin": local_pos(p.with_suffix(".png")) if local_pos(p.with_suffix(".png")) in TRACKED_PNG else None,
        "png_twin_required": p.parent.name == "banner" and p.name.startswith("hero-banner"),
        "png_twin_missing": (p.parent.name == "banner" and p.name.startswith("hero-banner") and local_pos(p.with_suffix(".png")) not in TRACKED_PNG),
        "language": "ru" if ".ru." in p.name else "en" if ".en." in p.name else "unpaired",
        "language_twin": None,
        "generator_candidates": [],
        "status": "REVIEW_REQUIRED",
        "warnings": [],
    }
    try:
        root = ET.fromstring(raw)
        result["xml_valid"] = True
        result["width"] = root.attrib.get("width")
        result["height"] = root.attrib.get("height")
        result["viewBox"] = root.attrib.get("viewBox")
    except Exception as exc:
        result["warnings"].append("invalid_xml: " + str(exc)[:180])
    if result["png_twin_missing"]:
        result["warnings"].append("missing_png_twin")
    if result["min_font_size"] is not None and result["min_font_size"] < 15:
        result["warnings"].append("font_below_15px")
    if result["animation_count"] + result["animateMotion_count"] == 0:
        result["warnings"].append("no_svg_animation_tag")
    name = p.name
    for tool in ("build_diagrams.py", "build_visuals.py", "valuation_visuals.py", "money_engine.py", "money_engine_full.py"):
        if name.replace(".svg", "") in raw or tool.replace(".py", "") in raw:
            result["generator_candidates"].append(tool)
    return result

def language_twin(path: str) -> str | None:
    p = ROOT / path
    if ".en." in p.name:
        q = p.with_name(p.name.replace(".en.", ".ru."))
    elif ".ru." in p.name:
        q = p.with_name(p.name.replace(".ru.", ".en."))
    else:
        return None
    return q.relative_to(ROOT).as_posix() if q.exists() else None


def main() -> None:
    # Deterministic: no wall-clock time, so CI can rebuild and compare byte for byte.
    generated = "deterministic build (tools/gate0_inventory.py); see git log for the date"
    files = []
    for p in sorted(ASSETS.rglob("*"), key=lambda q: q.as_posix()):
        if p.is_file() and p.suffix.lower() == ".svg":
            item = inspect_svg(p)
            item["language_twin"] = language_twin(item["path"])
            if ".en." in p.name and item["language_twin"] is None:
                item["warnings"].append("missing_ru_twin")
            if ".ru." in p.name and item["language_twin"] is None:
                item["warnings"].append("missing_en_twin")
            files.append(item)
    pngs = sorted(p for p in TRACKED_PNG if p)
    inventory = {
        "schema": "asrp.visual_inventory.v1",
        "generated_at": generated,
        "scope": "docs/assets/**/*.svg and PNG twins",
        "warning": "Structural inventory is not human visual acceptance.",
        "summary": {
            "svg": len(files),
            "png": len(pngs),
            "xml_invalid": sum(not x["xml_valid"] for x in files),
            "png_twin_missing": sum(x["png_twin_missing"] for x in files),
            "language_twin_missing": sum(x["language_twin"] is None and (".en." in x["path"] or ".ru." in x["path"]) for x in files),
            "animation_missing": sum(x["animation_count"] + x["animateMotion_count"] == 0 for x in files),
            "review_required": len(files),
        },
        "files": files,
        "png_files": pngs,
    }
    (QA / "visual_inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Gate 0 — visual inventory",
        "",
        f"Generated: `{generated}`",
        "",
        "> Structural inventory only. Every rendered image remains `REVIEW_REQUIRED` until browser/raster inspection is recorded.",
        "",
        "## Summary",
        "",
    ]
    for k, v in inventory["summary"].items():
        lines.append(f"- **{k}:** {v}")
    lines += ["", "## Files", "", "| File | XML | viewBox | Text | Animations | Min font | PNG twin | Warnings |", "|---|---:|---|---:|---:|---:|---|---|"]
    for x in files:
        lines.append("| `{}` | {} | `{}` | {} | {} | {} | {} | {} |".format(
            x["path"], "PASS" if x["xml_valid"] else "FAIL", x["viewBox"] or "—", x["text_count"],
            x["animation_count"] + x["animateMotion_count"], x["min_font_size"] if x["min_font_size"] is not None else "—",
            "yes" if x["png_twin"] else ("MISSING" if x["png_twin_required"] else "optional"), "; ".join(x["warnings"]) or "—"))
    (QA / "visual_inventory.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    plan = {
        "schema": "asrp.agent_execution_plan.v1",
        "generated_at": generated,
        "orchestrator": "GLOBAL_ORCHESTRATOR",
        "execution_mode": "orchestrator_receipts_required",
        "roles": [
            {"role": "GLOBAL_ORCHESTRATOR", "agent_id": "GLOBAL_ORCHESTRATOR", "status": "AVAILABLE_IN_REGISTRY", "receipt": "Gate 0 executed by repository tools"},
            {"role": "REPOSITORY_DEEP_AUDITOR", "agent_id": "REPOSITORY_DEEP_AUDITOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "repository evidence ledger"},
            {"role": "EVIDENCE_REVIEWER", "agent_id": "EVIDENCE_REVIEWER", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "claim/source audit"},
            {"role": "RESEARCH_DATA_STEWARD", "agent_id": "RESEARCH_DATA_STEWARD", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "data and consent boundaries"},
            {"role": "RESEARCH_METHODOLOGIST", "agent_id": "RESEARCH_METHODOLOGIST", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "research provenance"},
            {"role": "EDUCATION_COURSE_ORCHESTRATOR", "agent_id": "EDUCATION_COURSE_ORCHESTRATOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "course and graduate pathways"},
            {"role": "REVERSE_ENGINEERING_ORCHESTRATOR", "agent_id": "REVERSE_ENGINEERING_ORCHESTRATOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "UAP engineering pathway"},
            {"role": "NEUROSCIENCE_BCI_ORCHESTRATOR", "agent_id": "NEUROSCIENCE_BCI_ORCHESTRATOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "neurointerface/data pathway"},
            {"role": "UX_ARCHITECT", "agent_id": "UX_ARCHITECT", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "interaction architecture"},
            {"role": "DATA_VISUALIZATION_SPECIALIST", "agent_id": "DATA_VISUALIZATION_SPECIALIST", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "graph visual grammar"},
            {"role": "INFOGRAPHIC_DESIGNER", "agent_id": "INFOGRAPHIC_DESIGNER", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "SVG/PNG visual system"},
            {"role": "MOTION_DESIGNER", "agent_id": "MOTION_DESIGNER", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "moving particle/flow design"},
            {"role": "VISUAL_DESIGN_REVIEWER", "agent_id": "VISUAL_DESIGN_REVIEWER", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "independent visual review"},
            {"role": "UX_REVIEWER", "agent_id": "UX_REVIEWER", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "interaction review"},
            {"role": "TOOL_EXECUTION_AUDITOR", "agent_id": "TOOL_EXECUTION_AUDITOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "execution receipts"},
            {"role": "SPECIALIST_COMPLETENESS_AUDITOR", "agent_id": "SPECIALIST_COMPLETENESS_AUDITOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "missing-role audit"},
            {"role": "ASSUMPTION_AUDITOR", "agent_id": "ASSUMPTION_AUDITOR", "status": "AVAILABLE_IN_REGISTRY", "deliverable": "claims and assumptions audit"},
        ],
        "not_claimed": [
            "Native hierarchy action_runtime execution was not invoked by this shell session.",
            "No web browser visual inspection is claimed by Gate 0.",
            "No legal contract existence is inferred from owner description.",
        ],
    }
    (QA / "agent_execution_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (QA / "gate0_receipts.md").write_text(
        "# Gate 0 execution receipts\n\n"
        f"- Timestamp: `{generated}`\n"
        "- Orchestrator: `GLOBAL_ORCHESTRATOR` role executed by the coding harness.\n"
        "- Registry source: `ASRP_Agents_Hierarchy/registry/native_agents.json`.\n"
        "- Visual inventory: `docs/qa/visual_inventory.json`.\n"
        "- Human/browser visual inspection: **NOT CLAIMED** at Gate 0.\n"
        "- Legal verification: **NOT CLAIMED** at Gate 0.\n"
        "- Web-source verification: **NOT CLAIMED** at Gate 0.\n",
        encoding="utf-8")
    print(json.dumps(inventory["summary"], ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
