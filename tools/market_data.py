#!/usr/bin/env python3
"""Market registers: schema, loader and validator (standard library only).

    python3 tools/market_data.py            validate the committed CSV registers (exit 1 on error)
    python3 tools/market_data.py --ingest   rebuild the registers from reports/market_staging/*.jsonl
                                            (the staging folder is a local working area, not in git)

Registers (docs/market/data/):
    MARKET_REGISTRY.csv       one row per market: id, EN/RU name, group, tier, ASRP component
    MARKET_SOURCE_CACHE.csv   one row per figure: value, unit, basis, scope, URL, locator, dates,
                              verbatim quote, access mode, status
    MARKET_PLAYERS.csv        key players with one sourced fact each
    MARKET_GAPS.csv           what was sought and not established; repository claims not confirmed
    MARKET_VIEWS.csv          sourced opposing positions (bull / bear / mixed) per market, each with a quote
    MARKET_REPO_CLAIMS.csv    figures the repository itself states, with the market and the result of their check

Rules enforced by `validate()` (see docs/market/MARKET_METHODOLOGY.md):
    * status is from the vocabulary; basis is from the vocabulary; market_id exists in the registry;
    * a row with a value has a URL, a locator or section, a retrieval date and a verbatim quote;
    * the quote contains the digits of the value as printed (value_text);
    * VERIFIED needs access = full_page_read or pdf_read and a source that is not press / agency;
    * UNKNOWN and NOT DISCLOSED rows carry no value;
    * the tag columns hold vocabulary values: event_type (figures, views), level (figures),
      outcome + outcome_row (players), market_id + check_result + check_rows (repository claims);
      outcome_row and check_rows must name rows that exist.
"""
import csv
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "docs", "market", "data")
STAGING = os.path.join(ROOT, "reports", "market_staging")

STATUSES = ["VERIFIED", "SECONDARY", "DERIVED — COMPATIBLE DENOMINATOR", "THIRD-PARTY ESTIMATE", "PUBLIC BUT OLD",
            "CONTRACTUAL", "NOT DISCLOSED", "NOT COMPARABLE", "UNKNOWN"]
BASES = ["market_size_estimate", "forecast", "growth_rate", "company_revenue", "segment_revenue", "gmv_or_volume",
         "funding_raised", "investment_flow", "budget", "production_volume", "count", "price", "share", "other"]
# Controlled tag columns (appended after the original columns; see docs/market/MARKET_METHODOLOGY.md §2a).
EVENT_TYPES = ["enforcement_order", "settlement", "warning_letter", "rule", "approval", "court_ruling", "insolvency", "none"]
LEVELS = ["market", "segment", "company", "programme", "product", "other"]
OUTCOMES = ["profitable", "loss_making", "bankrupt_or_ch11", "acquired", "restructuring", "write_down", "wound_down",
            "operating_no_accounts", "acquisition_agreed", "unknown"]
CHECK_RESULTS = ["contradicted", "unconfirmed", "consistent", "not_comparable", "not_checked"]
# Value a merge or ingest gives a new row that nobody has tagged yet.
TAG_DEFAULTS = {"event_type": "none", "level": "other", "outcome": "unknown", "outcome_row": ""}

FIG_COLS = ["id", "market_id", "entity", "metric", "value", "value_low", "value_high", "value_text", "unit", "period",
            "basis", "scope", "source_url", "publisher", "source_type", "source_locator", "source_date",
            "retrieved_date", "quote", "access", "status", "notes", "event_type", "level"]
PLAYER_COLS = ["id", "market_id", "player", "country", "role", "listed_in_target_markets", "fact", "source_url",
               "source_locator", "source_date", "retrieved_date", "quote", "status", "notes", "outcome", "outcome_row"]
GAP_COLS = ["id", "market_id", "sought", "tried", "result", "notes"]
VIEW_COLS = ["id", "market_id", "stance", "who", "who_type", "claim", "source_url", "source_locator", "source_date",
             "retrieved_date", "quote", "status", "notes", "event_type"]
CLAIM_COLS = ["id", "file", "claim_quote", "value", "value_low", "value_high", "unit", "repo_status", "market_id",
              "check_result", "check_rows", "notes"]
STANCES = ["bull", "bear", "mixed"]
REG_COLS = ["market_id", "group", "tier", "name_en", "name_ru", "asrp_component", "repo_source", "headline_row"]
NOT_PRIMARY = ("press", "research_agency")
WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(name, cols, rows):
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, name), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: _cell(r.get(c)) for c in cols})


