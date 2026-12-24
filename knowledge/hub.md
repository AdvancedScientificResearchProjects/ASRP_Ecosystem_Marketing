# Hub map — ecosystem-map
# Карта хаба — ecosystem-map

What this repository says about the ASRP ecosystem as a whole, how it grades its own evidence, where its pages disagree,
where its statements go beyond the research record and the code, and what it rests on. The claims live in `claims.yaml`
(28 claims, 154 members); every number below is computed from the files of this corner (`documents/`, `findings/`,
`sources.yaml`, `claims.yaml`) on 2026-12-11. Claims were written by one agent run (`agent:opus:run-ecosystem-map-0701`)
and checked by a different agent (`agent:sonnet:run-ecosystem-map-0702`, 2026-12-11, default reject): **20 claims passed**
(`record_status: stated`, `verification.semantic: pass`) and **8 failed** (`record_status: open`, `semantic: fail`; the
narrower wording that would hold is in `verification.notes`). Open claims are marked **(open)** below and are leads, not
findings; they are not counted in the totals of sections 2 and 4.

How to read a claim: open `claims.yaml`, take the `members` (global ids `ecosystem-map:<finding>`), find each finding in
`findings/<page>.yaml` and read its `quote` at its `locator`. Only findings that passed verification (`record_status`
proven or stated) are members; the 15 open findings carry no claim, and the 8 open claims are not to be quoted. `notes_en` gives the kind, the pages, the strength,
the counter-members, the research links and the code-report links. The hub never says whether the ecosystem works; it
says what the repository says and what that rests on.

## 1. The repository at a glance
## 1. Репозиторий в целом

| | |
|---|---|
| Pages (document records) | 9 — reference 8, review 1: README.md, docs/ECOSYSTEM.md, docs/MEDIA_AND_CHANNELS.md, docs/RESEARCH_AND_IP.md, docs/TRACK_RECORD.md, whitepaper/README.md, docs/market/FINDINGS.md, docs/market/CLAIM_CHECKS_AND_SCENARIOS.md, docs/market/data/MARKET_REPO_CLAIMS.csv |
| Findings | 244 (core 66) — proven 120, stated 109, open 15; basis own-text 135, study-text 109 (core: own-text 39, study-text 27) |
| Finding types | observation 139, claim-check 39, epistemic-stance 15, internal-inconsistency 12, definition 7, mechanism 7, opinion 6, prediction 5, hypothesis 4, method 1 |
| Evidence level | E1 128, E0 107 (core: E1 36, E0 30); nothing above E1 |
| The repository's own grade (`repo_check.status`, 102 findings) | NOT VERIFIED 43, STATED 41, VERIFIED 8, presented as sourced 5, judgement 3, owner-stated 2 |
| Outside checks (`check.result`, 39 claim-checks) | unconfirmed 16, contradicted 13, not_comparable 4, consistent 3, not_checked 3 |
| Sources | 50 — article 11, asrp-study 10, report 9, dataset 7, patent-application 7, web 5, other 1; resolved 15, probable 34, unresolved 1; asrp-affiliated 22, independent 20, author-affiliated 8 |

**Two kinds of page.** Six pages (README, ecosystem, media, research-and-IP, track record, whitepaper) speak in the
project's own voice and grade themselves on a VERIFIED / STATED / NOT VERIFIED scale. Three market pages (findings,
claim checks, repository-claims file) are the repository's own market work: they set its figures against sourced
registers. The market pages are written by the same repository whose figures they check, so their independence is
partial; seven checks of revenue, funding or valuation figures are left out of this corner (sensitive rule).

## 2. Themes and claims
## 2. Темы и утверждения

28 claims written, 20 passed the verifier, 8 are open. The 20 passed claims by kind: tension 5 · stronger-than-study 5 ·
basis 3 · claim-check 3 · recurring-idea 2 · drift 1 · self-limit 1. They name 101 links to 91 distinct passed findings (45
of them core; proven 52, stated 39) from all 9 pages, and 14 links to 14 research ids in 8 claims. The open claims are
`c-verified-means-reachable`, `c-integration-graded-not-verified`, `c-biodata-flow-beyond-research-and-code`,
`c-track-record-proof-graded-stated`, `c-pages-contradict-themselves`, `c-ip-items-filings-not-patents`,
`c-rejection-history-without-record`, `c-target-company-entries-outdated`.

