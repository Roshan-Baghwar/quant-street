# XAUUSD M5 Historical Gap Audit — Progress Record

> **Status:** Interim evidence log; not a final dataset-quality approval.  
> **Audit checkpoint:** 2026-11-16  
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
