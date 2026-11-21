# QuantStreet Project State

> **Purpose:** Recovery entry point for a fresh ChatGPT session or authorised collaborator. Inspect the current repository and linked GitHub records before continuing.
>
> **Last updated:** 2026-11-21  
> **Repository:** [Roshan-Baghwar/quant-street](https://github.com/Roshan-Baghwar/quant-street)  
> **Integration branch:** `dev`  
> **Decision authority:** Roshan Baghwar

## 1. Current decision and milestone

**Current milestone: research-data foundation and strategy-agnostic backtester development.**

On 2026-11-21, Roshan explicitly approved the existing Exness MT5 XAUUSD M5 source for **controlled historical research and backtester development**, subject to the documented limitations and experiment-level handling requirements.

This is not approval for demo forward-testing, live execution, or real-capital deployment. A profitable historical backtest alone is not sufficient to advance a strategy.

Authoritative records:
- [Issue #16 — Close XAUUSD data audit and begin backtesting foundation](https://github.com/Roshan-Baghwar/quant-street/issues/16)
- [Research Dataset v1 manifest](./xauusd/data/RESEARCH_DATASET_V1.md)
- [Audit closure report](./xauusd/data/AUDIT_CLOSURE_REPORT_2026-11-21.md)
- [Original audit continuation checkpoint](./xauusd/data/AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md), retained as historical evidence of the earlier audit-time status.

## 2. Project governance

- GitHub is QuantStreet's durable project memory and source of truth.
- Roshan is the final decision authority.
- Chat is where we think. Git is where QuantStreet remembers.
- Keep `main` stable and `dev` as the integration branch.
- Use scoped task branches and PRs into `dev`.
- Roshan manually reviews and merges PRs. Do not auto-merge.
- Preserve uncertainty, negative results, and historical decision context.
- Do not commit raw market data, generated datasets, local audit outputs, credentials, or account identifiers.
- Do not silently turn a hypothesis or provisional interpretation into an approved fact.

### Fresh-session recovery

1. Read this file, the root README, [Vision](../docs/VISION.md), [Architecture](../docs/ARCHITECTURE.md), and [Research Principles](../docs/RESEARCH_PRINCIPLES.md).
2. Inspect current `dev` and `main` heads, recent commits, active issues, and relevant PRs/comments.
3. Read the linked dataset manifest, audit report, and strategy specifications.
4. Reconcile this checkpoint with current GitHub state; newer approved records take precedence.
5. State what is completed, approved, unresolved, and the exact next task before making changes.

## 3. Dataset v1 — approved scope and identity

| Attribute | Value |
|---|---|
| Dataset ID | `xauusd-m5-exness-v1` |
| Source file | `XAUUSD_M5_Exness_raw.csv` |
| Broker/server context | Exness MT5 demo / `Exness-MT5Trial8` |
| Instrument / timeframe | XAUUSD / M5 |
| Rows | 380,485 |
| Coverage | 2021-07-02 10:10 UTC to 2026-11-13 21:55 UTC |
| SHA-256 | `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2` |
| Storage | Local only; immutable; not committed to Git |

Recorded structural checks:
- 379,077 exact adjacent five-minute intervals.
- 1,407 non-five-minute adjacent intervals.
- 0 duplicate timestamps, 0 invalid OHLC rows, and 0 zero/non-positive tick-volume rows in the recorded audit.
- All 1,407 irregular intervals reconcile exactly with the saved local gap inventory.

The 1,407 intervals comprise 1,059 recurring 65-minute patterns, 249 Friday-to-Sunday patterns, and 99 remaining intervals. The 99 include 24 priority cases and 75 additional intervals grouped into 46 exact signatures. Historical schedule certification is incomplete.

Known limitation: the 2021-08-08 22:00 UTC candle is suspected anomalous and remains unresolved. Third-party Exness-labelled tick archives are unauthenticated diagnostic evidence, not authoritative data. Earlier MT5 records before 2021-07-02 10:10 UTC appeared at daily/hourly resolution, not M5, and are not included in v1.

**Important status distinction:** the original validator's `REVIEW_REQUIRED` result remains a valid record of its structural warning. It is not the current research-governance status. Roshan's later approval permits controlled research using this exact fingerprint under the manifest; it does not certify all intervals or make the data production-grade.

## 4. Data handling requirements

- Preserve the raw source exactly. No modification, append, repair, fill, interpolation, resampling, deduplication, or silent deletion.
- Expose non-five-minute intervals as time discontinuities. Never synthesize missing M5 bars or silently bridge gaps.
- Retain `UNVERIFIED` where historical schedule causes are not established.
- Every experiment must record dataset ID, source SHA-256, code revision, parameters, timezone/session assumptions, execution assumptions, and explicit gap/anomaly handling.
- If an experiment has not declared how it handles an affected discontinuity or the suspected 2021-08-08 candle, halt or mark the affected evaluation ineligible rather than silently proceeding.
- Historical explanation of a gap and experiment-level treatment of that gap are separate decisions.

See the [Research Dataset v1 manifest](./xauusd/data/RESEARCH_DATASET_V1.md).

## 5. Current work sequence

1. **Complete audit closure and dataset governance** — report and manifest are being added in the current documentation PR.
2. **Backtester architecture** — define a strategy-agnostic engine: data loading, event ordering and candle timing, session/time handling, strategy interface, order/position lifecycle, execution assumptions, spread/commission/slippage, risk controls, analytics, and experiment provenance.
3. **Engine implementation and validation** — small PRs; synthetic datasets and hand-calculated cases first; explicit tests for look-ahead bias, gaps, order timing, fills, costs, and risk.
4. **Historical strategy experiments** — only after the engine's behavior is validated; keep each strategy hypothesis and experiment independent.
5. **Demo forward-testing** — separate readiness decision based on meaningful trade counts, regime coverage, execution quality, risk handling, and operational stability.
6. **Controlled production** — requires separate explicit approval for real capital, risk limits, monitoring, and independent strategy disable/rollback.

The next engineering task after the documentation milestone is the backtester architecture specification. Do not let further open-ended historical schedule research block this work; preserve unsupported historical classifications as `UNVERIFIED`.

## 6. Other strategy work

- [PR #8](https://github.com/Roshan-Baghwar/quant-street/pull/8) contains the initial strategy/risk baseline; inspect its current merged files before relying on exact parameters.
- EMA Cross-and-Retest Rejection remains a research candidate, not a validated edge. It may be among the first strategies tested after the generic engine is validated, but it must not dictate the engine architecture.
- Magic Levels and other strategy candidates require their own explicit specifications, experiments, and evidence.
- No strategy is approved for live deployment by the dataset research approval.

## 7. Repository architecture and links

QuantStreet is research-first and market-extensible. Keep strategy-specific logic under its market research track; introduce shared infrastructure only when justified by concrete use cases.

- [Root README](../README.md)
- [Architecture](../docs/ARCHITECTURE.md)
- [Research Principles](../docs/RESEARCH_PRINCIPLES.md)
- [Research tracks](./README.md)
- [XAUUSD data workspace](./xauusd/data/README.md)
- [MT5 acquisition pipeline](./xauusd/data/mt5/README.md)
- [Issue #9 — MT5 acquisition and audit history](https://github.com/Roshan-Baghwar/quant-street/issues/9)
- [Issue #16 — research approval and backtester foundation](https://github.com/Roshan-Baghwar/quant-street/issues/16)
- [PR #10 — MT5 acquisition pipeline](https://github.com/Roshan-Baghwar/quant-street/pull/10)
- [PR #15 — audit continuation checkpoint](https://github.com/Roshan-Baghwar/quant-street/pull/15)

## 8. Update discipline

Update this checkpoint when a material decision, milestone, dataset identity, approval scope, blocker, or next action changes. Put detailed evidence in its authoritative report/specification and link it here. Preserve the distinction between completed work, approved decisions, provisional interpretations, and unresolved questions.