### 2.1 What the repository asserts about the ecosystem
### 2.1 Что репозиторий утверждает об экосистеме

- `c-one-cross-linked-system` — README, ecosystem and media pages: one cross-linked system of education, science, media, R&D and commerce, joined by a data-and-revenue pipeline and one content funnel.
- `c-grounded-in-own-publications` — the ecosystem and its monetisation model are grounded in the group's own publications (a family of works, two linked papers, five in-house methods).
- `c-publication-list-stated-not-opened` — one publication picture on three pages: eight works, seven called journal articles, the BCI report a journal article "shortly".

### 2.2 How the repository grades its own evidence
### 2.2 Как репозиторий оценивает собственные доказательства

- `c-three-grade-evidence-scale` — one three-word scale (VERIFIED, STATED, NOT VERIFIED, check date 17 November 2026); four pages open with "stated by the project, not independently re-verified".
- `c-verified-means-reachable` **(open)** — every VERIFIED grade is existence: a URL answering 200, a public repository, a count in a file. Failed: the market pages grade company states VERIFIED 109 too; would hold for the README, ecosystem, media and research-and-IP pages only.
- `c-verified-defined-two-ways` — the README legend (automated request) and the detail pages (request or file) define VERIFIED differently.
- `c-integration-graded-not-verified` **(open)** — seven statements (pipeline, raw biological data, one account, Active Development meaning, content factory, LinkedIn yield, AI citation) are graded NOT VERIFIED by the pages that make them. Failed: only the first, second, third and fifth join the parts.
- `c-pages-limit-their-own-claims` — the README, the research-and-IP page and the track record limit their own statements (no audited revenue, signed customers or clinical claims; DARPA is not an award; DAAT is pilot-tier).
- `c-market-pages-grade-outside-figures` — the market pages grade their outside figures (company states VERIFIED 109 · SECONDARY 17 · UNKNOWN 6; agency ranges up to 8.54 times not used as a TAM).

### 2.3 Where the pages disagree
### 2.3 Где страницы расходятся

- `c-darpa-tesla-stated-and-graded` — the ecosystem page states DARPA portal access and a Tesla accreditation as held; the README and the research-and-IP page grade both NOT VERIFIED; the market pages find no source for "already active".
- `c-cortical-labs-talks-graded-differently` — "negotiations ongoing" (track record) vs NOT VERIFIED, not a partnership (README) vs unconfirmed (claim check).
- `c-track-record-proof-graded-stated` **(open)** — cases offered as proof that the ecosystem is not paper, graded NOT VERIFIED by the same page. Failed: includes a sale and a commission (sensitive rule); would hold without the affiliate sale.
- `c-reach-figures-small-against-ladder` — about 1M YouTube viewers on the ladder vs 447 subscribers and 27 K views in total.
- `c-40m-claim-graded-two-ways` — the same "$40M a year" claim is unconfirmed in three places and contradicted in one gap entry.
- `c-ip-items-filings-not-patents` **(open)** — the same IP items are applications or filings on three pages and "patents" on two. Failed: the research hub covers only five patent items, not every one.
- `c-en-ru-versions-differ` — three pages record that their English and Russian texts differ.
- `c-pages-contradict-themselves` **(open)** — five pages contradict themselves at least once. Failed: several are differences of definition or stance; would hold for three pages (media coverage, ecosystem filings vs patents, claim-check $40M).

### 2.4 Where the statements go beyond the research record and the code
### 2.4 Где утверждения выходят за рамки исследований и кода

