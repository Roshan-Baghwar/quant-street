# XAUUSD M5 Historical Gap Audit — Progress Record

> **Status:** Interim evidence log; not a final dataset-quality approval.  
> **Audit checkpoint:** 2026-11-19  
> **Repository:** `Roshan-Baghwar/quant-street`  
> **Related work:** [Issue #9](https://github.com/Roshan-Baghwar/quant-street/issues/9)  
> **Dataset:** Local Exness MT5 XAUUSD M5 export, 2021-07-02 10:10 UTC through 2026-11-13 21:55 UTC.

## 1. Purpose and scope

This document preserves targeted investigations of selected irregular intervals in the local MT5 export. It records observed evidence and provisional interpretations only.

The local MT5 raw CSV, third-party archive ZIPs, and one-off Python inspection scripts remain on the user's workstation. **None of those files or raw market data are committed to GitHub.** No source dataset was modified, repaired, filled, interpolated, resampled, or replaced during these investigations.

The external archives were obtained from a third-party Exness-labelled archive endpoint:

`https://ticks.ex2archive.com/ticks/XAUUSD/YYYY/MM/Exness_XAUUSD_YYYY_MM.zip`

This endpoint is not official Exness documentation. The archive's feed identity has not been authenticated, and it has not been proven to be the same feed as the user's `Exness-MT5Trial8` demo terminal. Treat it as **corroborating evidence of limited provenance**, not as authoritative broker data or guaranteed independent confirmation.

## 2. Interpretation vocabulary

Two dimensions must remain separate:

- `schedule_assessment`: whether the observed interval is explained by a verified trading schedule.
- `data_integrity_assessment`: whether evidence suggests missing bars during a period when market/feed activity was expected.

Provisional labels used in this report:

- `SCHEDULED_CLOSURE`
- `EXTENDED_SCHEDULED_CLOSURE`
- `POSSIBLE_DATA_INTERRUPTION`
- `UNVERIFIED`

A provisional possible interruption is not a confirmed MT5 defect. External archive inactivity does not prove that the market was closed; external activity does not prove the two feeds are identical.

## 3. Investigated intervals

### 3.1 February 2022

#### 2022-02-08 23:45 → 2022-02-09 01:20 UTC — 95 minutes

- MT5 interval is irregular.
- Third-party archive records ticks at 23:45 and resumes at 01:03; no ticks were present from 23:47 through 01:02.
- Archive contained 719 ticks across 19 distinct minutes in the inspected period.
- External archive therefore also has a substantial interruption and cannot independently establish what happened throughout the MT5 gap.
- **Provisional:** schedule `UNVERIFIED`; data integrity `UNVERIFIED`.

#### 2022-02-11 02:55 → 03:50 UTC — 55 minutes

- External archive recorded 1,984 ticks, with activity in all 55 intervening one-minute buckets.
- This is consistent with activity during the period in which the MT5 series has no M5 bars.
- At 02:55, external OHLC was 1826.575 / 1826.950 / 1826.497 / 1826.760 versus MT5 1826.637 / 1827.012 / 1826.559 / 1826.972.
- At 03:50, external OHLC was 1825.398 / 1825.601 / 1825.335 / 1825.480 versus MT5 1825.452 / 1825.663 / 1825.452 / 1825.543.
- Price differences show that the feeds are not exactly interchangeable.
- The official Exness special closure notice found for 2022-02-21 does not explain this 2022-02-11 interval.
- **Provisional:** schedule `UNVERIFIED`; data integrity `POSSIBLE_DATA_INTERRUPTION`.

#### 2022-02-21 03:10 → 03:50 UTC — 40 minutes

- External archive recorded 1,693 ticks across all 40 intervening minutes.
- At 03:50, external OHLC was 1897.373 / 1897.566 / 1897.309 / 1897.387; MT5 was 1897.594 / 1897.629 / 1897.371 / 1897.448.
- An official Exness notice dated 2022-02-17 described a special XAU/XAG closure on 2022-02-21 from 19:15 to 23:05 UTC. That notice does not explain the 03:10–03:50 interval.
- **Provisional:** schedule `UNVERIFIED`; data integrity `POSSIBLE_DATA_INTERRUPTION`.

#### 2022-02-22 03:40 → 03:50 UTC — 10 minutes

- External archive recorded 384 ticks across the two five-minute buckets in the inspected boundary window, including activity in the missing 03:45 bucket.
- At 03:50, external OHLC was 1909.500 / 1909.522 / 1908.596 / 1908.602; MT5 was 1909.417 / 1909.520 / 1908.683 / 1908.688.
- **Provisional:** schedule `UNVERIFIED`; data integrity `POSSIBLE_DATA_INTERRUPTION`.

### 3.2 March 20, 2024 — 22:15 → 22:25 UTC — 10 minutes

- The MT5 series has a single missing M5 candle at 22:20.
- The external archive recorded 215 ticks, all in the 22:15 bucket. Its last tick was 22:16:15.437; no ticks were recorded in the 22:20 bucket.
- The external archive resumed at 22:25, but its first tick in that bucket was not until 22:26:02 approximately; the boundary candle is incomplete.
- The external 22:25–22:30 Bid candle was 2206.782 / 2209.055 / 2206.176 / 2207.684 versus MT5 2206.903 / 2209.176 / 2206.297 / 2207.805. The OHLC difference is consistently about -0.121, but the external candle's first part is absent.
- The inspected external Bid range during 22:15 activity was unusually wide (2192.646–2211.275); this is descriptive evidence, not proof of the interruption's cause.
- **Provisional:** schedule `UNVERIFIED`; data integrity `UNVERIFIED`; external evidence `INCOMPLETE / ANOMALOUS`.

### 3.3 August 9, 2024 — 14:10 → 14:25 UTC — 15 minutes

- The MT5 series is missing the 14:15 and 14:20 M5 candles.
- External archive recorded 3,650 ticks continuously across all three five-minute buckets from 14:10 through 14:24:59.521.
- External 14:25 OHLC was 2429.721 / 2432.275 / 2429.512 / 2432.067 versus MT5 2430.234 / 2432.331 / 2429.866 / 2432.124.
- Continuous external activity is strong evidence that this archive saw activity during the MT5 gap. Feed identity remains unverified.
- **Provisional:** schedule `UNVERIFIED`; data integrity `POSSIBLE_DATA_INTERRUPTION`.

### 3.4 August 28, 2024 — four-gap cluster

The four MT5 timestamp intervals and actual missing candles are:

| MT5 timestamps bracketing gap (UTC) | Missing M5 candle timestamps | Missing bars |
|---|---|---:|
| 06:05 → 06:20 | 06:10, 06:15 | 2 |
| 06:20 → 06:35 | 06:25, 06:30 | 2 |
| 06:40 → 06:50 | 06:45 | 1 |
| 06:55 → 07:10 | 07:00, 07:05 | 2 |
| **Total** | | **7** |

**Correction:** an earlier conversational count of 11 missing bars was incorrect. It counted gap intervals rather than missing candle timestamps. The correct total is **7 missing M5 candles**.

External archive findings:

- All 14 external five-minute buckets from 06:05 through 07:10 had ticks; the inspection was extended through 07:15 to include the final boundary candle.
- The 7 missing MT5 candle timestamps all had external tick activity.
- External activity was continuous across the inspected window, with 530–811 ticks per five-minute bucket in the 06:05–07:10 section.
- Boundary OHLC comparisons were mixed. Some values were close, while several showed larger differences; a stable offset or identical feed cannot be assumed.
- External tick volume differs from MT5 tick volume and should not be compared as though it were the same feed counter.
- **Provisional:** schedule `UNVERIFIED`; data integrity `POSSIBLE_DATA_INTERRUPTION`; external evidence `STRONG_CONTINUOUS_ACTIVITY`; feed identity unverified.

### 3.5 December 11, 2024 — 07:55 → 08:05 UTC — 10 minutes

**Actual missing candle count:** one M5 candle, timestamped 08:00 UTC. The 07:55 and 08:05 MT5 candles exist.

External archive minute distribution:

- 07:50–07:56: ticks recorded; last tick 07:56:49.732.
- 07:57–08:04: zero ticks in each of the eight minutes.
- 08:05: activity resumed at 08:05:36.362.
- 08:06–08:09: sustained activity resumed.

Boundary comparisons:

| Candle UTC | External ticks | MT5 tick volume | External − MT5 OHLC |
|---|---:|---:|---|
| 07:50 | 703 | 705 | -0.056, -0.057, -0.056, -0.056 |
| 07:55 (partial external coverage) | 239 | 240 | -0.056, -0.056, -0.016, -0.056 |
| 08:00 | 0 | Missing | Not comparable |
| 08:05 (external begins 36 sec late) | 2,539 | 2,550 | -0.056, -0.056, -0.056, -0.056 |

- The very close OHLC and tick-count agreement suggests the archive may be closely related to the MT5 feed; it is not proven to be independent.
- Both datasets show an interruption. The third-party archive itself has no recorded ticks for the central eight-minute period.
- This evidence does not establish whether the cause was a market/session pause, a shared upstream feed interruption, or archive collection loss.
- **Provisional:** schedule `UNVERIFIED`; data integrity `UNVERIFIED`; external evidence `MATCHING INTERRUPTION`; feed identity not authenticated.

## 4. Cross-case conclusions

1. Third-party tick archives can provide useful targeted evidence, but their provenance and relationship to the MT5 demo feed are not authenticated.
2. External activity throughout an MT5 gap supports a possible MT5-specific history/data interruption, but does not prove it.
3. Matching inactivity in both sources does not prove a scheduled market closure. It may reflect a market pause, shared upstream feed interruption, or archive collection failure.
4. Partial boundary candles must not be treated as complete OHLC candles.
5. Price offsets observed on particular dates are local observations only; do not apply them as a general feed conversion.
6. Do not reconstruct or insert external candles into the MT5 source dataset.
7. Keep schedule assessment separate from data-integrity assessment. Current schedule documentation must not be projected backwards onto historical dates without date-specific evidence.

## 5. Current audit disposition

| Date / interval | Schedule assessment | Data-integrity assessment |
|---|---|---|
| 2022-02-08 23:45 → 01:20 | `UNVERIFIED` | `UNVERIFIED` |
| 2022-02-11 02:55 → 03:50 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` |
| 2022-02-21 03:10 → 03:50 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` |
| 2022-02-22 03:40 → 03:50 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` |
| 2024-03-20 22:15 → 22:25 | `UNVERIFIED` | `UNVERIFIED` |
| 2024-08-09 14:10 → 14:25 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` |
| 2024-08-28 cluster | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` |
| 2024-12-11 07:55 → 08:05 | `UNVERIFIED` | `UNVERIFIED` |

These are **provisional investigation outcomes**, not final classifications of all 1,407 irregular intervals.

**Dataset status remains: `REVIEW_REQUIRED` — NOT APPROVED FOR STRATEGY RESEARCH.**

## 6. Next actions

1. Continue the priority-gap investigation with 2025-01-03 11:45 → 12:45 UTC.
2. Continue the remaining short-gap cases and investigate the longer 75–95-minute intervals.
3. Obtain date-specific official historical Exness schedule evidence where available.
4. Maintain separate schedule and integrity assessments for each interval.
5. Update the validator/reporting workflow to distinguish expected closures from unexplained gaps without modifying source data.
6. Do not begin EMA calculations, strategy backtesting, optimisation, paper trading, or live execution until the dataset audit is complete and Roshan explicitly approves the dataset for a named research purpose.

---
This report is an interim audit evidence log. It does not certify the external archive, establish feed identity, approve an exclusion policy, or approve the MT5 dataset for research.


## 7. Addendum — January 2025 and batch investigations through 2026-04-01

> **Addendum date:** 2026-11-19  
> This addendum extends the earlier checkpoint above. Where the earlier “Next actions” section refers to January 2025 investigations as future work, this addendum supersedes that sequence: those four January 2025 cases and the nine batch cases below have now been inspected.

### 7.1 January 2025 investigations

The January 2025 third-party archive was inspected for four priority intervals:

| MT5 interval (UTC) | Missing M5 bars | External ticks in missing interval | External archive observation | Provisional disposition |
|---|---:|---:|---|---|
| 2025-01-03 11:45 → 12:45 | 11 | 0 | Archive silent during gap; 915 ticks in inspection window. Boundary candles and tick counts were broadly close to MT5, with the familiar approximately -0.056 price difference. | Schedule `UNVERIFIED`; integrity `UNVERIFIED` |
| 2025-01-06 21:55 → 23:05 | 13 | 0 | Archive silent from 22:00 through 23:00; 635 ticks in inspection window. Boundary tick counts closely matched MT5 and OHLC showed the familiar approximate offset. | Schedule `UNVERIFIED`; integrity `UNVERIFIED` |
| 2025-01-08 18:50 → 19:00 | 1 | 0 | Archive had no ticks from 18:55 through 19:02; activity resumed at 19:03:59.889. Boundary tick counts were broadly similar, but the resumed 19:00 bucket began late. | Schedule `UNVERIFIED`; integrity `UNVERIFIED` |
| 2025-01-30 21:55 → 23:05 | 13 | 0 | Archive silent from 21:58 through 23:05; first resumed tick was 23:06:53.392. Boundary OHLC values were close to MT5, generally around the familiar price offset. | Schedule `UNVERIFIED`; integrity `UNVERIFIED` |

For all four intervals, the archive and MT5 both show inactivity across the missing buckets. Because the archive is not authenticated as an independent feed, matching inactivity cannot distinguish a market pause from shared upstream interruption or archive collection loss.

### 7.2 April 2025–April 2026 batch investigation

The nine remaining priority cases were inspected in one batch using seven monthly archives. The detailed evidence, all 36 boundary comparisons, per-gap tick activity, method, and limitations are recorded in [HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md](./HISTORICAL_GAP_AUDIT_BATCH_2025-04_TO_2026-04.md).

Aggregate results:

- 9 gaps inspected.
- 74 expected missing M5 buckets.
- 0 external ticks in those 74 missing buckets.
- 36 boundary comparison rows generated.
- All nine schedule assessments remain `UNVERIFIED`.
- All nine data-integrity assessments remain `UNVERIFIED`.
- External evidence descriptor for these nine cases: `MATCHING INTERRUPTION`.

Boundary comparison quality was mixed. G17 (2025-04-24) and G21 (2026-01-27) showed close numerical agreement at most selected boundaries. G16, G18, G19, G20, G22, G23, and G24 had anomalous, incomplete, low-activity, or inconsistent boundary observations. These comparisons do not authenticate feed identity or establish independence.

### 7.3 Consolidated disposition of the 24 priority cases

| Priority case | Schedule assessment | Data-integrity assessment | Evidence note |
|---|---|---|---|
| 2022-02-08 23:45 → 2022-02-09 01:20 | `UNVERIFIED` | `UNVERIFIED` | External archive also interrupted |
| 2022-02-11 02:55 → 03:50 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` | External activity across all missing minutes |
| 2022-02-21 03:10 → 03:50 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` | External activity across all missing minutes |
| 2022-02-22 03:40 → 03:50 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` | External activity in missing buckets |
| 2024-03-20 22:15 → 22:25 | `UNVERIFIED` | `UNVERIFIED` | External evidence incomplete/anomalous |
| 2024-08-09 14:10 → 14:25 | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` | Continuous external activity in both missing buckets |
| 2024-08-28 four-gap cluster | `UNVERIFIED` | `POSSIBLE_DATA_INTERRUPTION` | External activity in all 7 actual missing candles |
| 2024-12-11 07:55 → 08:05 | `UNVERIFIED` | `UNVERIFIED` | Both datasets show an interruption |
| 2025-01-03 11:45 → 12:45 | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity |
| 2025-01-06 21:55 → 23:05 | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity |
| 2025-01-08 18:50 → 19:00 | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity |
| 2025-01-30 21:55 → 23:05 | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity |
| 2025-04-14 14:00 → 14:20 (G16) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; anomalous boundary |
| 2025-04-24 20:55 → 22:20 (G17) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; close boundary agreement |
| 2025-11-28 08:10 → 08:55 (G18) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; weak boundary corroboration |
| 2025-12-07 23:25 → 23:45 (G19) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; inconsistent boundary agreement |
| 2025-12-17 23:00 → 23:10 (G20) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; partial boundaries |
| 2026-01-27 21:55 → 23:10 (G21) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; close boundary agreement |
| 2026-02-01 23:00 → 23:10 (G22) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; low-activity/anomalous boundaries |
| 2026-03-05 21:55 → 23:05 (G23) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; inconsistent boundary agreement |
| 2026-04-01 20:55 → 22:15 (G24) | `UNVERIFIED` | `UNVERIFIED` | Matching archive inactivity; inconsistent/partial boundaries |

The four August 28 intervals are counted as four priority cases, with seven actual missing M5 candles in total. The table therefore contains 24 priority cases.

### 7.4 Current scope and next actions

The targeted investigation of all 24 priority cases is complete. The recurring 65-minute interval inventory and the 249-event weekend-family screening have also been completed as pattern and candle-screening exercises. Neither exercise certifies every historical schedule or completes the full dataset audit.

The original 1,407 irregular adjacent intervals now reconcile by observed pattern scope:

- 1,059 recurring 65-minute intervals;
- 249 Friday-to-Sunday weekend-family intervals;
- 99 remaining irregular intervals outside those two recurring families.

The weekend investigation is consolidated in [XAUUSD M5 Weekend Closure and Reopening Audit](./WEEKEND_CLOSURE_AUDIT.md). Its conclusions remain provisional where historical schedule evidence is unavailable. The 2021-08-08 reopening candle is recorded as a suspected contaminated or misaggregated candle; its root cause is unknown and the original source row remains unchanged.

Next actions:

1. Investigate the remaining 99 irregular intervals using reproducible evidence and date-specific historical schedule sources where available.
2. Preserve the distinction between observed timestamp patterns and verified historical market schedules; do not extrapolate current schedules backwards.
3. Review the earliest-history boundary and known historical timeframe-resolution anomaly.
4. Document remaining uncertainty and any proposed exclusion policy before asking for dataset approval.

**Dataset status remains `REVIEW_REQUIRED` — NOT APPROVED FOR EMA calculations, strategy backtesting, optimisation, paper trading, or live execution.**


## 8. Weekend closure family audit — 2026-11-19

The 249 Friday-to-Sunday irregular intervals were separated into two exact timestamp-duration families and screened for reopening-candle integrity. The detailed consolidated report is [XAUUSD M5 Weekend Closure and Reopening Audit](./WEEKEND_CLOSURE_AUDIT.md).

Summary:

- 55 intervals are 2,945 minutes; 194 intervals are 2,950 minutes. The five-minute distinction is retained.
- All 249 reopening candles were present, had valid OHLC, and had positive tick volume.
- Following-candle continuity was observed for 54/55 in the 2,945-minute family and 193/194 in the 2,950-minute family. One downstream continuity exception remains in each family.
- Activity and range diagnostics were completed. The family-level activity differences are confounded by calendar period and are descriptive only.
- Twenty-two reopening-range events were flagged and inspected. One missing post-reopening candle was found at 2026-02-01 23:05 UTC; it is already priority case G22.
- The 2021-08-08 22:00 UTC candle is a strong candle-level anomaly candidate. Its OHLC and tick volume closely match the aggregate of the following eleven M5 candles. The proposed disposition is `SUSPECTED_CONTAMINATED_OR_MISAGGREGATED_CANDLE`; root cause is unknown. The source row was not modified.

The observed family patterns are not equivalent to historical schedule verification. The current 2026 Exness schedule provides limited corroboration for the 2,950-minute family only; it is not proof of the full 2021–2026 schedule history. The third-party archive remains unauthenticated and is not proven independent of the MT5 demo feed.

**Overall audit remains `REVIEW_REQUIRED`.** No strategy research or trading stage is approved.