def _cell(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float) and v == int(v) and abs(v) < 1e15:
        return str(int(v))
    return re.sub(r"\s+", " ", str(v)).strip()


def num(row):
    """Numeric value of a figure row, or None."""
    try:
        return float(row["value"])
    except (TypeError, ValueError):
        return None


def figures():
    return {r["id"]: r for r in load("MARKET_SOURCE_CACHE.csv")}


ACCOUNTS = "MARKET_COMPANY_ACCOUNTS.csv"     # bulk company financials read from the SEC XBRL company-facts data


def accounts():
    """Rows of the company accounts register (same columns as the figure register); [] when the file is absent."""
    return load(ACCOUNTS) if os.path.exists(os.path.join(DATA, ACCOUNTS)) else []


def _digits(s):
    return re.sub(r"[^0-9]", "", s or "")


def quote_has_value(row):
    """True when the digits of the printed value occur in the quote (separators ignored)."""
    q = _digits(row.get("quote"))
    text = (row.get("value_text") or "").lower()
    if not re.search(r"\d", text):          # a fact stated in words: a number word or the wording itself
        ql = (row.get("quote") or "").lower()
        words = [w for w in WORDS if re.search(r"\b%s\b" % w, text)]
        return any(re.search(r"\b%s\b" % w, ql) for w in words) if words else row.get("value", "") == ""
    for cand in (row.get("value_text"), row.get("value")):
        for token in re.findall(r"\d[\d.,  ]*\d|\d", cand or ""):
            d = _digits(token)
            if d and d in q:
                return True
    return False


