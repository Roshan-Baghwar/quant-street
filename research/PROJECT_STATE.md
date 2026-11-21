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

### Active workstream: XAUUSD historical research data and backtester foundation

**Status:** **Research Dataset v1 approved for controlled historical research and backtester development.** Demo forward-testing and live production are not approved.

- [Issue #9 — Build reproducible Exness MT5 XAUUSD M5 acquisition pipeline](https://github.com/Roshan-Baghwar/quant-street/issues/9) preserves the original acquisition and audit history.
- [PR #10 — Reproducible Exness MT5 XAUUSD M5 pipeline](https://github.com/Roshan-Baghwar/quant-street/pull/10) was merged into `dev` on 2026-11-15.
- [Issue #16 — Close XAUUSD data audit and begin backtesting foundation](https://github.com/Roshan-Baghwar/quant-street/issues/16) records Roshan's explicit approval on 2026-11-21 for controlled historical research and backtester development.
- [Research Dataset v1 manifest](./xauusd/data/RESEARCH_DATASET_V1.md) defines the immutable source identity and mandatory experiment handling.
- [Audit closure report](./xauusd/data/AUDIT_CLOSURE_REPORT_2026-11-21.md) consolidates the structural checks, irregular interval inventory, known anomaly, and limitations.
- [Audit continuation checkpoint](./xauusd/data/AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md) is retained as the historical checkpoint from before research approval.

**Dataset identity:** `xauusd-m5-exness-v1`, original local file `XAUUSD_M5_Exness_raw.csv`, 380,485 rows, 2021-07-02 10:10 UTC through 2026-11-13 21:55 UTC, SHA-256 `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2`. The raw file is local and immutable; it is not committed to Git.

Recorded structural checks: 379,077 exact adjacent five-minute intervals; 1,407 non-five-minute intervals; zero duplicate timestamps, invalid OHLC rows, or zero/non-positive tick-volume rows. All 1,407 irregular intervals reconcile exactly with the saved local gap inventory.

The irregular intervals comprise 1,059 recurring 65-minute patterns, 249 Friday-to-Sunday patterns, and 99 remaining intervals. The 99 include 24 priority cases and 75 additional intervals grouped into 46 exact signatures. Historical schedule certification remains incomplete. The 2021-08-08 22:00 UTC candle remains a suspected anomaly. Third-party Exness-labelled tick archives are unauthenticated diagnostic evidence only. Earlier MT5 records before 2021-07-02 10:10 UTC appeared at daily/hourly resolution, not M5, and are not part of v1.

**Status distinction:** the original validator's `REVIEW_REQUIRED` result remains a valid structural-audit observation. It is distinct from the later research-governance approval. The approval permits controlled research using this exact fingerprint under the manifest; it does not certify every gap or make the dataset production-grade.

**Current next task:** design the reusable, strategy-agnostic backtesting foundation. Further open-ended historical schedule research must not block this work; retain unsupported historical classifications as `UNVERIFIED`.

### Other XAUUSD strategy work

- [PR #8](https://github.com/Roshan-Baghwar/quant-street/pull/8) records the initial strategy/risk baseline and was previously merged into `dev`. Inspect the PR and current files for exact approved details before relying on any parameter or risk figure.
- The EMA Cross-and-Retest Rejection concept is a **research candidate**, not a validated strategy or established edge. Its discussions/specification are separate from the current data-audit task.
- Strategy calculations and historical experiments may proceed under the approved Research Dataset v1 manifest. Strategy-specific testing should follow validation of the generic backtester; optimisation and performance claims require reproducible experiment records and appropriate out-of-sample/robustness checks. Demo forward-testing and live execution remain separately gated.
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
- First sustained sequence of 100 consecutive M5 intervals begins at the operational v1 boundary and continues through 2021-07-02 18:30 UTC.
- Validator status: `REVIEW_REQUIRED`, because irregular intervals still require classification.

The provisional start boundary is not a complete historical integrity certification. The raw export and generated audit files exist only on the user's local machine; their paths and contents are not part of this repository.

---

## 5. Research decision safeguards

The exact source identified by Research Dataset v1 is approved for controlled historical research and backtester development. This approval is conditional on the controls in the dataset manifest:

1. Preserve the original raw CSV unchanged; do not append, repair, fill, interpolate, resample, deduplicate, or silently discard observations.
2. Expose all non-five-minute timestamp intervals as discontinuities. Do not synthesize missing M5 candles or silently bridge gaps.
3. Keep unsupported historical schedule explanations `UNVERIFIED`.
4. Require each experiment to record the dataset version, source SHA-256, code revision, timezone/session assumptions, execution assumptions, and explicit gap/anomaly handling.
5. If affected-data handling is not configured, halt or mark the affected evaluation ineligible rather than silently proceeding.
6. Keep historical gap explanation separate from experiment-level treatment.

The original validator's `REVIEW_REQUIRED` status records structural warnings; it does not override Roshan's later research approval. Conversely, the research approval does not certify all historical gaps or establish production readiness.

Demo forward-testing requires a separate readiness review and explicit approval. Live deployment with real capital requires another separate approval after historical robustness, forward execution, risk, and operational criteria are met. A validator `PASS` or profitable backtest alone is not deployment approval.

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
