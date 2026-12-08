#!/usr/bin/env python3
"""Cross-market evidence matrix: one row per market, every cell counted from the registers.

    python3 tools/market_matrix.py               rebuild docs/market/data/MARKET_MATRIX.csv
    python3 tools/market_matrix.py --print en    print the matrix as a Markdown table (English)
    python3 tools/market_matrix.py --print ru    same, Russian labels (status words stay in English)
    python3 tools/market_matrix.py --print defs-en | defs-ru
                                                 print the column definitions as a methodology section

The matrix describes the evidence; it does not rate the markets. There is no score, no weight and no ranking.
Every cell is a count, a list of register ids, a register field copied as is, or a ratio already computed
in MARKET_DERIVED.csv. The only ordinal column (`size_class`) is an explicit rule on `basis` and `status`.
Free-text fields (scope, notes, fact, claim, sought) are never read to classify anything; the classifications used
(`event_type`, `level`, `outcome`, `check_result`) are controlled tag columns of the registers, validated by
tools/market_data.py and copied here as counts.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import market_data as md  # noqa: E402

OUT = "MARKET_MATRIX.csv"
PRIMARY_STATUSES = ("VERIFIED", "PUBLIC BUT OLD")
REG_SOURCE_TYPES = ("regulator",)            # MARKET_SOURCE_CACHE.source_type
REG_WHO_TYPES = ("regulator", "court")       # MARKET_VIEWS.who_type
# MARKET_GAPS.result is free-ish text; the matrix fixes its reading here and fails on any value not listed.
GAP_OPEN = ("UNKNOWN", "SECONDARY only", "UNCONFIRMED", "NOT DISCLOSED", "NOT DISCLOSED / UNKNOWN", "PARTLY CLOSED",
            "PUBLIC BUT OLD")
GAP_RESOLVED = ("CLOSED", "CLOSED (see gaps_closed)", "CONFIRMED with caveat", "CONTRADICTED", "n/a")
CLAIM_ID = re.compile(r"\bC\d{2}\b")
ROW_ID = re.compile(r"\bR\d{1,2}-\d{3}\b")

MATRIX_COLUMNS = {
    "market_id": "Market id from MARKET_REGISTRY.csv (registry order).",
    "group": "Registry `group` (vertical / ecosystem), copied.",
    "tier": "Registry `tier` (core / context), copied.",
    "headline_row": "Registry `headline_row`: the anchor figure chosen for the market.",
    "headline_basis": "`basis` of the headline row in MARKET_SOURCE_CACHE.csv.",
    "headline_status": "`status` of the headline row.",
    "size_class": "Rule: `VERIFIED` if at least one figure row of the market has basis market_size_estimate and status "
                  "VERIFIED or PUBLIC BUT OLD; `non-primary only` if such rows exist but none has those statuses; `none` if "
                  "the market has no market_size_estimate row.",
    "size_rows": "Figure rows with basis market_size_estimate.",
    "size_publishers": "Distinct `publisher` strings among those rows (a relayed figure counts under its relaying publisher).",
    "size_rows_v_s_t": "Those rows by status: VERIFIED / SECONDARY / THIRD-PARTY ESTIMATE (PUBLIC BUT OLD counted with VERIFIED).",
    "size_spread_rows": "DERIVED rows of the market in MARKET_DERIVED.csv with unit `x` whose inputs are exactly two "
                        "market_size_estimate rows of the market with identical `period` and `unit` (the pairing by scope is "
                        "the one written into tools/market_derive.py).",
    "size_spread_max_x": "Largest value among size_spread_rows; otherwise `n/a:` and the reason.",
    "size_spread_unpaired": "Groups of market_size_estimate rows with identical `period` and `unit` from two or more publishers "
                            "and no spread row; ids only, because scope is free text and is not compared by the script.",
    "fig_rows": "All figure rows of the market in MARKET_SOURCE_CACHE.csv.",
    "fig_verified": "Figure rows with status VERIFIED.",
    "fig_secondary": "Figure rows with status SECONDARY.",
    "fig_third_party": "Figure rows with status THIRD-PARTY ESTIMATE.",
    "fig_old_or_nd": "Figure rows with status PUBLIC BUT OLD or NOT DISCLOSED.",
    "primary_source_pct": "Percentage of figure rows whose `source_type` is neither press nor research_agency (one decimal).",
    "gaps_total": "Rows of MARKET_GAPS.csv for the market (rows with market_id `all` are not counted).",
    "gaps_open": "Gap rows whose `result` is one of: " + ", ".join(GAP_OPEN) + ".",
    "gaps_contradicted": "Gap rows with result CONTRADICTED (a statement checked and found wrong).",
    "gaps_unconfirmed": "Gap rows with result UNCONFIRMED.",
    "growth_rows_v_s_t": "Figure rows with basis growth_rate and a value, by status V / S / T as above (all levels together; "
                         "see growth_rows_by_level).",
    "growth_rows_by_level": "The same growth rows by the register's `level` tag: market / segment / company / other (product, "
                            "programme and other together).",
    "forecast_rows": "Figure rows with basis forecast.",
    "primary_series": "Groups of VERIFIED or PUBLIC BUT OLD rows with a numeric value sharing `entity`, `basis` and `unit` "
                      "and having two or more distinct `period` values.",
    "longest_series_ids": "Ids of the group in primary_series with the most distinct periods (ties: the group whose first id "
                          "sorts first); `none` if there is no group.",
    "reg_fig_rows": "Figure rows with source_type regulator.",
    "reg_view_rows": "View rows (MARKET_VIEWS.csv) with who_type regulator or court.",
    "reg_player_rows": "Player rows (MARKET_PLAYERS.csv) with role regulator.",
    "events_enforcement": "Figure and view rows whose `event_type` is enforcement_order, settlement or warning_letter. Rows are "
                          "counted, not distinct events: one order quoted in two rows counts twice.",
    "events_court": "Figure and view rows with event_type court_ruling.",
    "events_rule": "Figure and view rows with event_type rule (a statute, regulation, rulebook, final or proposed rule, or a "
                   "regulator's published guidance).",
    "events_approval": "Figure and view rows with event_type approval (a product, study or venue authorised by a regulator).",
    "events_insolvency": "Figure and view rows with event_type insolvency (bankruptcy, Chapter 11, administration).",
    "views_bull": "View rows with stance bull.",
    "views_mixed": "View rows with stance mixed.",
    "views_bear": "View rows with stance bear.",
    "players": "Player rows of the market.",
    "players_named": "Player rows with listed_in_target_markets = yes.",
    "players_status_unknown": "Player rows with status UNKNOWN.",
    "players_outcome": "Player rows by `outcome`: profitable / loss_making / failed (bankrupt_or_ch11 + wound_down) / other event "
                       "(acquired + restructuring + write_down + acquisition_agreed + operating_no_accounts: trading, no public accounts) / unknown. An outcome other than unknown is set only where a "
                       "register row's verbatim quote states it (`outcome_row`).",
    "players_outcome_rows": "Player rows with an outcome other than unknown, as player id:outcome:evidence row; `none` otherwise.",
    "verif_checks": "Rows of MARKET_VERIFICATION_LOG.csv for the market (both rounds; figures and views).",
    "verif_downgraded": "Verification rows whose `action` begins with 'downgraded'.",
    "claims": "Repository claim ids (C…) that occur in a formula of a MARKET_DERIVED.csv row of the market; `none` otherwise.",
    "claim_rows": "Those MARKET_DERIVED.csv rows as id:kind (CLAIM CHECK or SCENARIO); `none` otherwise.",
    "claim_repo_status": "`repo_status` of each claim in MARKET_REPO_CLAIMS.csv, as id:status.",
    "claims_check": "Claims whose `market_id` in MARKET_REPO_CLAIMS.csv names the market, as id:check_result (contradicted, "
                    "unconfirmed, consistent, not_comparable, not_checked); `none` otherwise. The result is copied from the "
                    "register, which takes it from the derived rows, gaps and the hub's Discrepancies section.",
}

MATRIX_COLUMNS_RU = {
    "market_id": "Идентификатор рынка из MARKET_REGISTRY.csv (в порядке реестра).",
    "group": "Поле `group` реестра (vertical / ecosystem), как есть.",
    "tier": "Поле `tier` реестра (core / context), как есть.",
    "headline_row": "Поле `headline_row` реестра: опорная цифра рынка.",
    "headline_basis": "`basis` опорной строки в MARKET_SOURCE_CACHE.csv.",
    "headline_status": "`status` опорной строки.",
    "size_class": "Правило: `VERIFIED`, если у рынка есть строка с basis market_size_estimate и статусом VERIFIED или PUBLIC "
                  "BUT OLD; `non-primary only`, если такие строки есть, но ни одна не имеет этих статусов; `none`, если строк "
                  "market_size_estimate нет.",
    "size_rows": "Строки цифр с basis market_size_estimate.",
    "size_publishers": "Число различных значений `publisher` среди этих строк (пересказанная цифра считается за пересказавшего издателя).",
    "size_rows_v_s_t": "Эти строки по статусам: VERIFIED / SECONDARY / THIRD-PARTY ESTIMATE (PUBLIC BUT OLD считается с VERIFIED).",
    "size_spread_rows": "Строки DERIVED рынка в MARKET_DERIVED.csv с единицей `x`, вводные которых — ровно две строки "
                        "market_size_estimate этого рынка с одинаковыми `period` и `unit` (сопоставление по охвату — то, что "
                        "записано в tools/market_derive.py).",
    "size_spread_max_x": "Наибольшее значение среди size_spread_rows; иначе `n/a:` и причина.",
    "size_spread_unpaired": "Группы строк market_size_estimate с одинаковыми `period` и `unit` от двух и более издателей без "
                            "строки разброса; только идентификаторы, потому что охват — свободный текст и скрипт его не сравнивает.",
    "fig_rows": "Все строки цифр рынка в MARKET_SOURCE_CACHE.csv.",
    "fig_verified": "Строки цифр со статусом VERIFIED.",
    "fig_secondary": "Строки цифр со статусом SECONDARY.",
    "fig_third_party": "Строки цифр со статусом THIRD-PARTY ESTIMATE.",
    "fig_old_or_nd": "Строки цифр со статусом PUBLIC BUT OLD или NOT DISCLOSED.",
    "primary_source_pct": "Доля (%) строк цифр, у которых `source_type` — не press и не research_agency (один знак после запятой).",
    "gaps_total": "Строки MARKET_GAPS.csv по рынку (строки с market_id `all` не считаются).",
    "gaps_open": "Строки пробелов с `result` из списка: " + ", ".join(GAP_OPEN) + ".",
    "gaps_contradicted": "Строки пробелов с результатом CONTRADICTED (утверждение проверено и оказалось неверным).",
    "gaps_unconfirmed": "Строки пробелов с результатом UNCONFIRMED.",
    "growth_rows_v_s_t": "Строки цифр с basis growth_rate и значением, по статусам V / S / T (все уровни вместе; см. "
                         "growth_rows_by_level).",
    "growth_rows_by_level": "Те же строки роста по тегу реестра `level`: market / segment / company / other (product, programme "
                            "и other вместе).",
    "forecast_rows": "Строки цифр с basis forecast.",
    "primary_series": "Группы строк VERIFIED или PUBLIC BUT OLD с числовым значением и одинаковыми `entity`, `basis` и `unit`, "
                      "у которых не менее двух различных `period`.",
    "longest_series_ids": "Идентификаторы группы из primary_series с наибольшим числом периодов (при равенстве — группа, чей "
                          "первый идентификатор идёт раньше); `none`, если групп нет.",
    "reg_fig_rows": "Строки цифр с source_type regulator.",
    "reg_view_rows": "Строки точек зрения (MARKET_VIEWS.csv) с who_type regulator или court.",
    "reg_player_rows": "Строки игроков (MARKET_PLAYERS.csv) с role regulator.",
    "events_enforcement": "Строки цифр и точек зрения с `event_type` enforcement_order, settlement или warning_letter. "
                          "Считаются строки, а не отдельные события: одно предписание, процитированное в двух строках, "
                          "считается дважды.",
    "events_court": "Строки цифр и точек зрения с event_type court_ruling.",
    "events_rule": "Строки цифр и точек зрения с event_type rule (закон, регламент, свод правил, окончательное или "
                   "предлагаемое правило, опубликованное руководство регулятора).",
    "events_approval": "Строки цифр и точек зрения с event_type approval (продукт, исследование или площадка, разрешённые "
                       "регулятором).",
    "events_insolvency": "Строки цифр и точек зрения с event_type insolvency (банкротство, Chapter 11, внешнее управление).",
    "views_bull": "Строки точек зрения со stance bull.",
    "views_mixed": "Строки точек зрения со stance mixed.",
    "views_bear": "Строки точек зрения со stance bear.",
    "players": "Строки игроков рынка.",
    "players_named": "Строки игроков с listed_in_target_markets = yes.",
    "players_status_unknown": "Строки игроков со статусом UNKNOWN.",
    "players_outcome": "Строки игроков по `outcome`: profitable / loss_making / failed (bankrupt_or_ch11 + wound_down) / "
                       "другое событие (acquired + restructuring + write_down + acquisition_agreed + operating_no_accounts: trading, no public accounts) / unknown. Значение, отличное от unknown, "
                       "ставится только там, где его называет дословная цитата строки реестра (`outcome_row`).",
    "players_outcome_rows": "Строки игроков с outcome, отличным от unknown, в виде id игрока:outcome:строка-основание; иначе `none`.",
    "verif_checks": "Строки MARKET_VERIFICATION_LOG.csv по рынку (оба раунда; цифры и точки зрения).",
    "verif_downgraded": "Строки проверки, у которых `action` начинается с 'downgraded'.",
    "claims": "Идентификаторы заявлений репозитория (C…), входящие в формулу строки MARKET_DERIVED.csv этого рынка; иначе `none`.",
    "claim_rows": "Эти строки MARKET_DERIVED.csv в виде id:kind (CLAIM CHECK или SCENARIO); иначе `none`.",
    "claim_repo_status": "`repo_status` каждого заявления из MARKET_REPO_CLAIMS.csv в виде id:статус.",
    "claims_check": "Заявления, у которых `market_id` в MARKET_REPO_CLAIMS.csv называет этот рынок, в виде id:check_result "
                    "(contradicted, unconfirmed, consistent, not_comparable, not_checked); иначе `none`. Результат скопирован "
                    "из реестра, который берёт его из производных строк, пробелов и раздела «Расхождения» хаба.",
}

COLS = list(MATRIX_COLUMNS)
# Cells that may legitimately read `none` / `n/a: …`; every other cell must be a number or a register value.
TEXT_OK = {"size_spread_rows", "size_spread_max_x", "size_spread_unpaired", "longest_series_ids", "claims", "claim_rows", "claim_repo_status",
           "players_outcome_rows", "claims_check"}
ENFORCEMENT = ("enforcement_order", "settlement", "warning_letter")
FAILED = ("bankrupt_or_ch11", "wound_down")
OTHER_EVENT = ("acquired", "restructuring", "write_down", "operating_no_accounts", "acquisition_agreed")


def _idkey(i):
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", i)]


def _ids(ids):
    return "; ".join(sorted(ids, key=_idkey)) if ids else "none"


def _vst(rows):
    c = collections.Counter(r["status"] for r in rows)
    return "%d / %d / %d" % (c["VERIFIED"] + c["PUBLIC BUT OLD"], c["SECONDARY"], c["THIRD-PARTY ESTIMATE"])


def build_rows():
    reg = md.load("MARKET_REGISTRY.csv")
    figs = md.load("MARKET_SOURCE_CACHE.csv")
    fb = {r["id"]: r for r in figs}
    gaps = md.load("MARKET_GAPS.csv")
    views = md.load("MARKET_VIEWS.csv")
    players = md.load("MARKET_PLAYERS.csv")
    derived = md.load("MARKET_DERIVED.csv")
    vlog = md.load("MARKET_VERIFICATION_LOG.csv")
    claims = {c["id"]: c for c in md.load("MARKET_REPO_CLAIMS.csv")}
    for g in gaps:
        if g["result"] not in GAP_OPEN + GAP_RESOLVED:
            raise SystemExit("%s: gap result %r is not in the matrix vocabulary (GAP_OPEN / GAP_RESOLVED)" % (g["id"], g["result"]))

    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for name, rows in (("figs", figs), ("gaps", gaps), ("views", views), ("players", players), ("derived", derived), ("vlog", vlog)):
        for r in rows:
            by[r["market_id"]][name].append(r)

    out = []
    for m in reg:
        mid = m["market_id"]
        b = by[mid]
        F = b["figs"]
        row = {"market_id": mid, "group": m["group"], "tier": m["tier"], "headline_row": m["headline_row"]}
        h = fb.get(m["headline_row"])
        if h is None:
            raise SystemExit("%s: headline row %r not in MARKET_SOURCE_CACHE.csv" % (mid, m["headline_row"]))
        row["headline_basis"], row["headline_status"] = h["basis"], h["status"]

        size = [r for r in F if r["basis"] == "market_size_estimate"]
        row["size_class"] = ("VERIFIED" if any(r["status"] in PRIMARY_STATUSES for r in size)
                             else "non-primary only" if size else "none")
        row["size_rows"] = len(size)
        row["size_publishers"] = len({r["publisher"] for r in size})
        row["size_rows_v_s_t"] = _vst(size)

        size_ids = {r["id"] for r in size}
        spreads, paired = [], set()
        for d in b["derived"]:
            ins = ROW_ID.findall(d["formula"])
            if d["kind"] != "DERIVED" or d["unit"] != "x" or len(set(ins)) != 2 or not set(ins) <= size_ids:
                continue
            a, c = fb[ins[0]], fb[ins[1]]
            if (a["period"], a["unit"]) == (c["period"], c["unit"]):
                spreads.append(d)
                paired |= set(ins)
        row["size_spread_rows"] = _ids([d["id"] for d in spreads]) if spreads else "none"
        if spreads:
            row["size_spread_max_x"] = max(spreads, key=lambda d: float(d["value"]))["value"]
        elif len(size) < 2:
            row["size_spread_max_x"] = "n/a: fewer than two size rows"
        else:
            other = [d["id"] for d in b["derived"] if d["kind"] == "DERIVED" and d["unit"] == "x"
                     and ROW_ID.findall(d["formula"]) and set(ROW_ID.findall(d["formula"])) <= size_ids]
            row["size_spread_max_x"] = ("n/a: %s pairs size rows whose period or unit fields differ" % ", ".join(other)
                                        if other else "n/a: no spread row derived")
        groups = collections.defaultdict(list)
        for r in size:
            if md.num(r) is not None:
                groups[(r["period"], r["unit"])].append(r)
        unpaired = []
        for k in sorted(groups):
            g = groups[k]
            if len({r["publisher"] for r in g}) >= 2 and not ({r["id"] for r in g} & paired):
                unpaired.append("(" + ", ".join(sorted((r["id"] for r in g), key=_idkey)) + ")")
        row["size_spread_unpaired"] = " ".join(unpaired) if unpaired else "none"

        st = collections.Counter(r["status"] for r in F)
        row["fig_rows"] = len(F)
        row["fig_verified"] = st["VERIFIED"]
        row["fig_secondary"] = st["SECONDARY"]
        row["fig_third_party"] = st["THIRD-PARTY ESTIMATE"]
        row["fig_old_or_nd"] = st["PUBLIC BUT OLD"] + st["NOT DISCLOSED"]
        prim = sum(1 for r in F if r["source_type"] not in md.NOT_PRIMARY)
        row["primary_source_pct"] = "%.1f" % (100.0 * prim / len(F)) if F else "0.0"

        G = b["gaps"]
        row["gaps_total"] = len(G)
        row["gaps_open"] = sum(1 for g in G if g["result"] in GAP_OPEN)
        row["gaps_contradicted"] = sum(1 for g in G if g["result"] == "CONTRADICTED")
        row["gaps_unconfirmed"] = sum(1 for g in G if g["result"] == "UNCONFIRMED")

        growth = [r for r in F if r["basis"] == "growth_rate" and (r["value"] or r["value_text"])]
        row["growth_rows_v_s_t"] = _vst(growth)
        lv = collections.Counter(r["level"] for r in growth)
        row["growth_rows_by_level"] = "%d / %d / %d / %d" % (lv["market"], lv["segment"], lv["company"],
                                                             len(growth) - lv["market"] - lv["segment"] - lv["company"])
        row["forecast_rows"] = sum(1 for r in F if r["basis"] == "forecast")
        ser = collections.defaultdict(list)
        for r in F:
            if r["status"] in PRIMARY_STATUSES and md.num(r) is not None:
                ser[(r["entity"], r["basis"], r["unit"])].append(r)
        ser = [sorted(v, key=lambda r: _idkey(r["id"])) for v in ser.values() if len({r["period"] for r in v}) >= 2]
        row["primary_series"] = len(ser)
        if ser:
            best = sorted(ser, key=lambda v: (-len({r["period"] for r in v}), _idkey(v[0]["id"])))[0]
            row["longest_series_ids"] = _ids([r["id"] for r in best])
        else:
            row["longest_series_ids"] = "none"

        V = b["views"]
        row["reg_fig_rows"] = sum(1 for r in F if r["source_type"] in REG_SOURCE_TYPES)
        row["reg_view_rows"] = sum(1 for v in V if v["who_type"] in REG_WHO_TYPES)
        row["reg_player_rows"] = sum(1 for p in b["players"] if p["role"] == "regulator")
        ev = collections.Counter(r["event_type"] for r in F + V)
        row["events_enforcement"] = sum(ev[e] for e in ENFORCEMENT)
        row["events_court"] = ev["court_ruling"]
        row["events_rule"] = ev["rule"]
        row["events_approval"] = ev["approval"]
        row["events_insolvency"] = ev["insolvency"]
        for s in ("bull", "mixed", "bear"):
            row["views_" + s] = sum(1 for v in V if v["stance"] == s)

        P = b["players"]
        row["players"] = len(P)
        row["players_named"] = sum(1 for p in P if p["listed_in_target_markets"] == "yes")
        row["players_status_unknown"] = sum(1 for p in P if p["status"] == "UNKNOWN")
        oc = collections.Counter(p["outcome"] for p in P)
        row["players_outcome"] = "%d / %d / %d / %d / %d" % (oc["profitable"], oc["loss_making"], sum(oc[o] for o in FAILED),
                                                             sum(oc[o] for o in OTHER_EVENT), oc["unknown"])
        tagged = [p for p in P if p["outcome"] != "unknown"]
        row["players_outcome_rows"] = ("; ".join("%s:%s:%s" % (p["id"], p["outcome"], p["outcome_row"])
                                                 for p in sorted(tagged, key=lambda p: _idkey(p["id"]))) if tagged else "none")

        L = b["vlog"]
        row["verif_checks"] = len(L)
        row["verif_downgraded"] = sum(1 for v in L if v["action"].startswith("downgraded"))

        cids, crow = set(), []
        for d in b["derived"]:
            found = set(CLAIM_ID.findall(d["formula"]))
            if found:
                cids |= found
                crow.append("%s:%s" % (d["id"], d["kind"]))
        for c in cids:
            if c not in claims:
                raise SystemExit("%s: claim %s not in MARKET_REPO_CLAIMS.csv" % (mid, c))
        row["claims"] = _ids(cids)
        row["claim_rows"] = "; ".join(sorted(crow, key=_idkey)) if crow else "none"
        row["claim_repo_status"] = "; ".join("%s:%s" % (c, claims[c]["repo_status"]) for c in sorted(cids, key=_idkey)) if cids else "none"
        mine = sorted((c for c in claims.values() if mid in [x.strip() for x in c["market_id"].split(";")]),
                      key=lambda c: _idkey(c["id"]))
        row["claims_check"] = "; ".join("%s:%s" % (c["id"], c["check_result"]) for c in mine) if mine else "none"
        out.append(row)
    return out


def build():
    rows = build_rows()
    md.save(OUT, COLS, rows)
    print("wrote docs/market/data/%s (%d markets, %d columns)" % (OUT, len(rows), len(COLS)))
    return rows


# ---- Markdown rendering ----------------------------------------------------------------------------------------
TABLE = ["market", "size_class", "headline_status", "size", "size_spread_max_x", "vst", "primary_source_pct", "gaps_open",
         "growth_rows_v_s_t", "growth_rows_by_level", "primary_series", "reg", "events", "views", "outcomes", "claims"]
LABELS = {
    "en": {"market": "Market", "size_class": "Size row status", "headline_status": "Anchor status",
           "size": "Size rows / publishers", "size_spread_max_x": "Agency spread (max, x)", "vst": "Figures V / S / T",
           "primary_source_pct": "Primary-source rows, %", "gaps_open": "Open gaps", "growth_rows_v_s_t": "Growth rows V / S / T",
           "primary_series": "Primary series", "reg": "Regulator rows: figures / views / players",
           "growth_rows_by_level": "Growth rows: market / segment / company / other",
           "events": "Event rows: enforcement or court / rule / approval / insolvency",
           "outcomes": "Comparables: profitable / loss-making / failed / other event / unknown",
           "views": "Views bull / mixed / bear", "claims": "Repository claims: check result",
           "non-primary only": "non-primary only", "none": "none", "n/a": "—",
           "intro": "Every cell is counted from the registers by [`tools/market_matrix.py`](%s); the full matrix with %d columns and "
                    "their definitions is [`MARKET_MATRIX.csv`](%s) and the methodology. The matrix describes the evidence; it "
                    "does not rate the markets. V / S / T = VERIFIED / SECONDARY / THIRD-PARTY ESTIMATE; in the growth column "
                    "V also counts PUBLIC BUT OLD."},
    "ru": {"market": "Рынок", "size_class": "Статус строк размера", "headline_status": "Статус опорной цифры",
           "size": "Строк размера / издателей", "size_spread_max_x": "Разброс агентств (макс., x)", "vst": "Цифры V / S / T",
           "primary_source_pct": "Строки из первичных источников, %", "gaps_open": "Открытые пробелы",
           "growth_rows_v_s_t": "Строки роста V / S / T", "primary_series": "Первичные ряды",
           "reg": "Строки регуляторов: цифры / позиции / игроки", "views": "Позиции bull / mixed / bear",
           "growth_rows_by_level": "Строки роста: рынок / сегмент / компания / прочее",
           "events": "Строки событий: надзор или суд / правило / разрешение / несостоятельность",
           "outcomes": "Аналоги: прибыль / убыток / провал / другое событие / неизвестно",
           "claims": "Заявления репозитория: итог проверки",
           "non-primary only": "только не первичные", "none": "нет", "n/a": "—",
           "intro": "Каждая ячейка подсчитана по реестрам скриптом [`tools/market_matrix.py`](%s); полная матрица (столбцов: %d) с "
                    "определениями — [`MARKET_MATRIX.csv`](%s) и методология. Матрица описывает доказательную базу и не оценивает "
                    "рынки. V / S / T = VERIFIED / SECONDARY / THIRD-PARTY ESTIMATE; в столбце роста V включает и "
                    "PUBLIC BUT OLD."},
}


def render(lang="en", rows=None, tool_href="../tools/market_matrix.py", csv_href="market/data/MARKET_MATRIX.csv"):
    """Markdown lines of the matrix table. Hrefs default to links from docs/MARKET_ANALYSIS(.ru).md."""
    t = LABELS[lang]
    rows = rows if rows is not None else md.load(OUT)
    names = {m["market_id"]: m["name_ru" if lang == "ru" else "name_en"] for m in md.load("MARKET_REGISTRY.csv")}
    o = [t["intro"] % (tool_href, len(COLS), csv_href), "",
         "| " + " | ".join(t[c] for c in TABLE) + " |", "|" + "---|" * len(TABLE)]
    for r in rows:
        r = {k: str(v) for k, v in r.items()}
        sc = r["size_class"]
        cells = {
            "market": names[r["market_id"]].replace("|", "\\|"),
            "size_class": sc if sc == "VERIFIED" else t[sc],
            "headline_status": r["headline_status"],
            "size": "%s / %s" % (r["size_rows"], r["size_publishers"]),
            "size_spread_max_x": t["n/a"] if r["size_spread_max_x"].startswith("n/a") else r["size_spread_max_x"],
            "vst": "%s / %s / %s" % (r["fig_verified"], r["fig_secondary"], r["fig_third_party"]),
            "primary_source_pct": r["primary_source_pct"].replace(".", ",") if lang == "ru" else r["primary_source_pct"],
            "gaps_open": r["gaps_open"],
            "growth_rows_v_s_t": r["growth_rows_v_s_t"],
            "primary_series": r["primary_series"],
            "reg": "%s / %s / %s" % (r["reg_fig_rows"], r["reg_view_rows"], r["reg_player_rows"]),
            "growth_rows_by_level": r["growth_rows_by_level"],
            "events": "%d / %s / %s / %s" % (int(r["events_enforcement"]) + int(r["events_court"]), r["events_rule"],
                                             r["events_approval"], r["events_insolvency"]),
            "views": "%s / %s / %s" % (r["views_bull"], r["views_mixed"], r["views_bear"]),
            "outcomes": r["players_outcome"],
            "claims": t["none"] if r["claims_check"] == "none" else r["claims_check"].replace(":", " ").replace("_", " ").replace("; ", ", "),
        }
        if lang == "ru" and cells["size_spread_max_x"] != t["n/a"]:
            cells["size_spread_max_x"] = cells["size_spread_max_x"].replace(".", ",")
        o.append("| " + " | ".join(str(cells[c]) for c in TABLE) + " |")
    return o


def render_defs(lang="en"):
    d = MATRIX_COLUMNS_RU if lang == "ru" else MATRIX_COLUMNS
    head = ("## Матрица доказательной базы по рынкам" if lang == "ru" else "## Cross-market evidence matrix")
    lead = ("[`data/MARKET_MATRIX.csv`](data/MARKET_MATRIX.csv) строится скриптом `tools/market_matrix.py` только из реестров: "
            "по строке на рынок, каждая ячейка — подсчёт, список идентификаторов, поле реестра или отношение, уже рассчитанное "
            "в `MARKET_DERIVED.csv`. Свободный текст (охват, примечания, факты) для классификации не используется. Матрица "
            "описывает доказательную базу и не оценивает рынки: в ней нет итогового балла, весов и рейтинга." if lang == "ru" else
            "[`data/MARKET_MATRIX.csv`](data/MARKET_MATRIX.csv) is built by `tools/market_matrix.py` from the registers only: one "
            "row per market, each cell a count, a list of register ids, a register field, or a ratio already computed in "
            "`MARKET_DERIVED.csv`. Free text (scope, notes, facts) is never read to classify anything. The matrix describes the "
            "evidence and does not rate the markets: it has no composite score, no weights and no ranking.")
    o = [head, "", lead, "", "| " + ("Столбец | Определение |" if lang == "ru" else "Column | Definition |"), "|---|---|"]
    o += ["| `%s` | %s |" % (k, v.replace("|", "\\|")) for k, v in d.items()]
    return o


if __name__ == "__main__":
    if "--print" in sys.argv:
        arg = sys.argv[sys.argv.index("--print") + 1] if len(sys.argv) > sys.argv.index("--print") + 1 else "en"
        if arg.startswith("defs-"):
            print("\n".join(render_defs(arg[5:])))
        elif arg in ("en", "ru"):
            print("\n".join(render(arg, build_rows())))
        else:
            raise SystemExit("--print en | ru | defs-en | defs-ru")
    else:
        build()
