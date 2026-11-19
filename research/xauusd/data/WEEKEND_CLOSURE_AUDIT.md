# XAUUSD M5 Weekend Closure and Reopening Audit

> **Status:** `REVIEW_REQUIRED` — interim evidence record, not dataset approval.  
> **Audit date:** 2026-11-19  
> **Source dataset:** Local Exness-MT5Trial8 XAUUSD M5 export, 2021-07-02 10:10 UTC through 2026-11-13 21:55 UTC.  
> **Related work:** [Issue #9](https://github.com/Roshan-Baghwar/quant-street/issues/9) and [historical gap audit progress](./HISTORICAL_GAP_AUDIT_PROGRESS.md).

## 1. Purpose and scope

This report consolidates the weekend timestamp-gap investigation across 249 Friday-to-Sunday intervals. It records two distinct recurring interval families, reopening-candle screening, activity and range diagnostics, 22 flagged events, and a targeted anomaly investigation of the 2021-08-08 22:00 UTC candle.

This report is an evidence record. It does not certify historical trading schedules, approve a candle exclusion policy, or approve the dataset for quantitative strategy research.

## 2. Data protection and evidence provenance

- The original MT5 CSV was inspected read-only. No source candle was edited, replaced, repaired, filled, interpolated, resampled, or silently discarded.
- No raw market data, third-party ZIP archive, generated dataset, or one-off inspection script is committed by this documentation change.
- Tick volume is treated as a platform activity measure, not verified traded volume.
- The external archive endpoint used for selected investigations is third-party and Exness-labelled: `ticks.ex2archive.com`. It is not official Exness documentation.
- The archive has not been authenticated as the same feed as the user's `Exness-MT5Trial8` demo and has not been proven independent of it. Its activity and OHLC comparisons are corroborating evidence of limited provenance only.
- Similar tick counts and recurring price offsets do not establish feed identity or independence.
- Current Exness schedule information is not extrapolated backwards to certify historical dates.

## 3. Weekend interval inventory

The 249 Friday-to-Sunday adjacent-timestamp intervals fall into two exact duration families. These are observed timestamp differences between the last available Friday candle and the next available Sunday candle, not independently verified measurements of market-closed duration.

| Observed interval family | Count | UTC timestamp pairs |
|---|---:|---|
| 2,945 minutes | 55 | 20:55→22:00 and 21:55→23:00 |
| 2,950 minutes | 194 | 20:55→22:05 and 21:55→23:05 |
| **Total** | **249** | |

The five-minute difference is preserved; the families must not be merged into one generic weekend category.

### 3.1 Year distribution

| Year | 2,945-minute family | 2,950-minute family |
|---|---:|---:|
| 2021 | 13 | 10 |
| 2022 | 0 | 46 |
| 2023 | 0 | 46 |
| 2024 | 0 | 48 |
| 2025 | 6 | 40 |
| 2026 | 36 | 4 |
| **Total** | **55** | **194** |

The strong year-level clustering suggests historical schedule or data-source regime differences may exist. The exact explanation is not established.

The currently available Exness 2026 schedule publishes Sunday reopening times corresponding to the 2,950-minute family's 22:05 UTC (US daylight-saving period) and 23:05 UTC (standard-time period) next-bar timestamps. This is a useful present-day corroboration of that clock pattern only. It does not establish the historical schedule for every year in the export. The 2,945-minute family is five minutes earlier and remains separately unresolved.

## 4. Reopening-candle screening

All 249 expected reopening candles were present and passed the basic OHLC-validity and positive-tick-volume checks.

| Family | Reopening candles present | Valid OHLC | Positive tick volume |
|---|---:|---:|---:|
| 2,945 minutes | 55/55 | 55/55 | 55/55 |
| 2,950 minutes | 194/194 | 194/194 | 194/194 |

Following-candle continuity was observed for:

- 2,945-minute family: 54 of 55.
- 2,950-minute family: 193 of 194.

There is one downstream continuity exception in each family. These exceptions are recorded separately and do not automatically establish that the reopening candle itself is defective.

Basic OHLC validity and positive tick volume do not establish authenticity, completeness, or correct aggregation.

## 5. Reopening activity comparison

The descriptive family-level comparison produced the following summaries:

| Measure | 2,945-minute family | 2,950-minute family |
|---|---:|---:|
| Median reopening tick volume | 1,016 | 404 |
| Median next-30-minute tick volume | 613.5 | 260.25 |
| Median next-60-minute tick volume | 575.5 | 250.5 |
| Reopening / next-30-minute median-volume ratio | 1.3247 | 1.4523 |
| Continuous next-30-minute windows | 54/55 | 193/194 |
| Continuous next-60-minute windows | 54/55 | 193/194 |

The two families are heavily confounded by calendar period. Year-level comparison does not show a stable relative activity difference. These aggregate differences therefore do not establish that either family is inherently more active or more reliable.

Tick volume is not treated as verified traded volume. Activity differences alone do not establish a partial or corrupt candle.

## 6. Reopening range diagnostics

A diagnostic compared each reopening candle's high-low range with the median range of the following six expected M5 candles. Ratios above 3 or below 0.33 were flagged for manual review. This produced 22 flagged events.

Descriptive family summaries:

| Measure | 2,945-minute family | 2,950-minute family |
|---|---:|---:|
| Median reopening range | 6.916 | 1.767 |
| Reopening range P25 / P75 | 4.037 / 11.853 | 1.101 / 3.336 |
| Median candle body | 2.390 | 0.773 |
| Median body / range | 0.375397 | 0.449450 |
| Median following-six range | 4.6405 | 1.085 |
| Median reopening / following-six range ratio | 1.898996 | 1.489262 |

The 22 flags are review candidates, not automatic corruption verdicts. All 22 events were inspected candle-by-candle with the reopening candle and following window retained; three preceding source candles were also included for context.

Only one missing expected post-reopening candle was found within those inspected windows: **2026-02-01 23:05 UTC**. It is already recorded as priority gap case G22 and is not a new independent case.

Weekend close-to-open price gaps, reopening-candle ranges, and missing intraday bars are separate measurements. A large weekend price gap does not itself imply that the reopening candle is malformed.

One particularly notable flagged event was 2021-08-08. Its reopening candle is investigated separately below. Other flagged observations, including low-volume or large-gap cases, remain contextual flags rather than corruption findings.

## 7. Targeted anomaly: 2021-08-08 22:00 UTC

The MT5 reopening candle has the following values:

| Field | Value |
|---|---:|
| Open | 1761.566 |
| High | 1762.462 |
| Low | 1701.606 |
| Close | 1702.588 |
| Tick volume | 12,411 |
| High-low range | 60.856 |
| Candle body | 58.978 |
| Body / range | 0.9691 |

The Friday 2021-08-06 20:55 candle closed at 1763.958. The weekend open gap to the suspect candle's open was only -2.392; that small weekend gap does not explain the suspect candle's unusually large internal range.

### 7.1 Comparison with the following eleven candles

The aggregate of the eleven MT5 M5 candles from 22:05 through 22:55 UTC is:

| Metric | Suspect 22:00 candle | Following 11-candle aggregate | Suspect minus aggregate |
|---|---:|---:|---:|
| Open | 1761.566 | 1761.566 | 0.000 |
| High | 1762.462 | 1762.462 | 0.000 |
| Low | 1701.606 | 1701.456 | +0.150 |
| Close | 1702.588 | 1702.788 | -0.200 |
| Tick volume | 12,411 | 12,393 | +18 |

The suspect candle's tick volume is 1.001452 times the combined tick volume of those eleven following candles.

The exact match of aggregate open and high, together with the close correspondence of low, close, and tick volume, is unusually strong anomaly evidence. It raises a hypothesis of contamination or misaggregation involving subsequent candles. It does **not** prove that the 22:00 candle was mechanically assembled from those candles or establish the underlying cause.

### 7.2 Third-party archive comparison

The inspected third-party archive window had no ticks from 21:30 through 22:04 UTC. Its first tick was at 22:05:10.158 UTC. The absence of earlier ticks cannot reconstruct or directly compare the suspect 22:00 candle; it may simply reflect the market/session not yet producing ticks in that window. It must not be described as proof of an archive collection interruption.

The external 22:05 bucket contained 428 ticks:

| Field | External archive 22:05 | MT5 22:05 |
|---|---:|---:|
| Open | 1761.483 | 1761.566 |
| High | 1762.379 | 1762.462 |
| Low | 1759.797 | 1759.881 |
| Close | 1759.961 | 1760.044 |
| Tick count / volume | 428 | 428 |

The two 22:05 candles show close OHLC agreement, with differences around $0.083. The external archive records the later decline around 22:45–23:00 UTC, but has no 22:00 ticks and therefore does not independently reproduce the suspect candle.

### 7.3 Provisional disposition

`SUSPECTED_CONTAMINATED_OR_MISAGGREGATED_CANDLE`

- Evidence strength: strong anomaly evidence.
- Root cause: unknown.
- Research handling: exclude this specific candle from quantitative calculations pending resolution; retain the original source row unchanged.
- Scope: this is a candle-level exception, not evidence that all weekend reopening candles are defective.

## 8. Exceptions and cross-references

- The weekend reopening screen found one downstream continuity exception in each interval family. They remain separate from the reopening-candle validity result.
- The 2026-02-01 23:05 missing candle is cross-referenced to priority gap case G22 in the master historical gap audit.
- The 2021-08-08 anomaly is an additional candle-level integrity finding. It is not a new adjacent-timestamp gap case and must not be double-counted in the 1,407 irregular-interval inventory.

## 9. Evidence limitations

1. Historical official Exness schedules could not be retrieved for the full 2021–2026 period.
2. The current 2026 schedule cannot be extrapolated backwards.
3. The external archive is third-party, unauthenticated, and not proven independent of the MT5 demo feed.
4. Similar tick counts and price offsets do not establish feed identity or independence.
5. Tick volume is not verified traded volume.
6. A candle passing OHLC and positive-volume checks can still be incomplete or anomalous.
7. The exact cause of the 2021-08-08 candle anomaly remains unknown.
8. The weekend family patterns and reopening screens do not classify all other irregular intervals.

## 10. Overall disposition and remaining audit scope

| Audit component | Disposition |
|---|---|
| Two weekend timestamp families (249 intervals) | Pattern inventory and screening completed |
| Reopening candle presence, OHLC validity, positive tick volume | Screening completed |
| Activity and range diagnostics | Completed; descriptive only |
| 22 flagged reopening-range events | Inspected; flags are not defect verdicts |
| 2021-08-08 candle anomaly | Strong anomaly evidence; cause unresolved |
| Historical schedule verification | Incomplete |
| Overall XAUUSD historical gap audit | **REVIEW_REQUIRED** |
| Dataset approval for strategy research | **Not granted** |

The original export contains 1,407 irregular adjacent intervals. The current pattern inventory accounts for:

- 1,059 recurring 65-minute intervals;
- 249 Friday-to-Sunday weekend-family intervals;
- 99 remaining irregular intervals outside those two recurring families.

These are pattern/scope counts, not a claim that every interval has a verified historical schedule classification. The 99 remaining intervals still require assessment, and historical schedule evidence for the recurring families remains incomplete.

No EMA calculations, indicator analysis, strategy backtesting, optimisation, paper trading, or live execution may begin on this dataset until the complete data audit is reviewed and Roshan explicitly approves the dataset for a named research purpose. No exclusion or repair policy is approved by this report.

## 11. Supporting local evidence

The following detailed diagnostics were generated locally and remain on the user's workstation. They are not committed to GitHub; the key findings needed to understand this audit are reproduced in this report.

- `weekend_closure_audit_report.md`
- `weekend_reopening_activity_report.md`
- `weekend_reopening_range_report.md`
- `flagged_weekend_event_inspection.md`
- `aug08_anomaly_numerical_evidence.md`
- `aug08_archive_boundary_report.md`
- Supporting weekend inventory, reopening-candle, activity, range, flagged-event, and August 2021 comparison CSVs.

The original MT5 CSV and third-party monthly ZIP archives remain local and unchanged.