- `c-biodata-flow-beyond-research-and-code` **(open)** — biosensor and raw biological data said to feed GFS and GMS (the README does not say it; failed on that point); research: flows asserted from one side, biosensor input not implemented; code: dream text is the only input.
- `c-gms-exchange-listed-active-design-only` — GMS, ASRP.exchange and the Kapusta rating listed under Active Development; research: design only; code: no GMS or exchange code.
- `c-science-journal-framing-beyond-record` — "peer-review journal", "peer-reviewed publications", "journal-published"; research: self-published under ASRP's own DOI prefix, not independent validation; code: internal staff review, no external reviewers.
- `c-study-stages-stronger-than-studies` — plasma "lab results published" and agriculture "field trials (Day 4+)"; the study corners: no direct coagulation measurement, no randomised-trial data.
- `c-gfs-forecast-match-without-accuracy` — a GFS early flag "matched" events; research and code: no aggregate dream-to-event accuracy.
- `c-uap-line-beyond-checks` — UAP reverse engineering as a research line with a federal first reader (NOT VERIFIED); the repository's own check finds the premise of fundable programmes contradicted on secondary evidence only.
- `c-gmsgfs-paper-dates-shared-doi-osf` — the GMS/GFS paper's history agrees across two pages; the OSF project DOI given for it is a DOI misattribution the research hub records as recurring.
- `c-rejection-history-without-record` **(open)** — 4-5 rejections per paper, told on two pages, with no venue, letter or date. Failed: the Stanford/Oxford story is attached to different papers on the two pages.

### 2.5 The repository's market work on its own figures
### 2.5 Рыночная работа репозитория над его собственными цифрами

- `c-market-work-contradicts-own-figures` — art market about ten times too high; NFT "now" figure matches 2024; of 19 claims: 2 contradicted, 6 unconfirmed, 2 consistent, 9 not checked.
- `c-presented-as-sourced-does-not-hold` — of 5 figures presented as sourced: 2 consistent, 2 unconfirmed, 1 contradicted.
- `c-target-company-entries-outdated` **(open)** — six named companies changed owner or status. Failed: the claim-check page confirms it for three; the other three are graded not_comparable.

## 3. What it rests on
## 3. На чём это держится

**Its own voice.** 135 of 244 findings are `own-text`: the page says it, and `proven` means only that the page really
says it. The six self-describing pages cite no independent source except two outside references on the whitepaper
page; their grades are their own: of the
passed findings with a `repo_check`, NOT VERIFIED 41, STATED 39, VERIFIED 7 (the claims `c-integration-graded-not-verified` and
`c-verified-means-reachable` are open; see `verification.notes`).

**Its own publications.** 22 of 50 sources are asrp-affiliated and 13 carry `asrp_ref` (they are ASRP studies, appraised
in the research corners, not here). The scholarly base the pages name is the group's own eight-work list, graded STATED;
ResearchGate refused the automated check and no PDF is kept in the repository (`c-grounded-in-own-publications`,
`c-publication-list-stated-not-opened`).

**Its own market work.** The market pages rest on registers whose rows hold a URL, a locator, a retrieval date
(2026-12-07 and 08) and a verbatim quote, with statuses (SECONDARY, THIRD-PARTY ESTIMATE) kept as printed; this run did not
re-open them. 18 of the 20 independent sources are cited on these pages (`c-market-pages-grade-outside-figures`).

## 4. Bridges to research and code
## 4. Мосты к исследованиям и коду

> Links to closed research claims and findings are shown as `<corner>:(closed ASRP materials)` (owner, 2026-12-24). Their
> 13 member slots, strength and notes are kept in the closed module; member and strength counts of earlier links are as
> recorded before that date.
> Связи с закрытыми утверждениями и находками показаны как `<уголок>:(closed ASRP materials)` (владелец, 2026-12-24).
> Их места в `members` (13), сила и заметки хранятся в закрытом модуле; счётчики силы — на момент до этой даты.

The document records hold 60 `links_research` (qualifies 30, disputed_by 19, same_topic 6, explains 4, supports 1;
direct 48, thematic 12; research-hub 46, eight study corners 14) and 40 `links_code` (contradicted_by 16, undecided 18,
confirmed_by 6; media-science 17, gfs-gms-exchange 14, school 6, art-tech-core 3). The 20 passed claims carry 14 research members
(undermines 9 · qualifies 5) and name code-report entries in their `code:` note line; the 8 open claims carry 3 more
(1 supports, 2 undermines).
The 4 public research members of the file resolve with `--corners` (asrp.research-hub and its studies, branch feat/knowledge-graph).

