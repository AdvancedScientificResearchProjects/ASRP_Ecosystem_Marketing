# Knowledge corner — ecosystem-map

Machine-readable knowledge of this repository under the ASRP knowledge standard 1.2 (content hub; `rules/knowledge-standard.md` §13 in asrp.memory). It covers the ecosystem map: README, whitepaper, market and track-record pages of this repository, with checks of the repository's own statements against outside sources. The texts stay the canon; this folder records what each text says, what it rests on and how it links to other texts and to ASRP research.

## Contents

| | |
|---|---|
| Document records (`documents/`) | 9 |
| Findings (`findings/`) | 235 — core 66, raw 169 |
| Record status | documented 120 · stated 100 · open 15 |
| Basis | own-text 135 · study-text 100 |
| Sources (`sources.yaml`) | 50 (from 52 before merging duplicates) — resolved 15 · probable 34 · unresolved 1 |
| Runs (`runs/`) | extract 2 · semantic 2 |

`manifest.yaml` holds the counts, the map of merged source ids (`source_aliases`) and documents not extracted.
Check: `python3 tools/check_knowledge.py <this repo>` from asrp.memory (0 errors at assembly).

## How it was made

1. **Writers** (agents, one batch per group of documents) read each text and recorded findings with verbatim quotes and line locators, the sources each finding rests on, and one document record (thesis, source base, links).
2. **Independent verifiers** (another agent run, never the writer) checked every finding against its quote with a default-reject rule: a finding passes only if the quote says it, as stated. Failed findings became `open` and `raw`; the strongest passed findings of a document were promoted to `core`.
3. **Identification** runs matched cited works to public records (DOI, PMID, catalogues); unresolved sources carry no guessed identifier.
4. **Assembly** (deterministic script): merged parts, merged duplicate sources, applied mechanical fixes (closed lists, evidence-level caps, `proven`→`stated` for retellings), wrote runs and the manifest, then a privacy sweep.

## What *documented* (stored as `proven`) means here

Two axes. `record_status` says whether the **record** is right; `evidence_level` (E0–E4) says how strong the **claim** is. For `basis: own-text` (the document speaking in its own voice) *documented* means only: the document really says this, as confirmed by a verifier who is not the writer. It does not mean the claim is true: such findings stay at E0–E1, and teachings, opinions and hypotheses stay at E0. A retelling (`study-text`) is never *documented*. The data keeps the value `proven`.

## Known limits

- Sources used by core findings are mostly not appraised (checker warning K15): a content hub retells; appraisal of the named works belongs to the research corners.
- `links_research` targets in other corners resolve only with `check_knowledge.py --corners` (warning K19 here).
- `stated` means the record is checked but the claim rests on a retelling; `open` means the verifier rejected the record — it stays raw, is kept for audit and no document rests on it.
- Personal data, funding, valuation and legal-entity content were removed in a privacy sweep (ids only in the assembly log, outside this repository). Patent records are applications, never granted patents.
- Statements of the repository about money (patron totals, sales, valuation) and legal-entity numbers are not recorded (sensitive rule); claim checks say which were left out.
- 39 `check.repo_statement_en` and 102 `repo_check.how_en` have no Russian twin yet (not machine-written).
- No source went through the separate identification runs; 15 were resolved by the writers themselves.
