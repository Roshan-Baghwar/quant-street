# XAUUSD Historical Data Audit Closure

> **Record date:** 2026-11-21  
> **Research decision:** Approved for controlled historical research and backtester development  
> **Decision authority:** Roshan Baghwar  
> **Decision record:** [Issue #16](https://github.com/Roshan-Baghwar/quant-street/issues/16)  
> **Dataset:** [Research Dataset v1](./RESEARCH_DATASET_V1.md)

## 1. Decision and scope

On 2026-11-21, Roshan explicitly approved the existing XAUUSD M5 dataset for **controlled historical research and backtester development**, subject to the limitations and handling requirements in this report and the Research Dataset v1 manifest.

This approval does **not** certify every historical gap or candle, establish that the dataset is production-grade, validate any trading strategy, or authorise demo forward-testing or live trading. Historical schedule explanations remain incomplete for some intervals. The original raw file is frozen by its recorded SHA-256 fingerprint and must remain unchanged.

This closure records the evidence available at the time of approval. It does not retrospectively change the status of earlier audit checkpoints. The [2026-11-21 continuation checkpoint](./AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md) preserves the audit-time state and detailed investigation history.

## 2. Dataset identity

| Field | Value |
|---|---|
| Dataset version | `xauusd-m5-exness-v1` |
| Source file | `XAUUSD_M5_Exness_raw.csv` |
| Source | Local MetaTrader 5 export |
| Broker/server context | Exness MT5 demo; original server `Exness-MT5Trial8` |
| Instrument | `XAUUSD` |
| Timeframe | M5 |
| Rows | 380,485 |
| First timestamp | 2021-07-02 10:10:00 UTC |
| Last timestamp | 2026-11-13 21:55:00 UTC |
| SHA-256 | `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2` |

The source file resides on Roshan's local workstation and is not committed to Git. Its workstation-specific absolute path is intentionally omitted from this canonical record. The SHA-256 fingerprint identifies the exact approved file; any changed export is a different dataset version and requires its own validation and decision.

## 3. Structural validation

Recorded validation of the original 380,485-row export:

| Check | Result |
|---|---:|
| Total rows | 380,485 |
| Adjacent intervals | 380,484 |
| Exact five-minute intervals | 379,077 |
| Non-five-minute intervals | 1,407 |
| Duplicate timestamps | 0 |
| Invalid OHLC rows | 0 |
| Zero/non-positive tick-volume rows | 0 |
| Raw-derived irregular intervals reconciled to saved inventory | 1,407 / 1,407 |
| Raw-only intervals | 0 |
| Inventory-only intervals | 0 |

These results establish the recorded structural checks and exact gap-inventory reconciliation. They do not prove that every price observation is economically correct, that every interval is a scheduled closure, or that the feed is free of all possible anomalies.

The original validator's `REVIEW_REQUIRED` status correctly described the need to investigate 1,407 non-five-minute intervals. That validator status is not overwritten by this research approval: it is a structural/audit result, while Issue #16 records a separate, explicit decision to proceed with controlled research under documented limitations.

## 4. Irregular interval inventory

All 1,407 non-five-minute adjacent intervals reconcile to the saved local gap inventory and fall into these observed families:

| Observed family | Count | Evidence status |
|---|---:|---|
| Recurring 65-minute clock pattern | 1,059 | Strong recurring pattern; historical schedule verification is incomplete |
| Friday-to-Sunday weekend patterns | 249 | Two recurring duration families; historical schedule verification is incomplete |
| Remaining irregular intervals | 99 | Not fully historically classified |
| **Total** | **1,407** | Exact reconciliation |

The 99 remaining intervals comprise 24 priority cases previously investigated and 75 additional intervals grouped into 46 exact signatures. Repeated calendar alignment can guide triage but does not certify the historical Exness schedule. Two repeated clusters remain especially unexplained:

- 2022-02-23, 2022-02-24, and 2022-02-25: 01:50→03:50 UTC.
- 2023-03-13, 2023-03-14, and 2023-03-15: 20:55→23:00 UTC.

Do not infer a cause for these clusters without evidence. Current broker schedules must not be projected backwards as proof of historic schedules.

The 1,407 intervals are an aggregate reconciliation. The full per-row ledger and supporting local diagnostic artifacts were not committed to Git; this report does not pretend to be a replacement for that local ledger or claim that all 1,407 intervals have a historically certified cause.

## 5. Known candle-level anomaly

The weekend audit identified a suspected anomalous candle at **2021-08-08 22:00 UTC**. Its recorded OHLC and tick-volume characteristics are unusually similar to an aggregation of the following eleven candles, while the third-party archive does not independently reconstruct the candle.

The suspected mechanism is unresolved. Preserve the row exactly as it appears in the raw CSV. Do not repair, delete, replace, or silently exclude it. Experiments that may be affected must explicitly state whether the timestamp is included, excluded, or causes the experiment to halt for review.

See [Weekend closure and reopening audit](./WEEKEND_CLOSURE_AUDIT.md) for the investigation details.

## 6. External evidence limitations

Selected investigations used Exness-labelled tick archives hosted by a third party. These files are unauthenticated, their feed provenance is unknown, and independence from the MT5 demo feed has not been established.

Therefore:
- External tick activity does not prove that the MT5 feed was expected to publish a candle.
- External silence does not prove that the market was closed.
- Similar prices or tick counts do not prove feed identity or independence.
- Partial tick activity must not be treated as complete OHLC evidence.

Official Exness schedule information reviewed during the audit provides current schedule context only. It does not establish the historical schedule of the original server for every date in 2021–2026. The third-party archive is diagnostic evidence only and is not a source for Research Dataset v1.

## 7. Earliest M5 history boundary

A read-only MT5 history probe returned 3,313 records before the configured boundary, but none of those earlier records formed an exact five-minute interval. They appeared at daily/hourly resolution.

Retain **2021-07-02 10:10:00 UTC** as the operational beginning of this M5 dataset. Do not append the earlier daily/hourly records. The later probe returned a newer history snapshot and does not replace or extend the approved original export.

This is a boundary decision for this captured dataset, not a claim that no earlier XAUUSD M5 history exists elsewhere.

## 8. Research-time handling policy

The approval is for research using the exact source identified in Section 2. The following controls apply:

1. **Immutable source:** never modify the raw CSV. No filling, interpolation, resampling, candle repair, silent deletion, or replacement.
2. **Visible time discontinuities:** downstream loaders and backtesters must detect non-five-minute intervals and expose them as discontinuities. They must not manufacture missing candles or assume continuous five-minute time.
3. **No invented historical causes:** retain `UNVERIFIED` where the historical schedule or interruption cause is not established.
4. **Experiment-level decisions:** every experiment must declare its gap and anomaly handling configuration. The engine must not silently choose to discard or bridge affected observations.
5. **Conservative unresolved-data default:** if an experiment has not explicitly configured handling for a discontinuity or the 2021-08-08 anomaly, the run must stop or mark the affected evaluation as not eligible; it must not silently proceed as though the series were continuous and clean.
6. **Reproducibility:** record dataset version, source SHA-256, code revision, parameters, timezone/session assumptions, and the complete data-handling configuration with every experiment.
7. **Separate integrity from schedule interpretation:** whether a gap's cause is known and how an experiment handles that gap are separate fields/decisions.

This policy does not impose a single universal exclusion window around every gap. The strategy/backtester specification must define and record the exact experiment-level treatment before a run. No experiment may alter the source dataset in place.

## 9. Research lifecycle and restrictions

Permitted now:
- Develop a reusable, strategy-agnostic historical backtesting foundation.
- Build and test data-loading, time handling, event ordering, execution simulation, costs, risk, and analytics components.
- Conduct controlled historical research on the approved dataset, provided each experiment follows the manifest and handling policy.

Not approved by this record:
- Treating a backtest result as proof of future profitability.
- Demo forward-testing or paper trading.
- Live trading, broker order placement, or deployment with real capital.
- Claiming complete historical schedule certification or production-grade data integrity.

Progression remains gated:

1. Historical research and engine validation.
2. Demo forward-testing over meaningful trade-count, market-regime, and operational coverage, with execution and risk behavior reviewed.
3. Separate explicit approval for any controlled production deployment with real capital.

A profitable backtest alone is insufficient to advance a strategy.

## 10. Related records

- [Issue #16 — Research approval and backtester foundation](https://github.com/Roshan-Baghwar/quant-street/issues/16)
- [Research Dataset v1 manifest](./RESEARCH_DATASET_V1.md)
- [2026-11-21 audit continuation checkpoint](./AUDIT_CONTINUATION_CHECKPOINT_2026-11-21.md)
- [Historical gap audit progress](./HISTORICAL_GAP_AUDIT_PROGRESS.md)
- [2025-04 to 2026-04 batch evidence](./HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md)
- [Weekend closure and reopening audit](./WEEKEND_CLOSURE_AUDIT.md)
- [Issue #9 — acquisition pipeline and audit history](https://github.com/Roshan-Baghwar/quant-street/issues/9)

---

**Closure statement:** the original dataset is approved for controlled historical research and backtester development with the limitations and controls above. It is not certified as gap-free, every historical gap is not explained, and no forward-testing or live-capital deployment is authorised.