| Claim | Research ids | Code report |
|---|---|---|
| `c-biodata-flow-beyond-research-and-code` (open) | research-hub:(closed ASRP materials) · research-hub:(closed ASRP materials) | gfs-gms-exchange:cap-gfs-biosensor-input · school:cap-school-biosensor-data (absent) |
| `c-gms-exchange-listed-active-design-only` | research-hub:(closed ASRP materials) · research-hub:(closed ASRP materials) · research-hub:(closed ASRP materials) | gfs-gms-exchange:st-gms-design-on-paper · cap-exchange-venue |
| `c-science-journal-framing-beyond-record` | research-hub:(closed ASRP materials) | media-science:st-science-peer-reviewed · st-science-self-published-doi-own-prefix |
| `c-study-stages-stronger-than-studies` | hyperbolic-blood-plasma:p-direct-measurement-absent · hyperbolic-agricultural:p-no-rct-data · research-hub:(closed ASRP materials) | — |
| `c-gfs-forecast-match-without-accuracy` | research-hub:(closed ASRP materials) · global-forecasting-system:(closed ASRP materials) | gfs-gms-exchange:st-gfs-no-accuracy |
| `c-uap-line-beyond-checks` | uap-reverse-engineering:p-no-validation | — |
| `c-ip-items-filings-not-patents` (open) | research-hub:(closed ASRP materials) | — |
| `c-grounded-in-own-publications` | research-hub:(closed ASRP materials) · research-hub:t-hub-reports | — |
| `c-gmsgfs-paper-dates-shared-doi-osf` | research-hub:(closed ASRP materials) | — |
| `c-presented-as-sourced-does-not-hold` | research-hub:(closed ASRP materials) | — |

Members that retell an ASRP study (plasma, agriculture) are linked as `explains`, never as support (K22).

## 5. Tensions
## 5. Напряжения

No claim says that two quoted statements of different pages cannot both hold; differences of grade between pages are
recorded as `tension`: `c-darpa-tesla-stated-and-graded`, `c-cortical-labs-talks-graded-differently`,
`c-reach-figures-small-against-ladder`, `c-40m-claim-graded-two-ways`, `c-verified-defined-two-ways` (passed);
`c-track-record-proof-graded-stated` (open). A page that contradicts itself is collected in `c-pages-contradict-themselves`
(open; the verifier narrowed it to three pages, media, ecosystem and claim-check). Not used,
because the verifier rejected the finding: the affiliate sale against "no affiliate sales record"
(`mcs-affiliate-record-vs-case`, open: absence of a record is not a contradiction) and the same rejection story told about
two papers (`wp-stanford-oxford-two-papers`, open).

## 6. Gaps
## 6. Пробелы

Statements made without a record behind them: the rejection history (`c-rejection-history-without-record`, open), the
GFS early flag (`c-gfs-forecast-match-without-accuracy`), the integration statements (`c-integration-graded-not-verified`,
open).
In numbers: 43 findings carry a NOT VERIFIED grade of the repository itself; 16 outside checks are unconfirmed and 13
contradicted; 34 of 50 sources are only probable and 1 unresolved; 19 sources were opened and their attributions checked on 2026-12-11 (section 8).

## 7. Not expressible
## 7. Не выражается в формате

The claims schema (`rules/knowledge/claims.schema.json`) allows only `id, claim_en/ru, members, notes_en/ru,
verification, as_of, origin, same_as`. Nothing in the standard was extended; instead:

1. **kind, documents, strength, counter, research and code links** — labelled lines in `notes_en`/`notes_ru` (`kind:`,
   `documents (N):`, `strength:`, `counter:`, `research:`, `code:`). Counter-findings are also members with relation
   `qualifies` or `undermines`.
2. **record_status and evidence level of a claim** — no field; kept in `verification` (free object) as `record_status:
   stated` (passed) or `open` (failed, with the narrower wording in `verification.notes`) and `evidence_level: E1` (of the
   claim about the repository). Verifier pass 2026-12-11: 20 `semantic: pass`, 8 `semantic: fail`.
