# XAUUSD M5 Historical Gap Audit — Batch Investigation Evidence

> **Investigation date:** 2026-11-19  
> **Status:** Evidence record; provisional findings only.  
> **Repository:** `Roshan-Baghwar/quant-street`  
> **Related work:** [Issue #9](https://github.com/Roshan-Baghwar/quant-street/issues/9)  
> **Dataset under review:** Local Exness MT5 XAUUSD M5 export, 2021-07-02 10:10 UTC through 2026-11-13 21:55 UTC.

## 1. Purpose

This record preserves the batch investigation of the nine remaining priority gaps from the original 24-gap shortlist. It complements [HISTORICAL_GAP_AUDIT_PROGRESS.md](./HISTORICAL_GAP_AUDIT_PROGRESS.md), which contains earlier case investigations.

The batch inspected seven monthly third-party archive ZIPs covering April 2025, November 2025, December 2025, and January–April 2026. Each monthly archive was read once. The inspection checked every expected missing M5 bucket, recorded the last external tick before and first external tick after each gap, and compared four boundary candles where available.

This is a targeted investigation of nine priority intervals. It is **not** a classification of all 1,407 irregular intervals in the MT5 export.

## 2. Data provenance and limitations

The external tick data came from the third-party Exness-labelled endpoint:

`https://ticks.ex2archive.com/ticks/XAUUSD/YYYY/MM/Exness_XAUUSD_YYYY_MM.zip`

The endpoint is not official Exness documentation. Its feed identity has not been authenticated, and it has not been proven to be independent of the user's `Exness-MT5Trial8` demo feed.

Consequently:

- External archive inactivity does not prove that the market was closed.
- Matching inactivity in the archive and MT5 may reflect a scheduled pause, a shared upstream feed interruption, or archive collection loss.
- Close boundary OHLC values and tick counts can suggest related feeds, but do not authenticate feed identity or independence.
- Differences in OHLC and tick counts vary by date; the familiar approximately -0.056 price difference is not a universal conversion rule.
- Partial boundary candles must not be treated as complete candles.
- External tick counts and MT5 tick volume are not assumed to be equivalent feed counters.

## 3. Batch execution and aggregate results

| Measure | Result |
|---|---:|
| Priority gaps inspected in this batch | 9 |
| Expected missing M5 candles | 74 |
| Missing M5 buckets with external ticks | 0 |
| Missing M5 buckets with zero external ticks | 74 |
| Boundary comparison rows generated | 36 |
| Monthly ZIP archives read | 7 |

All nine gaps had zero external ticks in every expected missing M5 bucket. This is a confirmed observation about the downloaded archive files, not proof of the cause of the MT5 gaps.

### 3.1 Per-gap activity summary

| ID | MT5 candles bracketing interval (UTC) | Missing M5 bars | External ticks inside missing buckets | Last external tick before missing interval | First external tick at/after resumption |
|---|---|---:|---:|---|---|
| G16 | 2025-04-14 14:00 → 14:20 | 3 | 0 | 14:02:01.704 | 14:24:33.147 |
| G17 | 2025-04-24 20:55 → 22:20 | 16 | 0 | 20:57:58.485 | 22:20:30.362 |
| G18 | 2025-11-28 08:10 → 08:55 | 8 | 0 | 08:14:34.397 | 08:55:12.109 |
| G19 | 2025-12-07 23:25 → 23:45 | 3 | 0 | 23:28:34.591 | 23:49:10.668 |
| G20 | 2025-12-17 23:00 → 23:10 | 1 | 0 | 23:02:11.499 | 23:10:20.218 |
| G21 | 2026-01-27 21:55 → 23:10 | 14 | 0 | 21:57:58.401 | 23:10:34.839 |
| G22 | 2026-02-01 23:00 → 23:10 | 1 | 0 | 23:01:41.519 | 23:10:10.371 |
| G23 | 2026-03-05 21:55 → 23:05 | 13 | 0 | 21:57:58.593 | 23:05:00.271 |
| G24 | 2026-04-01 20:55 → 22:15 | 15 | 0 | 20:57:59.655 | 22:16:22.850 |
| **Total** | | **74** | **0** | | |

Times in the last two columns are UTC clock times on the date shown in the second column.

### 3.2 Missing-bucket result

The batch report contained 74 expected missing five-minute timestamps. All 74 had zero external ticks. There were no unexpected active buckets inside the missing intervals.

This repeated matching inactivity is useful negative evidence, but its diagnostic value is limited by the unverified provenance and independence of the archive.

## 4. Boundary-candle comparisons

The table below records external-minus-MT5 OHLC differences in the order **open / high / low / close**, in XAUUSD price units. Values are rounded to three decimals here; the local CSV report retained six decimal places. `—` means that the boundary candle was unavailable in both the printed external and MT5 comparison output.

| Gap | Boundary candle UTC | External ticks | External − MT5 OHLC (O / H / L / C) |
|---|---|---:|---|
| G16 | 2025-04-14 13:55 | 2,039 | -0.056 / -0.038 / -0.081 / -0.056 |
| G16 | 2025-04-14 14:00 | 942 | -0.056 / +0.691 / -0.040 / +0.722 |
| G16 | 2025-04-14 14:20 | 153 | -0.025 / -0.056 / -0.038 / +0.042 |
| G16 | 2025-04-14 14:25 | 1,405 | -0.019 / -0.014 / -0.047 / -0.050 |
| G17 | 2025-04-24 20:50 | 532 | -0.055 / -0.056 / -0.050 / -0.056 |
| G17 | 2025-04-24 20:55 | 220 | -0.056 / -0.056 / -0.056 / -0.056 |
| G17 | 2025-04-24 22:20 | 559 | -0.063 / -0.064 / -0.056 / -0.065 |
| G17 | 2025-04-24 22:25 | 1,210 | -0.065 / -0.054 / +0.006 / -0.056 |
| G18 | 2025-11-28 08:05 | 20 | -0.098 / -0.008 / -0.193 / -0.231 |
| G18 | 2025-11-28 08:10 | 19 | -0.232 / -0.241 / -0.233 / -0.442 |
| G18 | 2025-11-28 08:55 | 7 | -0.377 / -0.382 / -0.324 / -0.385 |
| G18 | 2025-11-28 09:00 | 490 | -0.384 / 0.000 / -0.114 / -0.102 |
| G19 | 2025-12-07 23:20 | 15 | -0.129 / -0.186 / -0.192 / -0.204 |
| G19 | 2025-12-07 23:25 | 41 | -0.204 / -0.222 / -0.013 / -0.239 |
| G19 | 2025-12-07 23:45 | 145 | -0.197 / -0.056 / -0.056 / -0.056 |
| G19 | 2025-12-07 23:50 | 750 | -0.082 / -0.056 / -0.056 / -0.067 |
| G20 | 2025-12-17 22:55 | — | — |
| G20 | 2025-12-17 23:00 | 89 | -0.056 / -0.078 / -0.056 / -0.027 |
| G20 | 2025-12-17 23:10 | 618 | -0.173 / -0.056 / -0.033 / -0.056 |
| G20 | 2025-12-17 23:15 | 444 | -0.056 / -0.056 / -0.014 / -0.056 |
| G21 | 2026-01-27 21:50 | 2,971 | -0.067 / -0.067 / -0.080 / -0.056 |
| G21 | 2026-01-27 21:55 | 1,666 | +0.027 / -0.056 / -0.056 / -0.056 |
| G21 | 2026-01-27 23:10 | 1,538 | -0.056 / -0.056 / +0.002 / -0.056 |
| G21 | 2026-01-27 23:15 | 1,401 | -0.056 / -0.056 / -0.056 / -0.056 |
| G22 | 2026-02-01 22:55 | — | — |
| G22 | 2026-02-01 23:00 | 38 | -0.098 / -0.082 / -0.098 / -0.082 |
| G22 | 2026-02-01 23:10 | 4,315 | -0.056 / -0.056 / -0.097 / -0.056 |
| G22 | 2026-02-01 23:15 | 9,122 | -0.056 / -0.056 / -0.056 / -0.170 |
| G23 | 2026-03-05 21:50 | 412 | 0.000 / -0.029 / -0.108 / -0.272 |
| G23 | 2026-03-05 21:55 | 298 | -0.028 / -0.022 / -0.203 / -0.029 |
| G23 | 2026-03-05 23:05 | 465 | -0.236 / +0.033 / +0.033 / +0.077 |
| G23 | 2026-03-05 23:10 | 298 | +0.033 / -0.427 / -0.191 / +0.226 |
| G24 | 2026-04-01 20:50 | 552 | -0.184 / -0.081 / +0.112 / -0.030 |
| G24 | 2026-04-01 20:55 | 341 | -0.030 / +0.034 / -0.107 / -0.029 |
| G24 | 2026-04-01 22:15 | 240 | -0.237 / -0.266 / -0.236 / +0.052 |
| G24 | 2026-04-01 22:20 | 755 | +0.051 / -0.200 / +0.058 / +0.034 |

### 4.1 Interpretation

- **G17 and G21:** Most boundary OHLC differences are close to the recurring approximately -0.056 pattern. This is strong numerical agreement at these selected boundaries, but it does not prove independent confirmation.
- **G16:** The 14:00 candle is anomalous. The external archive reports 942 ticks while MT5 reports tick volume 391; external high and close differ by +0.691 and +0.722. External activity in that candle ends at 14:02:01.704, so it is partial.
- **G18:** Boundary tick counts are very low (20, 19, and 7 around the interruption), and OHLC differences are materially larger than the common offset. This is weak boundary corroboration.
- **G19:** Differences vary from roughly -0.20 to -0.24 on early boundaries, then several fields return to around -0.056. The comparison is inconsistent.
- **G20:** The 22:55 boundary candle is unavailable in both outputs. The 23:00 external candle has only 89 ticks and ends at 23:02:11.499; the 23:10 candle begins at 23:10:20.218. These are partial boundary observations.
- **G21:** Boundary comparisons are generally close to the common offset; tick counts are substantial. This remains corroboration only.
- **G22:** The 22:55 boundary candle is unavailable in both outputs. The 23:00 external candle contains only 38 ticks, from 23:01:38.386 to 23:01:41.519. The 23:10 candle has an unusually wide reported range (external low 4713.053, high 4819.812); retain this as an anomaly for any future focused review, without inferring its cause.
- **G23:** OHLC differences are mixed, including larger close/high/low discrepancies. This is inconsistent boundary agreement.
- **G24:** Differences are mixed; the 22:15 boundary candle is incomplete at its start, with first external tick at 22:16:22.850. This is inconsistent boundary agreement.

Tick counts above are archive tick counts. They are shown beside the comparison for context and must not be treated as equivalent to MT5 tick volume.

## 5. Provisional disposition

For all nine gaps in this batch:

- `schedule_assessment = UNVERIFIED`
- `data_integrity_assessment = UNVERIFIED`
- External evidence descriptor: `MATCHING INTERRUPTION`

The external archive also recorded no ticks in the missing buckets. This does **not** establish a scheduled closure, nor does it establish that the MT5 history is correct or defective.

The boundary comparison quality varies. Strong numerical agreement at G17 and G21 does not upgrade the schedule or data-integrity classification. Weak or anomalous boundary agreement at other gaps likewise does not, by itself, establish a data interruption.

No schedule classifications have been inferred from candle shapes, price moves, or present-day trading hours. No historical schedule source has yet been established for these nine intervals.

## 6. Method and reproducibility record

The local batch script used the following approach:

1. Read each monthly ZIP once, directly with Python `zipfile` and pandas.
2. Parse archive timestamps as UTC.
3. For each gap, define the missing interval from the last existing MT5 M5 candle plus five minutes through the first subsequent MT5 candle timestamp.
4. Count external ticks in each expected missing five-minute bucket.
5. Record the last external tick before the missing interval and the first external tick at/after the first subsequent MT5 candle timestamp.
6. Aggregate Bid ticks into five-minute OHLC for four boundary timestamps: the candle before the last MT5 candle, the last MT5 candle, the first MT5 candle after the gap, and the following candle.
7. Compare external OHLC with the original MT5 OHLC. No source files were modified and no candles were reconstructed.

The three generated CSV reports were local working outputs only:

- `batch_gap_summary.csv`
- `batch_boundary_comparisons.csv`
- `batch_missing_bucket_activity.csv`

They were not committed. Raw MT5 CSVs, archive ZIPs, and temporary scripts were also not committed.

**Method limitation:** The batch's “last external tick before gap” is measured before the first expected missing bucket, so it may occur inside the final existing MT5 candle. Similarly, the first external tick after the gap may occur partway through the first resumed MT5 candle. These timestamps are activity markers, not complete-candle validation.

## 7. Combined audit position and next actions

This batch completes the targeted inspection of the original 24 priority gaps when combined with the earlier cases in [HISTORICAL_GAP_AUDIT_PROGRESS.md](./HISTORICAL_GAP_AUDIT_PROGRESS.md). It does not complete the audit of all 1,407 irregular intervals.

Next actions:

1. Consolidate all 24 priority cases in the master progress record, preserving the evidence and provisional labels from each investigation.
2. Seek date-specific historical official Exness schedule evidence where available; do not extrapolate today's schedule backwards.
3. Determine whether any genuinely independent historical data source can resolve selected ambiguous cases. Avoid further repetitive downloads from the same third-party endpoint unless a specific unresolved question justifies them.
4. Review the recurring 65-minute intervals and the remaining non-priority irregular intervals using a reproducible classification process.
5. Review the earliest-history boundary and the known historical timeframe-resolution anomaly.
6. Document explicit limitations and obtain Roshan's approval before freezing/versioning the dataset for a named research purpose.

**Dataset status remains `REVIEW_REQUIRED` — NOT APPROVED FOR EMA calculations, strategy backtesting, optimisation, paper trading, or live execution.**

---

This document records observations and provisional interpretations. It does not authenticate the third-party archive, establish feed independence, certify historical trading schedules, approve an exclusion policy, or approve the MT5 dataset for strategy research.
