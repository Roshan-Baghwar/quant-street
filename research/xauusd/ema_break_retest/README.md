# XAUUSD EMA Cross-and-Retest Rejection Strategy

**Status:** Research candidate — core setup rules formalised; validation parameters remain open  
**Instrument:** XAUUSD  
**Initial timeframe:** 5-minute candles  
**Indicator:** 20-period Exponential Moving Average (20 EMA)  
**Strategy family:** Trend continuation after an EMA retest and rejection  
**Implementation status:** Not implemented; no backtester or live execution authorised

This document is the current strategy specification record. It separates agreed rules from parameter configurations that must be researched and from questions that remain unresolved. A defined rule is not evidence of a profitable edge.

## 1. Strategy objective and scope

The strategy seeks to participate in an already established directional move after price pulls back to interact with the 20 EMA, rejects that area, and resumes in the trend direction.

There are two distinct setup variants. They share the same trend, retest, rejection, entry, and trade-management concepts, but their setup eligibility conditions differ:

- **Variant A — Fresh EMA Cross:** a newly confirmed EMA crossover is required before the retest setup can qualify.
- **Variant B — Established Trend Retest:** a fresh crossover is not required; a qualifying retest can occur during an already established trend.

Variants A and B must be researched, backtested, and reported independently. Do not combine their trades or performance into one result before each has been evaluated separately.

This strategy is independent of XAUUSD Magic Levels and its broken-level continuation hypothesis.

## 2. Common market and indicator definition

| Item | Current specification |
|---|---|
| Instrument | XAUUSD |
| Initial chart timeframe | 5-minute |
| EMA | 20-period EMA |
| Signal evaluation | Completed candles only |
| Directions | Long and short |
| Ambiguous/conflicting market | No new trade |

All EMA comparisons use the EMA20 value corresponding to the candle being evaluated. A candle-close condition is evaluated only after that candle has completed.

## 3. Trend identification — shared by both variants

Trend classification combines EMA slope and confirmed price structure. Neither component alone is sufficient.

### 3.1 EMA slope

Two slope calculation families are to be tested independently:

1. **Absolute EMA change:** EMA20(t) − EMA20(t − n).
2. **ATR-normalised EMA change:** [EMA20(t) − EMA20(t − n)] / ATR14(t).

Lookback values and bullish/bearish thresholds are research parameters; no final values have been approved.

### 3.2 Confirmed price structure

Use confirmed swing points to classify structure:

- Bullish structure: higher highs (HH) and higher lows (HL).
- Bearish structure: lower highs (LH) and lower lows (LL).

A pivot/swing is usable only after its right-side confirmation candles have closed. Do not backdate the time at which a pivot became knowable and do not use future candles in a signal.

Test pivot confirmation configurations **1/1, 2/2, and 3/3** independently (left/right confirmation candles). The 2/2 configuration is a candidate baseline for comparison, not a permanently approved parameter.

### 3.3 Combined trend state

- **Bullish:** EMA slope is bullish AND confirmed price structure is bullish.
- **Bearish:** EMA slope is bearish AND confirmed price structure is bearish.
- **Neutral/conflicting:** the components disagree or there is insufficient confirmed evidence.

Neutral/conflicting state means **no new entry**. Resume considering new entries only after EMA slope and confirmed structure align again. This restriction applies to new entries; it does not rewrite the stop/exit rules of an already open position.

## 4. Variant A — Fresh EMA Cross

A fresh crossover is mandatory for eligibility in Variant A.

### 4.1 Bullish crossover

A bullish crossover is confirmed when:

1. The previous completed candle closed below its corresponding EMA20.
2. The current completed candle closes above its corresponding EMA20.

### 4.2 Bearish crossover

A bearish crossover is confirmed when:

1. The previous completed candle closed above its corresponding EMA20.
2. The current completed candle closes below its corresponding EMA20.

The crossover is confirmed only at candle close. An intrabar cross without the required completed-candle closes does not qualify.

### 4.3 Crossover strength

