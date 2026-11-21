# Research Dataset v1 — XAUUSD M5 Exness

> **Dataset ID:** `xauusd-m5-exness-v1`  
> **Status:** Approved for controlled historical research and backtester development  
> **Approval authority:** Roshan Baghwar  
> **Approval record:** [Issue #16](https://github.com/Roshan-Baghwar/quant-street/issues/16)  
> **Audit record:** [Audit closure report](./AUDIT_CLOSURE_REPORT_2026-11-21.md)

## 1. Immutable source identity

| Attribute | Value |
|---|---|
| Dataset ID | `xauusd-m5-exness-v1` |
| Source filename | `XAUUSD_M5_Exness_raw.csv` |
| Source format | CSV exported from MetaTrader 5 |
| Broker/platform | Exness MT5 demo |
| Original server | `Exness-MT5Trial8` |
| Instrument | `XAUUSD` |
| Timeframe | M5 |
| Row count | 380,485 |
| First timestamp | 2021-07-02 10:10:00 UTC |
| Last timestamp | 2026-11-13 21:55:00 UTC |
| SHA-256 | `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2` |
| Source storage | Roshan's local research workstation; not stored in Git |

The SHA-256 value is the identity of the approved source file. A file with a different fingerprint, row count, or coverage is not this dataset version. Do not overwrite v1 with a later MT5 export.

## 2. Approval scope

Approved:
- Controlled historical research.
- Development and validation of the strategy-agnostic backtesting engine.
- Experiments that record their source identity and explicitly configure handling of data discontinuities and known anomalies.

Not approved:
- Demo forward-testing or paper trading.
- Live order execution or real-capital deployment.
- Claims that every historical gap has a confirmed schedule explanation.
- Claims that the dataset is production-grade or guarantees reliable future execution.

The approval is documented in Issue #16. It is distinct from the original validator status and does not convert unresolved evidence into verified facts.

## 3. Recorded structural checks

- 380,485 source rows.
- 379,077 adjacent intervals exactly five minutes apart.
- 1,407 adjacent intervals not exactly five minutes.
- 0 duplicate timestamps.
- 0 invalid OHLC rows in the recorded structural audit.
- 0 zero/non-positive tick-volume rows in the recorded structural audit.
- Exact reconciliation of all 1,407 irregular intervals against the saved local gap inventory.

These are the recorded checks, not a guarantee that every possible market-data defect has been detected.

## 4. Known limitations

- 1,059 intervals form a recurring 65-minute clock pattern; historical schedule verification is incomplete.
- 249 intervals are Friday-to-Sunday patterns in two duration families; historical schedule verification is incomplete.
- 99 remaining intervals are not fully historically classified. They include 24 priority cases and 75 additional intervals grouped into 46 exact signatures.
- Two repeated unexplained clusters remain: 2022-02-23/24/25 (01:50→03:50 UTC) and 2023-03-13/14/15 (20:55→23:00 UTC).
- The 2021-08-08 22:00 UTC candle is suspected anomalous; its cause is unresolved.
- Third-party Exness-labelled tick archives used in selected investigations are unauthenticated and not proven independent of the original feed.
- Earlier MT5 records before 2021-07-02 10:10 UTC appeared at daily/hourly resolution, not M5. They are not part of this dataset.

See the [audit closure report](./AUDIT_CLOSURE_REPORT_2026-11-21.md) for the full evidence summary and restrictions.

## 5. Mandatory experiment provenance

Every experiment using this dataset must record at minimum:

- `dataset_id`: `xauusd-m5-exness-v1`
- `source_sha256`: the exact fingerprint above
- `source_filename`: `XAUUSD_M5_Exness_raw.csv`
- `code_revision`: Git commit SHA
- `experiment_id` and strategy/specification version
- `timezone` and session/calendar assumptions
- `gap_handling_policy` and any explicit affected-window rules
- `anomaly_handling_policy`, including treatment of 2021-08-08 22:00 UTC
- Spread, commission, slippage, fill, and other execution assumptions where applicable
- Parameters and risk configuration

An experiment that cannot identify the exact source fingerprint is not reproducible and must not be reported as a v1 result.

## 6. Data handling contract

### Source preservation

- Treat the source CSV as immutable.
- Do not edit, append to, replace, reorder, deduplicate, fill, interpolate, or resample the raw file.
- Do not silently discard rows or gaps.
- Derived data, if later needed, must be a separately versioned artifact with its transformation code and provenance. It must never be represented as the raw source.

### Time discontinuities

- Preserve source timestamps and expose every non-five-minute adjacent interval to downstream components.
- Never synthesize missing M5 candles.
- Never assume that two adjacent rows separated by more than five minutes represent an ordinary five-minute transition.
- Historical cause and experiment treatment are separate. An interval may remain `UNVERIFIED` while an experiment makes an explicit handling decision.

### Experiment-level handling

Each experiment must declare a gap policy and anomaly policy. The engine must not silently select an exclusion or bridge rule.

Until an experiment explicitly defines handling:
- A discontinuity affecting the evaluated sequence must halt or invalidate that affected evaluation rather than be silently bridged.
- The suspected 2021-08-08 22:00 UTC candle must be flagged; if its treatment is not declared, any evaluation that uses it must halt or be marked ineligible.

The exact treatment and any exclusion windows must be stated in the experiment configuration and results. This manifest does not prescribe one universal exclusion window for all strategies.

### Classification vocabulary

Where historical evidence is incomplete, use `UNVERIFIED`. Do not turn a recurring pattern, current broker schedule, or third-party archive observation into a confirmed historical cause without supporting evidence.

## 7. Versioning rules

- This manifest defines v1 by the source fingerprint, not by a mutable filename.
- Any changed source file requires a new dataset version and a new audit/approval decision.
- A changed data-handling policy must be versioned and recorded with affected experiments.
- Never silently revise previously reported experiment inputs or results.
- Preserve the original source and all prior experiment records.

## 8. Research lifecycle

1. Historical research and backtester validation may proceed under this manifest.
2. Demo forward-testing requires a separate readiness review and explicit approval.
3. Real-capital production deployment requires a separate explicit approval after historical robustness, forward execution, risk, and operational criteria are met.

**Research approval is not trading authorisation.**
