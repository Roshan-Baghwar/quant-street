# QuantStreet Project State

> **Purpose:** This is the entry point for recovering QuantStreet's current research context in a fresh ChatGPT session, on another device, or with another authorised collaborator. Read this file first, then inspect the linked source records and the current GitHub state before continuing work.
>
> **Last checkpoint:** 2026-11-21  
> **Repository:** [Roshan-Baghwar/quant-street](https://github.com/Roshan-Baghwar/quant-street)  
> **Integration branch:** `dev`  
> **Decision authority:** Roshan Baghwar

This file is a navigation and continuation checkpoint, not a substitute for detailed specifications, issue discussions, code, audit reports, or PR history. Update it when a meaningful milestone, decision, or next action changes.

---

## 1. Start here: fresh-session recovery protocol

When starting a new ChatGPT session or handing work to a new assistant/collaborator:

1. Open this file from the repository's current `dev` branch.
2. Read the root [README](../README.md), [Vision](../docs/VISION.md), [Architecture](../docs/ARCHITECTURE.md), and [Research Principles](../docs/RESEARCH_PRINCIPLES.md) to understand the project's purpose and governance.
3. Inspect the current `dev` and `main` branch heads and recent commits. Do not assume the checkpoint is still the latest state.
4. Inspect every linked active issue and relevant PR, including comments and merge status. Issue discussions may contain newer audit evidence or decisions than this summary.
5. Read the detailed strategy/data documents linked below. Treat those documents and reviewed GitHub records as authoritative; do not reconstruct missing facts from conversational memory or guess.
6. Reconcile this checkpoint against the live repository. If anything conflicts, report the discrepancy and identify the newest authoritative record before proceeding.
7. State back:
   - what is completed;
   - what is approved;
   - what remains provisional or unresolved;
   - the current blocker;
   - the exact next task.
8. Continue only within the approved scope. Ask Roshan before making a material research, strategy, risk, architecture, or workflow decision that has not already been approved.

### Access limitation

A repository URL does not itself guarantee that a ChatGPT session can access a private repository. The session needs an authorised GitHub connection or the relevant repository content supplied by Roshan. If access is unavailable, say so explicitly and request the minimum necessary files/records. Never claim to have inspected GitHub when it has not been accessible.

---

## 2. Project governance and working protocol

- **GitHub is QuantStreet's durable project memory and source of truth.** Chat sessions are replaceable reasoning/work sessions.
- **Roshan is the final decision authority.** An assistant may analyse, recommend, review, and prepare changes, but must not silently convert a hypothesis into an approved decision.
- **Chat is where we think. Git is where QuantStreet remembers.**
- Keep `main` stable and `dev` as the integration/staging branch.
- Use scoped task branches and PRs into `dev`; review before merging.
- Roshan manually merges approved PRs. **Do not auto-merge** or merge on Roshan's behalf unless explicitly authorised for that specific action.
- Record meaningful decisions, rejected approaches, assumptions, evidence, unresolved questions, and next steps in GitHub.
- Distinguish **confirmed facts**, **working hypotheses**, **provisional interpretations**, **approved decisions**, and **open questions**.
- Preserve negative results and uncertainty. Do not cherry-pick evidence.
- Do not commit raw market data, generated datasets, local audit outputs, credentials, or account identifiers.
- Do not start strategy calculations or backtests until the relevant dataset has passed its audit and Roshan has explicitly approved the dataset for research.

### Source-of-truth order

When records differ, use this order and explain any conflict:

1. Current source code, reviewed specifications, and approved research documents on the relevant branch.
2. Latest relevant merged PRs/commits and their review discussions.
3. Active issue descriptions and chronological issue comments containing evidence or explicit decisions.
4. This project-state checkpoint as a navigation summary.
5. Chat history or assistant memory only as a discovery aid, never as the sole authority for a project decision.

---

## 3. Current project snapshot

### Overall direction

QuantStreet is a research-first quantitative trading initiative within the broader WOLVSTREET vision. It is intended to support independent research across markets, with reusable infrastructure introduced only when justified. XAUUSD is the first active research market. MT5 is the initial data/execution environment under investigation; future markets and execution venues require their own evidence and validation.

A trading idea is a hypothesis, not an established edge. Backtest results are not guarantees. Research, paper trading, and live deployment are separate approval stages.

### Active workstream: XAUUSD historical data acquisition and quality audit

**Status:** **Current focus — data quality audit; dataset is NOT approved for strategy research.** 

- [Issue #9 — Build reproducible Exness MT5 XAUUSD M5 acquisition pipeline](https://github.com/Roshan-Baghwar/quant-street/issues/9) remains open for final historical gap disposition, whole-dataset audit closure, and explicit research-eligibility decision; initial runtime and export verification have already been performed.
- [PR #10 — Reproducible Exness MT5 XAUUSD M5 pipeline](https://github.com/Roshan-Baghwar/quant-street/pull/10) was merged into `dev` on 2026-11-15. Merge commit: `a1a6a7c7a47b6f322c491a4f607bd5834b784199`.
- The pipeline provides MT5 diagnostics, raw history export, validation, setup instructions, and ignore rules. Raw CSVs and generated reports remain local and must not be committed.
- Office-desktop runtime verification succeeded against an Exness MT5 demo terminal. The exporter produced 380,485 rows from 2021-07-02 10:10 UTC through 2026-11-13 21:55 UTC.
- Initial validator result: `REVIEW_REQUIRED`; 1,407 adjacent intervals are not exactly five minutes. No duplicate timestamps, invalid OHLC rows, or zero tick-volume rows were reported in that run.
- A local gap inspection found 1,059 recurring 65-minute intervals and 64 other intraday gaps, of which 17 were short 10–60-minute gaps; additional longer closures were also present. These are diagnostic counts, not proof of each gap's cause.
- Official Exness schedule information explains the recurring daily rollover pattern in the current schedule. Historical schedules still need date-specific verification before classifying older intervals.
- An audit progress comment with detailed statistics, priority dates, source links, provisional interpretations, and next actions is recorded on [Issue #9](https://github.com/Roshan-Baghwar/quant-street/issues/9#issuecomment-6892761649).

**Latest audit checkpoint (2026-11-21):** The 2026-11-19 evidence remains intact and has been extended by [Audit continuation checkpoint](./xauusd/data/AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md). The original 380,485-row CSV was reconciled against the local gap inventory: all 1,407 irregular intervals matched exactly, with zero raw-only or inventory-only gaps; duplicate timestamps, invalid OHLC, and zero/non-positive tick volume were all zero. The 1,407 intervals group by observed pattern into 1,059 recurring 65-minute intervals, 249 Friday-to-Sunday intervals (55 at 2,945 minutes and 194 at 2,950 minutes), and 99 remaining intervals. The 99 comprise the 24 priority cases already investigated plus 75 additional cases grouped into 46 exact signatures. The 75 are not yet historically classified; calendar patterns are triage clues only. A read-only MT5 history probe on 2026-11-21 returned 3,313 records before the configured 2021-07-02 10:10 UTC boundary, but none of those intervals was M5 (0 exact M5, 3,313 non-M5). Retain 2021-07-02 10:10 UTC as the operational beginning of the first sustained M5 sequence; do not append earlier coarse-resolution records. The probe's current history is newer than the original capture and does not replace the raw CSV. Dataset status remains `REVIEW_REQUIRED`; no research exclusion policy or research approval has been granted.

**Current irregular-interval scope:** 1,407 total intervals = 1,059 recurring 65-minute patterns + 249 Friday-to-Sunday patterns + 99 remaining intervals. The 99 contain 24 priority cases already investigated and 75 additional intervals grouped into 46 exact signatures. Repeated calendar-aligned groups suggest likely holiday/early-close patterns, but historical Exness schedules have not been established for them. Two repeated clusters remain especially unexplained: 2022-02-23/24/25 (01:50→03:50 UTC) and 2023-03-13/14/15 (20:55→23:00 UTC). Pattern grouping is triage, not historical certification. Current schedule evidence must not be extrapolated backwards; the third-party archive is unauthenticated and not proven independent of the MT5 demo feed.

**Earliest-history decision (2026-11-21):** A read-only request for 500,000 M5 bars returned 385,178 rows, including 3,313 records before the configured boundary. Those 3,313 records had zero exact M5 intervals and 3,313 non-M5 intervals; they appear as daily/hourly-resolution records. Keep `2021-07-02 10:10 UTC` as the operational beginning of the first sustained M5 sequence. Do not append earlier records or replace the original export. The current probe returned 381,865 rows at/after the boundary, compared with the original export's 380,485 rows; this is a later terminal-history snapshot, not a replacement dataset.

**Next task:** Finish the 99-interval triage by creating a complete interval-level disposition manifest for all 1,407 intervals, retaining `UNVERIFIED` where historical evidence is absent. Then run final whole-dataset validation and prepare a final audit report plus a proposed research eligibility/exclusion policy for Roshan's explicit decision. No EMA calculations, strategy backtesting, optimisation, paper trading, or live execution is approved.

Agreed classification vocabulary:

- `SCHEDULED_CLOSURE`
- `EXTENDED_SCHEDULED_CLOSURE`
- `POSSIBLE_DATA_INTERRUPTION`
- `UNVERIFIED`

Do not delete, fill, interpolate, resample, or silently discard candles/gaps. Do not modify the raw CSV. Use local diagnostic scripts and share compact outputs; do not repeatedly request or upload the raw dataset when targeted summaries are sufficient.

### Other XAUUSD strategy work

- [PR #8](https://github.com/Roshan-Baghwar/quant-street/pull/8) records the initial strategy/risk baseline and was previously merged into `dev`. Inspect the PR and current files for exact approved details before relying on any parameter or risk figure.
- The EMA Cross-and-Retest Rejection concept is a **research candidate**, not a validated strategy or established edge. Its discussions/specification are separate from the current data-audit task.
- Strategy calculations, indicator analysis, backtesting, optimisation, and performance claims remain blocked until the historical dataset is audited and explicitly approved by Roshan.
- No live trading is authorised by these research records.

---

## 4. Data pipeline: current technical facts

The following records describe the office-desktop run on 2026-11-15. Treat them as observations from that specific environment, not universal broker specifications.

### Repository implementation

The merged PR #10 added:

- `research/xauusd/data/README.md`
- `research/xauusd/data/mt5/.gitignore`
- `research/xauusd/data/mt5/README.md`
- `research/xauusd/data/mt5/requirements.txt`
- `research/xauusd/data/mt5/scripts/mt5_diagnostic.py`
- `research/xauusd/data/mt5/scripts/mt5_export_raw_history.py`
- `research/xauusd/data/mt5/scripts/mt5_validate_export.py`

Pinned dependencies: `MetaTrader5==5.0.6231`, `pandas==3.1.1`.

### Runtime observations

- Python 3.14.10; MT5 terminal build 6314.
- MT5 Python package 5.0.6231; pandas 3.1.1.
- Connected demo server identified as Exness; account balance and login identifiers are intentionally not repeated here.
- Symbol inspected: `XAUUSD`, not `XAUUSD247`.
- Observed symbol characteristics: digits 3, point/tick size 0.001, contract size 100, minimum volume 0.01. Re-check from the actual terminal before any future risk calculation or execution work.
- Diagnostic confirmed terminal connectivity and recent M5 feed; it did not certify the entire historical dataset.

### Export and initial validation

- Requested up to 500,000 bars; MT5 returned 383,798 records before the provisional boundary.
- Exported 380,485 rows after applying the inclusive provisional start boundary `2021-07-02T10:10:00Z`.
- First exported timestamp: `2021-07-02 10:10:00 UTC`.
- Last exported timestamp: `2026-11-13 21:55:00 UTC`.
- Exact five-minute intervals: 379,077.
- Non-five-minute intervals: 1,407.
- Duplicate rows: 0.
- Invalid OHLC rows: 0.
- Zero tick-volume rows: 0.
- First sustained sequence of 100 consecutive M5 intervals begins at the provisional boundary and continues through 2021-07-02 18:30 UTC.
- Validator status: `REVIEW_REQUIRED`, because irregular intervals still require classification.

The provisional start boundary is not a complete historical integrity certification. The raw export and generated audit files exist only on the user's local machine; their paths and contents are not part of this repository.

---

## 5. Research decision safeguards

Before any strategy research begins on this dataset:

1. Resolve or explicitly disposition the irregular intervals with historical schedule evidence where available.
2. Separate scheduled market closures from possible missing-data/feed interruptions.
3. Review the earliest-history boundary and any known MT5 timeframe anomalies.
4. Confirm the validator's results and document any limitations that remain.
5. Produce a reviewed historical-data quality record in the repository, without committing raw market data.
6. Obtain Roshan's explicit approval to freeze/version the dataset for a named research purpose.

A validator `PASS` alone is not equivalent to research approval. A `REVIEW_REQUIRED` result is not a reason to silently discard irregular intervals. Any exclusion policy must be explicit, justified, reproducible, and approved before use.

---

## 6. Key links

| Resource | Purpose / status |
|---|---|
| [Repository README](../README.md) | Project purpose, target architecture, research lifecycle |
| [Vision](../docs/VISION.md) | Long-term direction |
| [Architecture](../docs/ARCHITECTURE.md) | Architectural principles |
| [Research Principles](../docs/RESEARCH_PRINCIPLES.md) | Research governance |
| [Research tracks](./README.md) | Market-specific research navigation |
| [XAUUSD data workspace](./xauusd/data/README.md) | Data workspace guidance |
| [MT5 pipeline instructions](./xauusd/data/mt5/README.md) | Local setup, diagnostics, export, validation |
| [Issue #9](https://github.com/Roshan-Baghwar/quant-street/issues/9) | Active acquisition and audit work |
| [Historical gap audit progress](./xauusd/data/HISTORICAL_GAP_AUDIT_PROGRESS.md) | Interim evidence log for selected historical irregular intervals; not final approval |
| [Batch gap audit evidence](./xauusd/data/HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md) | Detailed evidence for nine batch-inspected priority gaps, 74 missing buckets, and 36 boundary comparisons; not final approval |
| [Weekend closure and reopening audit](./xauusd/data/WEEKEND_CLOSURE_AUDIT.md) | Consolidated evidence for 249 weekend intervals, reopening-candle screening, 22 flagged events, and the 2021-08-08 candle anomaly; not dataset approval |
| [Audit continuation checkpoint (2026-11-21)](./xauusd/data/AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md) | Consolidated current state: 1,407-gap reconciliation, 99 remaining intervals / 46 patterns, 24 priority cases, and earliest-history boundary probe; not dataset approval |
| [Issue #9 audit progress comment](https://github.com/Roshan-Baghwar/quant-street/issues/9#issuecomment-6892761649) | Earlier detailed runtime and gap-audit checkpoint |
| [Issue #9 continuation comment (2026-11-21)](https://github.com/Roshan-Baghwar/quant-street/issues/9#issuecomment-7058550808) | Latest audit status and next steps, linked to PR #15 |
| [PR #10](https://github.com/Roshan-Baghwar/quant-street/pull/10) | Merged MT5 pipeline implementation |
| [PR #8](https://github.com/Roshan-Baghwar/quant-street/pull/8) | Initial strategy/risk baseline; inspect for exact approved details |

If a linked path or record has moved, search the repository and update this index rather than creating a duplicate source of truth.

---

## 7. How to maintain this checkpoint

Update this file when any of the following occurs:

- A milestone is completed, started, blocked, or materially re-scoped.
- A hypothesis becomes an approved specification, or is rejected/retired.
- A data source, dataset boundary, quality status, or exclusion policy changes.
- A material risk, architecture, or execution decision is approved.
- A PR is merged and changes the next task or authoritative document locations.
- The next action changes enough that a new session could otherwise resume incorrectly.

For each update, preserve:

- checkpoint date;
- current milestone and status;
- completed work with issue/PR/commit links;
- approved decisions versus provisional interpretations;
- unresolved questions and blockers;
- exact next action;
- explicit restrictions on what must not happen yet.

Keep this file concise enough to orient a new session. Put detailed evidence and evolving discussion in the relevant issue, specification, audit report, or PR, then link it here.