Do not initially impose a minimum crossover candle body, range, close-to-EMA distance, or other strength threshold. Record these characteristics for later analysis, including body/range, range relative to ATR, close-to-EMA distance, and candle direction.

### 4.4 Retest eligibility window

Test maximum windows of **5, 10, and 20 completed candles** after the crossover candle closes. Treat each window as a separate research configuration. Once a window expires, that crossover cannot qualify a later retest.

### 4.5 Required continuation before retest

After a bullish crossover, a confirmed post-crossover swing high above its corresponding EMA20 must form. After a bearish crossover, a confirmed post-crossover swing low below its corresponding EMA20 must form.

The relevant swing must be confirmed before the first retest interaction begins. A crossover alone is not sufficient.

If price repeatedly hovers around or crosses the EMA without a clear continuation swing, classify the situation as ambiguous and do not trade. Do not invent a minimum distance from the EMA to force a continuation classification.

## 5. Variant B — Established Trend Retest

Variant B does not require a fresh EMA crossover.

A setup may qualify when:

1. The shared combined trend classifier identifies an established bullish or bearish trend.
2. Price is on the corresponding trend side of the EMA20 before the pullback.
3. A confirmed continuation swing has formed before the pullback:
   - Bullish: a confirmed higher high.
   - Bearish: a confirmed lower low.
4. Price subsequently pulls back to interact with the EMA20.
5. The shared rejection and entry rules in Section 6 are satisfied.

A new qualifying setup within the same trend requires its own confirmed continuation swing and a distinct retest/rejection sequence. One retest sequence can generate no more than one entry.

A fresh EMA cross is not required for each Variant B setup. If the combined trend state becomes neutral/conflicting, stop accepting new entries until alignment returns.

## 6. Shared retest, rejection, and entry rules

These rules apply to both Variant A and Variant B.

### 6.1 What counts as EMA interaction

A retest interaction occurs when the candle's price range reaches or crosses its corresponding EMA20 value. Interaction by **wick or candle body is acceptable**; they are not separate qualification categories.

Temporary EMA breaches and closes on the opposite side during the pullback are allowed. The final rejection candle must, however, close strictly on the intended trend side of the EMA.

One or multiple consecutive pullback candles may form the interaction sequence.

### 6.2 Bullish rejection

For a bullish setup:

1. Price approaches/pulls back toward the EMA20.
2. One or more bearish (red) candles may interact with the EMA by wick and/or body.
3. After the interaction sequence, the first qualifying bullish (green) candle is the rejection candle.
4. That rejection candle must close strictly above its corresponding EMA20.
5. Enter **LONG at the next candle's open**.

### 6.3 Bearish rejection

For a bearish setup:

1. Price approaches/pulls back toward the EMA20.
2. One or more bullish (green) candles may interact with the EMA by wick and/or body.
3. After the interaction sequence, the first qualifying bearish (red) candle is the rejection candle.
4. That rejection candle must close strictly below its corresponding EMA20.
5. Enter **SHORT at the next candle's open**.

### 6.4 Strict close condition and ambiguity

- A rejection candle closing exactly at the EMA20 does not qualify.
- A rejection candle closing on the wrong side of the EMA20 does not qualify.
- The rejection candle must be in the intended trade direction (green for long, red for short).
- No minimum rejection-candle body size or special wick/body pattern has been approved.
- If the sequence is unclear, conflicting, or otherwise ambiguous, do not trade; preserve it in the research record as an ambiguous/no-trade observation.

### 6.5 Duplicate prevention

Each distinct retest-interaction sequence can generate at most one entry. Do not create duplicate entries from the same rejection candle or repeatedly count the same interaction sequence as new setups.

## 7. Stop-loss reference

The current primary stop reference is the extreme of the **complete retest-interaction sequence plus the rejection candle**:

- **LONG:** lowest low across all interaction candles and the rejection candle; place the stop below that extreme with a buffer.
- **SHORT:** highest high across all interaction candles and the rejection candle; place the stop above that extreme with a buffer.

The buffer amount/method is **not yet finalised**. Research these alternatives independently:

