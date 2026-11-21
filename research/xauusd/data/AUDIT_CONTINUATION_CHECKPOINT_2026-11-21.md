# XAUUSD M5 Historical Data Audit — Continuation Checkpoint

> **Checkpoint:** 2026-11-21  
> **Status:** `REVIEW_REQUIRED` — not approved for strategy research  
> **Source:** Local Exness MT5 demo export, server `Exness-MT5Trial8`, symbol `XAUUSD`, timeframe requested as M5  
> **Decision authority:** Roshan Baghwar  
> **Active tracking:** [Issue #9](https://github.com/Roshan-Baghwar/quant-street/issues/9)

This document consolidates the audit state through 2026-11-21 so a new assistant or collaborator can resume without relying on chat history. It supplements, and does not replace, the detailed evidence in [HISTORICAL_GAP_AUDIT_PROGRESS.md](./HISTORICAL_GAP_AUDIT_PROGRESS.md), [HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md](./HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md), and [WEEKEND_CLOSURE_AUDIT.md](./WEEKEND_CLOSURE_AUDIT.md).

## 1. Project objective and governance

QuantStreet is a research-first quantitative trading project. The immediate objective is to establish a trustworthy, reproducible XAUUSD M5 historical dataset before any strategy research. A trading idea is a hypothesis, not an established edge.

- GitHub is the durable source of truth; chat is a replaceable work session.
- Roshan is the final decision authority.
- `main` remains stable; `dev` is the integration branch.
- Work proceeds through scoped branches and PRs into `dev`.
- Roshan manually reviews and merges PRs. Do not auto-merge.
- Do not commit raw market data, archive ZIPs, local CSV reports, generated datasets, temporary scripts, credentials, or account identifiers.
- Do not alter, fill, interpolate, resample, silently delete, or replace source candles.
- No EMA indicator calculations, strategy backtesting, optimisation, paper trading, or live execution until the audit is complete and Roshan explicitly approves the dataset for a named research purpose.

## 2. Source dataset and reproducible acquisition

### Original local export

Original raw CSV (local workstation only):

`XAUUSD_M5_Exness_raw.csv`

Original path on the office desktop:

`C:\Users\Kashyap\Documents\quant-street-dev\quant-street-dev\research\xauusd\data\mt5\output\XAUUSD_M5_Exness_raw.csv`

Original export metadata:
- Retrieval time: `2026-11-15T09:35:54.021548Z`
- Terminal: MetaTrader 5 / MetaQuotes Ltd / build 6314
- Server: `Exness-MT5Trial8`
- Account mode: DEMO
- Symbol: `XAUUSD`
- Requested timeframe: M5
- Requested bar limit: 500,000
- MT5 rows returned before configured boundary: 383,798
- Rows exported after boundary filter: 380,485
- Configured inclusive UTC boundary: `2021-07-02T10:10:00Z`
- First exported bar: `2021-07-02 10:10:00 UTC`
- Last exported bar at original capture: `2026-11-13 21:55:00 UTC`
- Raw fields: `time, open, high, low, close, tick_volume, spread, real_volume, time_utc`

The exporter explicitly applies `df[df["time_utc"] >= start_utc]`; the 3,313 records returned before the boundary were filtered out by configuration. The configured date was not automatically discovered by the exporter.

### Original export validation

- Rows: 380,485
- Duplicate timestamps: 0
- Invalid OHLC rows: 0
- Zero/non-positive tick-volume rows: 0
- Exact five-minute adjacent intervals: 379,077
- Non-five-minute adjacent intervals: 1,407
- Chronological ordering: valid
- Validator status: `REVIEW_REQUIRED` due to irregular intervals requiring disposition

The original raw CSV remains unchanged. All audit work to date has been read-only.

## 3. Earliest-history / timeframe-resolution probe (2026-11-21)

A separate read-only probe was run against the currently available MT5 terminal using the same `copy_rates_from_pos("XAUUSD", TIMEFRAME_M5, 0, 500000)` request.

Results:
- Current rows returned: 385,178
- Earliest returned timestamp: `2016-11-22 00:00:00 UTC`
- Latest returned timestamp: `2026-11-20 21:55:00 UTC`
- Rows before the configured boundary: 3,313
- Rows at/after the configured boundary: 381,865
- Exact M5 intervals among the 3,313 earlier records: 0
- Non-M5 intervals among those earlier records: 3,313

The earlier records appear at daily/hourly timestamps (for example, consecutive `00:00` daily records in 2016 and hourly timestamps on 2021-07-02 from 01:00 to 10:00). The first M5 timestamp is still `2021-07-02 10:10 UTC`, followed by a sustained M5 sequence.

**Boundary conclusion:** retain `2021-07-02 10:10 UTC` as the operational start of this M5 dataset. The 3,313 earlier records are not M5 observations and must not be appended to or treated as M5 data. Phrase the conclusion carefully: this is the first sustained M5 sequence available from the inspected terminal response, not a claim that Exness has no earlier XAUUSD history.

The current probe found 381,865 records at/after the boundary, compared with 380,485 in the original 2026-11-15 export. The terminal's current history is newer and/or otherwise changed since the original capture; do not replace or append to the original export on the basis of this probe. A future fresh export must be a separately versioned acquisition with its own metadata and validation.

Probe output reported no files written or modified. It printed the raw account trade-mode enum as `0`; the original metadata identifies the account mode as DEMO. No account login or credentials are recorded here.

## 4. Full irregular-interval inventory

The original 380,485-row export contains 1,407 adjacent intervals that are not exactly five minutes. These reconcile exactly against the saved local inventory and classification artifacts:

| Observed family | Count | Interpretation |
|---|---:|---|
| Recurring 65-minute clock pattern | 1,059 | Strong recurring pattern; historical schedule verification incomplete |
| Friday-to-Sunday weekend families | 249 | Two recurring timestamp-duration families; historical schedule verification incomplete |
| Remaining irregular intervals | 99 | Outside the two families above; still require disposition |
| **Total** | **1,407** | Exact reconciliation |

The 99 are composed of the 24 previously selected priority cases plus 75 additional intervals. The 75 additional intervals were grouped by exact signature (previous weekday, next weekday, previous UTC clock, next UTC clock, and duration) into 46 patterns. This grouping is a triage aid, not a final schedule classification.

### 4.1 Recurring 65-minute pattern

- 1,059 intervals total.
- Summer-clock timestamp pair: `20:55 → 22:00 UTC` (723).
- Winter-clock timestamp pair: `21:55 → 23:00 UTC` (336).
- Pattern appears consistently across 2021–2026 and shifts around US DST transition periods.
- Current Exness documentation (2026) describes XAUUSD rollover closures consistent with this observed pattern.
- Do not project the current schedule backwards as proof of every historical interval.

Reopening-candle screening:
- 1,059 reopening timestamps present.
- 1,059 basic OHLC-valid candles.
- 1,059 positive tick-volume candles.
- 1,057 following windows continuous; 2 known downstream interruptions cross-reference priority cases #5 and #20.
- Complete six-candle comparisons were generated for all 1,059.
- Low-volume or unusual range is a review flag, not automatic evidence of corruption.

### 4.2 Weekend families

The 249 Friday-to-Sunday intervals are two distinct observed timestamp-difference families:

| Observed interval | Count | UTC timestamp pairs |
|---|---:|---|
| 2,945 minutes | 55 | `20:55→22:00` or `21:55→23:00` |
| 2,950 minutes | 194 | `20:55→22:05` or `21:55→23:05` |

These are differences between adjacent candle timestamps, not direct measurements of market-closed duration. Do not merge the two families or infer historical schedule causes from the pattern alone. The 2026 official Exness Sunday reopen schedule offers limited corroboration for the 2,950-minute family, not historical certification for all years.

Screening findings:
- 249 reopening candles present, OHLC-valid, and positive tick volume.
- Following-window continuity: 54/55 in the 2,945-minute family and 193/194 in the 2,950-minute family.
- 22 range-ratio flags were reviewed candle-by-candle; these are diagnostics, not corruption verdicts.
- One missing post-reopen candle in the flagged-event inspection is the already-known 2026-02-01 23:05 UTC priority case #22.

### 4.3 2021-08-08 candle anomaly

The weekend audit identified a suspect candle at `2021-08-08 22:00 UTC`:
- MT5 OHLC: O 1761.566 / H 1762.462 / L 1701.606 / C 1702.588
- Tick volume: 12,411
- Range: 60.856; body: 58.978; body/range: 0.9691
- Friday final close: 1763.958; weekend open gap: only -2.392
- All 13 expected post-reopening candles through 23:00 were present.
- External archive has no ticks in the 22:00 bucket and first resumes at 22:05:10.158; this does not reconstruct or independently validate the suspect candle.
- The following eleven MT5 candles (22:05–22:55) aggregate to O 1761.566 / H 1762.462 / L 1701.456 / C 1702.788, tick volume 12,393. This is unusually close to the suspect candle's open, high, low, close, and tick volume.

Provisional description: `SUSPECTED_CONTAMINATED_OR_MISAGGREGATED_CANDLE`. The mechanism/root cause is unknown. Do not delete, repair, or overwrite the original row. Any later exclusion must be explicit, separately versioned, and approved.

## 5. Twenty-four priority gap investigations

All 24 original priority cases have been investigated and recorded across the historical progress and batch reports. The intervals are:

1. 2022-02-08 23:45 → 2022-02-09 01:20 (95m)
2. 2022-02-11 02:55 → 03:50 (55m)
3. 2022-02-21 03:10 → 03:50 (40m)
4. 2022-02-22 03:40 → 03:50 (10m)
5. 2024-03-20 22:15 → 22:25 (10m)
6. 2024-08-09 14:10 → 14:25 (15m)
7. 2024-08-28 06:05 → 06:20 (15m)
8. 2024-08-28 06:20 → 06:35 (15m)
9. 2024-08-28 06:40 → 06:50 (10m)
10. 2024-08-28 06:55 → 07:10 (15m)
11. 2024-12-11 07:55 → 08:05 (10m)
12. 2025-01-03 11:45 → 12:45 (60m)
13. 2025-01-06 21:55 → 23:05 (70m)
14. 2025-01-08 18:50 → 19:00 (10m)
15. 2025-01-30 21:55 → 23:05 (70m)
16. 2025-04-14 14:00 → 14:20 (20m)
17. 2025-04-24 20:55 → 22:20 (85m)
18. 2025-11-28 08:10 → 08:55 (45m)
19. 2025-12-07 23:25 → 23:45 (20m)
20. 2025-12-17 23:00 → 23:10 (10m)
21. 2026-01-27 21:55 → 23:10 (75m)
22. 2026-02-01 23:00 → 23:10 (10m)
23. 2026-03-05 21:55 → 23:05 (70m)
24. 2026-04-01 20:55 → 22:15 (80m)

Detailed per-case evidence and provisional assessments remain in the linked progress and batch reports. Some selected cases had external archive activity throughout missing buckets; others had matching archive inactivity; several had partial, anomalous, or inconsistent boundaries. The archive is third-party, unauthenticated, and not proven independent of the MT5 demo feed. Therefore these observations do not establish historical market closure or definitive MT5 data loss.

Examples:
- 2024-08-28: seven missing M5 timestamps (not eleven); external archive activity existed in all seven missing buckets, with mixed boundary OHLC agreement.
- 2024-12-11: archive also had no ticks across the central interruption; cannot distinguish market pause, shared upstream interruption, or archive collection loss.
- 2025-04–2026-04 batch: nine cases, 74 missing buckets, zero external ticks inside those buckets, 36 boundary comparisons; all schedule and integrity labels remain `UNVERIFIED`.

## 6. Remaining 99 intervals: current triage, not final classification

The 99 intervals outside the recurring 65-minute and weekend families were exported to a local detailed table. The 24 priority cases are included in those 99, leaving 75 additional intervals.

- The 75 additional intervals were grouped into 46 exact signatures.
- Repeated calendar-aligned signatures strongly suggest US-market holiday/early-close patterns in several clusters, but no date-specific historical Exness schedule source has yet certified them.
- Examples of repeated groups:
  - Five Monday intervals with `19:10→23:00` clocks around MLK Day / Presidents Day dates (2022–2024).
  - Four Friday-to-Sunday `18:25→23:05` intervals around Thanksgiving weekends (2021–2024).
  - Four Friday-to-Sunday `20:55→23:05` intervals around early-November weekends (2021–2024).
  - Four Friday-to-Sunday `21:55→22:05` intervals around March DST transition weekends (2022–2025).
  - Four Monday `17:10→22:00` intervals around US holiday dates (2022–2023).
  - Four Thursday-to-Sunday `20:55→22:05` intervals around Easter / Good Friday weekends (2022–2025).
  - Three Monday `17:15→22:00` intervals around US holiday dates (2022).
  - Three Monday `19:25→23:00` intervals around January/February holiday dates (2023 and 2026).
  - Two year-end Friday-to-Monday intervals in December 2022 and December 2023.
  - Two Friday `16:55→22:00` intervals in June/July 2026.
  - Two Friday `20:55→23:00` intervals around US DST-ending weekends (2025–2026).
  - Two Monday `18:25→22:00` intervals in May/September 2026.
  - Two Monday `19:10→23:05` intervals around January/February 2025.
- Other one-off groups include holiday-adjacent early closures, Easter/Thanksgiving/Christmas/New Year patterns, and several unexplained clusters.

**Do not label all 75 as confirmed US holidays.** Calendar alignment is a triage clue, not official broker schedule evidence.

Keep special exceptions separate:
- 2022-02-23/24/25 repeated `01:50→03:50 UTC` (120-minute) gaps across three consecutive weekdays.
- 2023-03-13/14/15 repeated `20:55→23:00 UTC` (125-minute) gaps across three consecutive weekdays after the DST transition.
- These clusters are not explained by the current evidence. Do not guess their cause.

Local-only working artifacts include `gap_remaining_families_detailed.csv`, `raw_reconciled_gap_ledger.csv`, `raw_reconciliation_report.txt`, and the 75-group script output. They were not committed because generated CSVs and local reports are excluded from Git. The key findings are summarised here; do not treat a summary table as a substitute for regenerating/verifying local artifacts if exact per-row decisions are needed.

## 7. Third-party archive and official schedule limitations

Third-party archive endpoint used for selected investigations:

`https://ticks.ex2archive.com/ticks/XAUUSD/YYYY/MM/Exness_XAUUSD_YYYY_MM.zip`

- Not an official Exness source.
- Feed identity is unauthenticated.
- Not proven independent from `Exness-MT5Trial8`.
- Similar price offsets/tick counts are not proof of identity or independence.
- External silence does not prove market closure.
- External activity does not prove the MT5 feed was expected to be active.
- Partial candles must not be treated as complete OHLC.

Official Exness help material inspected in November 2026 describes current instrument hours, rollover, DST, weekend reopen, holiday schedules, and possible MT5 Trial-server maintenance. It is current schedule context only. Do not extrapolate it to 2021–2025 without date-specific historical documentation. The exact historical schedule for the user's Trial server has not been established.

## 8. Research handling: proposal only, not approved

A conservative way to finish efficiently is to distinguish:
1. the immutable raw source;
2. a documented audit ledger for every irregular interval;
3. a separately versioned research-eligible dataset or explicit segment/exclusion manifest.

An interval may remain historically `UNVERIFIED` while its affected region is excluded from a particular research dataset. This avoids inventing a cause merely to proceed. However, **no exclusion policy has yet been approved by Roshan**, and no research-eligible dataset has been created or authorised.

Do not implement `RETAIN_CANDLES_SEGMENT_AT_INTERVAL`, `REVIEW_REQUIRED_SEGMENT_AT_INTERVAL`, or `UNRESOLVED_SEGMENT_AT_INTERVAL` as final research policy merely because those provisional labels appear in the local reconciliation ledger. They were diagnostic handling suggestions, not an approved dataset policy.

## 9. Current status and exact next steps

### Completed
- Reproducible MT5 acquisition and validation pipeline merged in PR #10.
- Original 380,485-row export structurally validated; exact reconciliation of 1,407 irregular intervals to the saved inventory and classification artifacts.
- 1,059 recurring 65-minute intervals inventoried and reopening candles screened.
- 249 weekend intervals split into two families and screened; 22 range flags inspected.
- 2021-08-08 candle anomaly investigated and documented without source modification.
- All 24 priority gap cases investigated and recorded.
- 75 additional intervals grouped into 46 exact signatures for pattern-based triage.
- Earliest-history probe confirms the 3,313 pre-boundary records are not M5; retain 2021-07-02 10:10 UTC as the operational M5 boundary.

### Not completed / not approved
- Final per-interval disposition of the remaining 99 irregular intervals.
- Date-specific historical Exness schedule verification for the 99 and other historic intervals.
- Final whole-dataset validation and final audit reconciliation.
- Final research exclusion/segmentation policy.
- Research dataset versioning and explicit Roshan approval.
- Any EMA or other strategy analysis/backtesting.

### Next work sequence
1. Continue from the 99-interval triage. Use the 46 exact signatures and calendar alignment to resolve obvious repeated patterns efficiently, but preserve `UNVERIFIED` where no historical schedule evidence exists.
2. Produce a complete interval-level disposition/exclusion manifest with every one of the 1,407 intervals accounted for. Keep schedule assessment separate from data-integrity assessment.
3. Review the two unexplained clusters (2022-02-23/24/25 and 2023-03-13/14/15) and any genuinely anomalous outliers; do not investigate all 75 individually without a specific evidence question.
4. Run final whole-dataset validation against the unchanged original CSV and reconcile all counts, exclusions, and known candle anomalies.
5. Prepare a final audit report and propose (do not assume) a research-eligibility policy.
6. Obtain Roshan's explicit approval for a named research purpose before any indicator calculations, strategy research, backtest, optimisation, paper trading, or live execution.

**Current decision:** `REVIEW_REQUIRED`. No dataset approval, no research exclusion policy approval, and no strategy work authorisation have been granted.

---

## 10. Related authoritative records

- [Issue #9 — acquisition and audit tracking](https://github.com/Roshan-Baghwar/quant-street/issues/9)
- [Historical gap audit progress](./HISTORICAL_GAP_AUDIT_PROGRESS.md)
- [April 2025–April 2026 batch evidence](./HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md)
- [Weekend closure and reopening audit](./WEEKEND_CLOSURE_AUDIT.md)
- [MT5 pipeline implementation PR #10](https://github.com/Roshan-Baghwar/quant-street/pull/10)
- [PR #12 — priority-gap audit progress](https://github.com/Roshan-Baghwar/quant-street/pull/12)
- [PR #13 — consolidated priority-gap evidence](https://github.com/Roshan-Baghwar/quant-street/pull/13)
- [PR #14 — weekend closure audit](https://github.com/Roshan-Baghwar/quant-street/pull/14)

This checkpoint is a documentation summary, not a certification of the dataset and not authorisation to trade.