3. **code-report links** — code corners are not knowledge corners, so their ids are not members; they are named in the
   `code:` note line and come from the verified code reports (code read 2026-12-09).
4. **contradiction and tension** — no relation for "these two members contradict each other"; both sides are `supports`
   of the tension claim, and the page that limits or disputes a statement is `qualifies` or `undermines`.

Memory holds respected (debates A and C): no claim says GFS produces no forecasts or has no validation of any kind (the GFS
claim is scoped to dream-to-event accuracy), and no claim says whether any ASRP Science paper was or was not reviewed.

## 8. Sources opened (2026-12-11)
## 8. Открытые источники (2026-12-11)

Until now the 19 sources behind the market, research-and-IP and whitepaper findings were appraised from metadata
only. On 2026-12-11 each was opened (source readings `src-31`, `src-32`) and every statement the corner attributes to it was
checked against what the source says; a second agent re-fetched the sources and checked each verdict (default reject).
Record: `runs/run-ecosystem-map-1101.yaml`. What was reached: full text 11, abstract or summary page
5, only metadata or press relays 3 (the NFT trackers' own series were
not reachable). Citation fidelity now: matches 10, overstated 8,
misreported 0, not checked 1.

41 attribution checks; 38 passed the verifier and are recorded on 53 findings
(`verification.notes`; a verbatim source quote added as evidence 23 times; 'partly' also written into
`scope_en`/`scope_ru` of 11 findings; each of the 10 partly verdicts also has a check record, a
`claim-check` finding `f-chk-<source>-<n>` with `check.result: partly` and the kinds of difference in `check.difference` (converted from the earlier
`unconfirmed` form on 2026-12-13, standard amendment A13): 9 added on 2026-12-13, plus `mcs-d50-sleep-economy`, which is itself a claim-check). No `record_status` changed: these findings retell sources
(`basis: study-text`), so they stay `stated` (K13).

| Verdict (passed checks) | Count |
|---|---|
| supported | 22 |
| partly | 10 |
| contradicted | 0 |
| not-checkable | 5 |
| not-in-text-read | 1 |

**Contradicted:** none. No source says the opposite of what the corner attributes to it.

**Most material 'partly':**
- `eco-kapusta-rating` — the ecosystem page says the Kapusta rating mechanism is documented in the GFS patent; the application text (not a granted patent) documents only a reward token, no rising or falling status.
- `wp-foundational-methods` — the whitepaper page says the paper rests on five named group methods; the paper's body names four, under other names, and the five occur only as cited titles.
- `rip-gmsgfs-paper-facts` — the licence is given as CC BY-NC-ND 4.0; the journal paper states the Creative Commons Attribution License with no NC-ND (same for wp-gmsgfs-preprint-dates).
- `mcs-d50-sleep-economy` — the GWI $120.3B is a 'senses, spaces, and sleep' segment, not a sleep economy.
- `mfd-cocoa-cause-not-article` — the World Bank names two drivers of the cocoa surge; the page gives one.
- `rip-app-gfs` — the applicants' own README is inconsistent on the examination stage and shows a withdrawn first application the page leaves out.
- `mcs-gap-counts` — 9 contradicted and 33 unconfirmed are totals of the whole gap file, not of repository claims only (22 rows: 15 and 5).

**Open (failed verification, not recorded as results):**
- `mfd-art-market-tenth` (ext-art-basel-ubs-2026-market-findings): the reading said supported; the verifier failed it and proposes partly.
- `mrc-c03-consistent` (ext-nft-volume-trackers-market-repo): the reading said not-checkable; the verifier failed it and proposes partly.
- `mfd-owner-changes, mfd-agency-ranges, mfd-wound-care, mfd-journal-fees, mfd-journal-entry-routes` (src-market-registers-market-findings): the reading said supported; the verifier failed it and proposes partly.

The market registers (`src-market-registers*`) are the repository's own files: 'supported' there means only that the page
agrees with its own register, not that the register agrees with the outside world.