1. Fixed XAUUSD price-distance buffer.
2. ATR-based buffer.
3. Small buffer based on candle/tick structure.

Compare stop distance, stop-out frequency, expectancy, and drawdown. Do not choose an arbitrary buffer or change the technical stop merely to make a trade fit a monetary risk limit.

Alternative stop methodologies may be studied separately, but they must not silently replace the current primary retest-sequence-extreme candidate.

## 8. Take-profit and exit research

No single exit method has been selected as final. Compare the following alternatives on the same entry/stop configurations where possible:

1. **Fixed R-multiple targets:** 1:1.5, 1:2, and 1:3.
2. **Opposite market structure:** exit near a relevant opposing confirmed swing high/low.
3. **EMA exit:** exit after a completed candle closes across the 20 EMA against the open position.

These are test configurations, not promised outcomes or approved live settings. Report results separately by exit method.

## 9. No-trade and safety principles

- Neutral or conflicting trend components: no new trade.
- No clear continuation before a Variant A retest: no trade.
- Expired Variant A retest window: no trade from that crossover.
- Ambiguous pullback/rejection sequence: no trade.
- Rejection candle not directionally coloured or not strictly closed on the correct EMA side: no trade.
- A setup with a stop that exceeds the approved monetary risk ceiling: skip the trade; never manipulate the technical stop to force eligibility.
- Do not take a trade merely because it appears to be a rare or exceptional opportunity.

## 10. Research parameters and unresolved items

The following are intentionally not presented as settled rules:

| Area | Research item / open question |
|---|---|
| EMA slope | Lookback values and bullish/bearish thresholds for both slope methods |
| Price structure | Compare 1/1, 2/2, and 3/3 pivot confirmation; final tie-handling and structure rules |
| Variant A | Compare 5, 10, and 20 candle retest windows |
| Variant B | Precise swing/structure handling for successive independent setups |
| Rejection candle | Whether minimum body/strength filters add value; initially no minimum is imposed |
| Stop-loss | Buffer amount and method |
| Exits | Compare fixed R, opposing structure, and EMA-close exits |
| Trade lifecycle | Concurrent positions, cooldown, and other portfolio-level constraints |
| Trading hours | Whether any session/time filter is justified |
| Execution | Exact bid/ask fill model, spread, slippage, commission, gaps, and broker-time handling |
| Validation | Historical period, data quality, in-sample/validation/out-of-sample split, walk-forward and robustness design |

Do not silently fill these gaps with assumptions during implementation.

## 11. Backtest integrity and validation safeguards

- Use only information available at the time of each decision; pivots become available only after right-side confirmation.
- Preserve losing setups, missed entries, ambiguous sequences, and no-trade observations.
- Model spread, commission, slippage, and realistic executable bid/ask prices.
- If stop and target are both touched within one OHLC candle and order cannot be established, use historical tick data if available; otherwise classify the result as ambiguous. Never assume the favourable order or silently discard the trade.
- Report Variant A and Variant B independently, and report long and short performance separately before any combined view.
- Track at minimum: trade count, win rate, net expectancy, profit factor, maximum drawdown, R-multiple distribution, consecutive losses, costs, and regime/direction breakdowns.
- Separate in-sample development, validation, and out-of-sample results. Consider walk-forward and parameter-robustness tests.
- Backtest success alone does not authorise live deployment.

## 12. Related research and risk policy

- [Magic Levels](../magic_levels/README.md) remains a separate XAUUSD strategy. Its levels and risk/exit settings must not be imported into this EMA strategy by analogy.
- The initial MT5 demo account controls for this strategy are recorded separately in [risk-policy.md](./risk-policy.md).
- The strategy specification and the account-level risk policy are related but distinct: entry/exit logic defines the setup; risk controls determine whether an otherwise valid setup may be taken.

## 13. Authorisation status

This document records the current research decisions and candidate test configurations. It does **not** authorise coding, backtester construction, parameter optimisation, paper trading, or live execution. Those steps require a sufficiently complete specification, reviewed data/execution assumptions, and Roshan's explicit go-ahead.
