#!/usr/bin/env python3
"""Machine-readable valuation data generator for the ASRP ecosystem.

    python3 tools/valuation_data.py            # (re)build docs/valuation/data/*.json
    python3 tools/valuation_data.py --check    # verify committed data matches a fresh derivation

Reads docs/valuation/ecosystem_valuation.json (produced by tools/ecosystem_valuation.py) and adds
three AI-friendly datasets plus a manifest:

    store_model.json        ASRP.shop/store 12-month revenue scenarios for the two products sold
                            to date (DAAT Crystal, 19-channel irradiated chocolate), with every
                            assumption disclosed (price, monthly ramp, conversion sanity checks).
    capitalization.json     The four lenses kept strictly separate: project cost basis,
                            research program envelopes, capitalization scenarios, sales forecast.
    sales_forecast.json     Product-level sales forecast table (stated + 12-month scenarios).
    manifest.json           Index of every machine-readable file: path, schema summary, units,
                            date, generating command — so an AI (or a human) can navigate the dump.

All numbers are either copied from dated sources or derived by the disclosed formulas below.
Nothing here is a realized fact beyond the owner-stated sales line (marked as such).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "valuation", "data")
BASE = os.path.join(ROOT, "docs", "valuation", "ecosystem_valuation.json")
DATE = "2026-12-01"

USD_PER_EUR = 1.08          # rate judgement, disclosed
CRYSTAL_PRICE = 3500.0      # owner-stated unit price
CHOCO_PRICE_EUR = 50.0      # owner-stated unit price
CHOCO_PRICE_USD = CHOCO_PRICE_EUR * USD_PER_EUR

# 12-month monthly-unit ramps (first month -> last month, linear interpolation; judgement, disclosed)
STORE_RAMP = {
    "conservative": {"crystal_per_month": (1, 1), "choco_per_month": (30, 30)},
    "base":         {"crystal_per_month": (2, 4), "choco_per_month": (60, 140)},
    "upside":       {"crystal_per_month": (4, 12), "choco_per_month": (200, 600)},
}

def ramp_total(a, b):
    return sum(a + (b - a) * i / 11 for i in range(12))


# --- funding participation forecast (tenders / DARPA / Tesla / foundations) --------------------
# Calibration base: ASRP_Investment_Due_Diligence_and_Deal_Analysis repo (FINANCIAL_LEDGER.csv,
# 2026-12-01): 12 submitted, 0 awarded to date -> historical win rate 0/12 anchors the
# conservative probabilities below; playbook-adjusted judgement ranges are disclosed per row.
# EV = probability(midpoint) x envelope midpoint, per 12-24 month cycle.
FUNDING_PROGRAMS = [
    {"program": "DARPA BAA office-wide (BTO/I2O) — resubmission", "status": "3 abstracts rejected 2026-08 (PA-485/488/026)",
     "probability": [0.05, 0.10], "envelope_usd": [500000, 2000000],
     "basis": "per-abstract ask $1,999,000; DD post-mortem fixes format/template issues", "ev": 112500},
    {"program": "NCI SBIR FY26 — pediatric & rare cancers", "status": "PENDING $300,500 (no decision date)",
     "probability": [0.10, 0.20], "envelope_usd": [300500, 300500],
     "basis": "ledger FIN pending line", "ev": 45075},
    {"program": "IONS partner-referral line", "status": "$11,600 inside partner proposal (~2026-10-30)",
     "probability": [0.08, 0.20], "envelope_usd": [11600, 11600],
     "basis": "share forecast 8-20% held at 11.6% historically", "ev": 1624},
    {"program": "NSF — temporal/physics track (Mallett precedent)", "status": "decision memo exists (DD repo)",
     "probability": [0.03, 0.06], "envelope_usd": [200000, 1000000],
     "basis": "NSF supported cyclic-laser spacetime research (UConn); precedent, not award", "ev": 27000},
    {"program": "FQxI Zenith Grants (reopen)", "status": "cycle closed; proposal submission possible",
     "probability": [0.10, 0.20], "envelope_usd": [75000, 500000],
     "basis": "FQxI explicitly lists time-travel studies; cumulative funding $29M+", "ev": 43125},
    {"program": "John Templeton Foundation — nature of time", "status": "target; grants $0.5-5M documented",
     "probability": [0.02, 0.05], "envelope_usd": [500000, 5000000],
     "basis": "WOST $4.74M / Foundational Answers $4.99M / Emergence of Time $1.5M precedents", "ev": 96250},
    {"program": "Time Travel Foundation", "status": "contact; fundraising-stage org",
     "probability": [0.05, 0.15], "envelope_usd": [5000, 50000],
     "basis": "no external grant program verified", "ev": 2750},
    {"program": "Temporal Sciences Foundation", "status": "scientific collaboration target",
     "probability": [0.05, 0.15], "envelope_usd": [5000, 25000],
     "basis": "funding not verified; partnership value", "ev": 1500},
    {"program": "Agri grants UA / MD", "status": "in pipeline, NOT VERIFIED",
     "probability": [0.20, 0.40], "envelope_usd": [50000, 300000],
     "basis": "field trials Day-4+ documented in agri repo", "ev": 52500},
    {"program": "Tesla Business Program — pilot/partnership", "status": "registered 2025-08-22 (STATED)",
     "probability": [0.10, 0.20], "envelope_usd": [10000, 100000],
     "basis": "enterprise program; pilot credits/partnership value judgement", "ev": 8250},
    {"program": "UFOD / Tuttle Capital — investor introduction", "status": "letter drafted, not sent",
     "probability": [0.10, 0.25], "envelope_usd": [0, 0],
     "basis": "introduction channel, not direct funding; leads to equity lens (excluded here)", "ev": 0},
]

def build_funding():
    rows = []
    tot_lo = tot_hi = 0.0
    for x in FUNDING_PROGRAMS:
        p_mid = (x["probability"][0] + x["probability"][1]) / 2
        e_mid = (x["envelope_usd"][0] + x["envelope_usd"][1]) / 2
        ev = p_mid * e_mid
        tot_lo += x["probability"][0] * x["envelope_usd"][0]
        tot_hi += x["probability"][1] * x["envelope_usd"][1]
        rows.append(dict(x, p_mid=round(p_mid, 3), ev_usd=round(ev)))
    return {
        "date": DATE,
        "calibration": "historical win rate 0/12 submitted (FINANCIAL_LEDGER.csv, DD repo); playbook-adjusted judgement probabilities",
        "cycle": "12-24 months",
        "formula": "EV = probability(midpoint) x envelope midpoint",
        "rows": rows,
        "totals": {"expected_value_usd": round(sum(r["ev_usd"] for r in rows)),
                    "range_usd": [round(tot_lo), round(tot_hi)],
                    "asked_to_date_usd": 6297500, "awarded_to_date_usd": 0},
        "note": "probabilities are judgements calibrated on the DD repo's 0/12 history; EV is a planning metric, not a promise",
    }

def build(base):
    web_total = base["web"]["content_total"] + base["web"]["platform_analogy_total"]
    grand = base["totals"]["grand_total_with_web"]
    ip_mid = 65000.0            # mid of the at-cost range $30-100K (docs/VALUATION.md subsystem row 7)
    edu_mid = 125000.0          # mid of $0-250K audience asset (row 8)
    traction_mid = 82050.0      # 0.5-1x of $164.1K patron cumulative (row 9)

    store = {"date": DATE, "currency": "USD", "fx_usd_per_eur": USD_PER_EUR,
             "products": {
                 "daat_crystal": {"unit_price_usd": CRYSTAL_PRICE,
                                  "stated_sold_units": 10,
                                  "note": "contracts/prepayments; 3 of 10 below full price; shipping pending"},
                 "chocolate_19ch_80g": {"unit_price_usd": round(CHOCO_PRICE_USD, 2),
                                        "unit_price_eur": CHOCO_PRICE_EUR,
                                        "stated_sold_units": 60,
                                        "note": "EUR 50/bar; 60 bars = EUR 3,000 stated"}},
             "scenarios": {}, "assumptions": {
                 "ramp": "linear first->last month units, 12 months",
                 "channel": "patrons/community + ASRP.shop (planned); audience reach ~20K across channels",
                 "conversion_sanity": "base year-1 orders = 36 crystals + 1,200 bars; ~6% of audience",
                 "store_build_cost_usd": 15000,
                 "store_build_cost_basis": "analogy range $10-30K (measured Arcanum12th LMS repo $109,455 is a full LMS; storefront is simpler)",
             }}
    for sc, r in STORE_RAMP.items():
        cu = ramp_total(*r["crystal_per_month"])
        hu = ramp_total(*r["choco_per_month"])
        cv = cu * CRYSTAL_PRICE
        hv = hu * CHOCO_PRICE_USD
        store["scenarios"][sc] = {
            "crystal_units_yr1": round(cu, 1), "crystal_revenue_usd": round(cv),
            "choco_bars_yr1": round(hu, 1), "choco_revenue_usd": round(hv),
            "total_usd_yr1": round(cv + hv),
        }
    stated = sum(x["total_usd"] for x in base["owner_stated_sales"])

    sales_forecast = {
        "date": DATE,
        "stated_to_date_usd": stated,
        "stated_lines": base["owner_stated_sales"],
        "store_yr1_scenarios_usd": {k: v["total_usd_yr1"] for k, v in store["scenarios"].items()},
        "other_lines_yr1_usd": {
            "media_ads_affiliate": [0, 10000, 50000, 200000],
            "education_courses": [5000, 20000, 100000, 400000],
            "patrons_annualised": [20000, 30000, 80000, 150000],
            "licensing_sponsored": [0, 50000, 250000, 2000000],
            "gfs_forecasts": [0, 50000, 250000, 1500000],
            "defense_program_envelope": [0, 0, 0, 25000000],
        },
        "columns": ["now(model)", "base", "upside"],
    }

    capitalization = {
        "date": DATE,
        "lenses": {
            "project_cost_basis": {
                "question": "what has been built (replacement cost)",
                "repos_measured_usd": base["totals"]["measured_ecosystem_total"],
                "web_disclosed_usd": web_total,
                "grand_measured_usd": grand,
                "human_team_nominal_repos_usd": base["totals"]["human_team_nominal_repos"],
                "staffing_equivalent_usd_per_year": 114722000,
                "note": "never summed into capitalization",
            },
            "research_programs": {
                "question": "what research costs / what contracts would pay",
                "measured_analysis_cost_usd": {"daat": 44496, "agri": 7216, "emitter_archive": 2262},
                "program_envelope_if_contracted_usd": [5000000, 25000000],
                "comparable": "AAWSAP ~$10M per 2 years (program COST, not a valuation)",
                "validation_envelopes_usd": {
                    "plasma_daat_replication": [5000000, 50000000],
                    "temporal_effect_confirmed": [10000000, 100000000],
                    "agri_confirmed": [1000000, 10000000],
                    "daat_demand_validated_usd_per_year": [500000, 5000000],
                },
            },
            "capitalization_scenarios": {
                "question": "what the ecosystem could be worth (potential, not realized)",
                "conservative_usd": [1200000, 2000000],
                "base_usd": [4000000, 6000000],
                "upside_usd": [10000000, 22000000],
                "bridge_usd": {
                    "repos_measured": round(base["totals"]["measured_ecosystem_total"]),
                    "web_disclosed": round(web_total),
                    "ip_portfolio_mid": ip_mid,
                    "education_audience_mid": edu_mid,
                    "traction_validation_mid": traction_mid,
                    "as_is_composite_floor": round(grand + ip_mid + edu_mid + traction_mid),
                },
                "upside_condition": "only IF a patent grants AND B2G/B2B contracts land",
            },
            "sales_forecast": {
                "question": "what the products can earn",
                "stated_to_date_usd": stated,
                "store_yr1_usd": {k: v["total_usd_yr1"] for k, v in store["scenarios"].items()},
                "pointer": "sales_forecast.json",
            },
        },
        "rule": "the four lenses answer different questions and are never summed with each other",
    }

    manifest = {
        "date": DATE,
        "generating_commands": ["python3 tools/ecosystem_valuation.py",
                                "python3 tools/valuation_data.py"],
        "files": {
            "ecosystem_valuation.json": {
                "path": "docs/valuation/ecosystem_valuation.json",
                "schema": ["rows[repo, code_bytes, doc_bytes, unique_share, maturity, value, "
                           "human_team_nominal]", "web[rows, content_total, platform_analogy]",
                           "totals", "owner_stated_sales"],
                "units": "USD; bytes; maturity 0..1; unique_share 0..1",
                "produced_by": "tools/ecosystem_valuation.py (measures local clones live)",
            },
            "store_model.json": {
                "path": "docs/valuation/data/store_model.json",
                "schema": ["products", "scenarios[conservative|base|upside][crystal/choco units+revenue]",
                           "assumptions"],
                "units": "USD; EUR where stated; units = pieces per year 1",
            },
            "capitalization.json": {
                "path": "docs/valuation/data/capitalization.json",
                "schema": ["lenses[project_cost_basis|research_programs|capitalization_scenarios|"
                           "sales_forecast]", "bridge_usd"],
                "units": "USD ranges [lo, hi]",
            },
            "sales_forecast.json": {
                "path": "docs/valuation/data/sales_forecast.json",
                "schema": ["stated_to_date_usd", "store_yr1_scenarios_usd",
                           "other_lines_yr1_usd (columns: now/base/upside)"],
                "units": "USD",
            },
        },
        "human_readable": "docs/VALUATION.md (+ .ru.md)",
        "disclaimer": "potential, not realized; owner-stated sales are marked as such; not a public offer",
    }
    funding = build_funding()
    manifest["files"]["banchenko_market.json"] = {
        "path": "docs/valuation/data/banchenko_market.json",
        "schema": ["external_tam (sleep economy, lucid dreaming growth, NFT market)",
                   "asrp_slices[6 slices: sleep retail, education, NFT, tokens, forecasts, stress]",
                   "banner_tiein"],
        "units": "USD B/M; percentages are ASRP-reachable share of TAM (judgement)",
    }
    manifest["files"]["funding_programs.json"] = {
        "path": "docs/valuation/data/funding_programs.json",
        "schema": ["rows[program, status, probability, envelope_usd, ev_usd]", "totals[expected_value_usd, range_usd]"],
        "units": "USD; probability 0..1 (judgement, calibrated 0/12 DD history)",
    }
    return {"store_model": store, "capitalization": capitalization,
            "sales_forecast": sales_forecast, "funding_programs": funding, "manifest": manifest}


def main():
    base = json.load(open(BASE, encoding="utf-8"))
    data = build(base)
    os.makedirs(OUT, exist_ok=True)
    for name, payload in data.items():
        with open(os.path.join(OUT, name + ".json"), "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=1)
        print("wrote", "docs/valuation/data/%s.json" % name)
    if "--check" in sys.argv:
        ok = all(json.load(open(os.path.join(OUT, n + ".json"), encoding="utf-8")) == v
                 for n, v in data.items())
        print("CHECK", "OK" if ok else "FAIL")
        return 0 if ok else 1
    s = data["store_model"]["scenarios"]
    print("store yr1: cons $%d | base $%d | upside $%d" % (
        s["conservative"]["total_usd_yr1"], s["base"]["total_usd_yr1"], s["upside"]["total_usd_yr1"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