def validate(verbose=True):
    errs, warns = [], []
    reg = {r["market_id"] for r in load("MARKET_REGISTRY.csv")}
    figs = load("MARKET_SOURCE_CACHE.csv")
    seen = set()
    acc_rows = accounts()
    acc_ids = {r["id"] for r in acc_rows}
    for r in figs + acc_rows:
        i = r["id"]
        if i in acc_ids and r["status"] != "VERIFIED":
            errs.append("%s: company accounts row must be VERIFIED" % i)
        if i in seen:
            errs.append("%s: duplicate id" % i)
        seen.add(i)
        if r["market_id"] not in reg:
            errs.append("%s: unknown market_id %r" % (i, r["market_id"]))
        if r["status"] not in STATUSES:
            errs.append("%s: status %r not in vocabulary" % (i, r["status"]))
        if r["basis"] not in BASES:
            errs.append("%s: basis %r not in vocabulary" % (i, r["basis"]))
        if r.get("event_type") not in EVENT_TYPES:
            errs.append("%s: event_type %r not in vocabulary" % (i, r.get("event_type")))
        if r.get("level") not in LEVELS:
            errs.append("%s: level %r not in vocabulary" % (i, r.get("level")))
        has_value = r["value"] != "" or r["value_text"] != ""
        if r["status"] in ("UNKNOWN", "NOT DISCLOSED"):
            if r["value"] != "":
                errs.append("%s: %s row must not carry a value" % (i, r["status"]))
            continue
        if has_value:
            for c in ("source_url", "retrieved_date", "quote"):
                if not r[c]:
                    errs.append("%s: value without %s" % (i, c))
            if not r["source_locator"]:
                warns.append("%s: no page/section locator" % i)
            if r["quote"] and not quote_has_value(r):
                errs.append("%s: quote does not contain the value %r" % (i, r["value_text"] or r["value"]))
        if r["status"] == "VERIFIED":
            if r["access"] not in ("full_page_read", "pdf_read"):
                errs.append("%s: VERIFIED with access=%r" % (i, r["access"]))
            if r["source_type"] in NOT_PRIMARY:
                errs.append("%s: VERIFIED from a %s source" % (i, r["source_type"]))
    fig_by = {r["id"]: r for r in figs}
    players = load("MARKET_PLAYERS.csv")
    player_by = {r["id"]: r for r in players}
    derived = {r["id"] for r in load("MARKET_DERIVED.csv")} if os.path.exists(os.path.join(DATA, "MARKET_DERIVED.csv")) else set()
    gaps = load("MARKET_GAPS.csv")
    for r in players:
        if r["market_id"] not in reg:
            errs.append("%s: unknown market_id %r" % (r["id"], r["market_id"]))
        if r["status"] in ("VERIFIED", "SECONDARY") and not (r["source_url"] and r["quote"]):
            errs.append("%s: player fact without URL or quote" % r["id"])
        o, ref = r.get("outcome"), r.get("outcome_row", "")
        if o not in OUTCOMES:
            errs.append("%s: outcome %r not in vocabulary" % (r["id"], o))
        elif o == "unknown":
            if ref:
                errs.append("%s: outcome unknown but outcome_row %r given" % (r["id"], ref))
        elif not ref:
            errs.append("%s: outcome %s without outcome_row" % (r["id"], o))
        elif ref in fig_by:
            if not fig_by[ref]["quote"]:
                errs.append("%s: outcome_row %s has no quote" % (r["id"], ref))
        elif ref in player_by:
            if not player_by[ref]["quote"]:
                errs.append("%s: outcome_row %s has no quote" % (r["id"], ref))
        elif ref not in derived and ref not in {a["id"] for a in accounts()}:
            errs.append("%s: outcome_row %r is not a figure, derived, player or company-accounts row" % (r["id"], ref))
    for r in gaps:
        if r["market_id"] not in reg and r["market_id"] != "all":
            errs.append("%s: unknown market_id %r" % (r["id"], r["market_id"]))
    view_ids = set()
    if os.path.exists(os.path.join(DATA, "MARKET_VIEWS.csv")):
        for r in load("MARKET_VIEWS.csv"):
            view_ids.add(r["id"])
            if r["market_id"] not in reg:
                errs.append("%s: unknown market_id %r" % (r["id"], r["market_id"]))
            if r["stance"] not in STANCES:
                errs.append("%s: stance %r not in vocabulary" % (r["id"], r["stance"]))
            if r["status"] not in ("VERIFIED", "SECONDARY"):
                errs.append("%s: view status %r" % (r["id"], r["status"]))
            if not (r["source_url"] and r["quote"] and r["who"]):
                errs.append("%s: view without holder, URL or quote" % r["id"])
            if r.get("event_type") not in EVENT_TYPES:
                errs.append("%s: event_type %r not in vocabulary" % (r["id"], r.get("event_type")))
    checkable = set(fig_by) | derived | {g["id"] for g in gaps} | view_ids
    for c in load("MARKET_REPO_CLAIMS.csv"):
        i = c["id"]
        mids = [m.strip() for m in (c.get("market_id") or "").split(";")]
        if mids == ["n/a"]:
            if not c.get("notes"):
                errs.append("%s: market_id n/a without a reason in notes" % i)
        else:
            for m in mids:
                if m not in reg:
                    errs.append("%s: unknown market_id %r" % (i, m))
        if c.get("check_result") not in CHECK_RESULTS:
            errs.append("%s: check_result %r not in vocabulary" % (i, c.get("check_result")))
        rows = [x.strip() for x in (c.get("check_rows") or "").split(";") if x.strip()]
        if not rows and c.get("check_result") != "not_checked":
            errs.append("%s: check_result %s without check_rows" % (i, c.get("check_result")))
        for x in rows:
            if x not in checkable:
                errs.append("%s: check_rows names unknown row %r" % (i, x))
    covered = {r["market_id"] for r in figs} | {r["market_id"] for r in gaps}
    for m in sorted(reg - covered):
        errs.append("market %s has neither a figure nor a recorded gap" % m)
    if verbose:
        for w in warns:
            print("WARN", w)
        for e in errs:
            print("ERROR", e)
        print("figures=%d errors=%d warnings=%d" % (len(figs), len(errs), len(warns)))
    return errs


def _jsonl(pattern):
    out = []
    for p in sorted(glob.glob(os.path.join(STAGING, pattern))):
        for n, line in enumerate(open(p, encoding="utf-8"), 1):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError as e:
                    raise SystemExit("%s:%d: %s" % (p, n, e))
    return out


def with_tags(name, rows, tag_cols):
    """Carry the tag columns of rows already in `name` over to `rows` (matched by id); a new row gets TAG_DEFAULTS."""
    old = {r["id"]: r for r in load(name)} if os.path.exists(os.path.join(DATA, name)) else {}
    for r in rows:
        for c in tag_cols:
            if not r.get(c):
                r[c] = old.get(r.get("id"), {}).get(c) or TAG_DEFAULTS[c]
    return rows


def ingest():
    save("MARKET_SOURCE_CACHE.csv", FIG_COLS, with_tags("MARKET_SOURCE_CACHE.csv", _jsonl("R*_figures.jsonl"), ("event_type", "level")))
    save("MARKET_PLAYERS.csv", PLAYER_COLS, with_tags("MARKET_PLAYERS.csv", _jsonl("R*_players.jsonl"), ("outcome", "outcome_row")))
    save("MARKET_GAPS.csv", GAP_COLS, _jsonl("R*_gaps.jsonl"))


if __name__ == "__main__":
    if "--ingest" in sys.argv:
        ingest()
    sys.exit(1 if validate() else 0)
