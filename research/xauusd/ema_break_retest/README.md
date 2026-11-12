# XAUUSD EMA Break-and-Retest Continuation

**Status:** Research candidate  
**Instrument:** XAUUSD  
**Initial timeframe under consideration:** 5-minute  
**Initial indicator candidate:** 20-period Exponential Moving Average (20 EMA)  
**Implementation status:** Not implemented; specification incomplete

## 1. Purpose

This document records a separate XAUUSD trend-continuation strategy idea for QuantStreet.

The hypothesis is to participate in an established market trend after price interacts with and retests the 20 EMA, then resumes in the trend direction. The strategy is intended to be researched and evaluated independently from XAUUSD Magic Levels.

This is a research hypothesis, not an established trading edge or a live-trading instruction.

## 2. High-level idea

The proposed sequence is:

1. Identify an established trend.
2. Observe price breaking the 20 EMA in the context of that trend.
3. Wait for price to retest the EMA.
4. Look for price to resume in the established trend direction.
5. Enter a continuation trade only after a precisely defined confirmation condition is met.

The exact meaning of an EMA "break", a valid "retest", and a continuation confirmation has deliberately not been assumed in this initial record. These terms must be defined before coding or backtesting.

## 3. Initial research assumptions

| Item | Initial position | Status |
|---|---|---|
| Instrument | XAUUSD | Selected for this research track |
| Chart timeframe | 5-minute | Initial candidate; confirm during specification |
| Moving average | 20-period EMA | Initial candidate |
| Strategy class | Trend continuation | Hypothesis |
| Entry concept | EMA break, retest, continuation | Not yet operationally defined |
| Risk and exits | To be specified independently | Open |
| Execution/data source | To be specified using the QuantStreet data and execution standards | Open |

The 20 EMA is also being considered as a confirmation filter in the separate Magic Levels direction detector. That does not make the two strategies one system: each strategy must own its entry logic, parameters, risk rules, experiments, and results.

## 4. Long and short hypotheses

The research should consider both directions independently:

- **Long continuation:** identify an established bullish context, define the relevant EMA break/retest sequence, and test whether price resumes upward after the retest.
- **Short continuation:** identify an established bearish context, define the relevant EMA break/retest sequence, and test whether price resumes downward after the retest.

These are research directions, not yet executable entry rules. The exact relationship between trend direction and the initial EMA break must be clarified rather than inferred from a generic textbook pattern.

## 5. Questions to resolve before implementation

### Trend identification
- How is an established bullish or bearish trend defined?
- Is trend direction determined by EMA position/slope, market structure, or a combination?
- What conditions classify the market as sideways or unsuitable?

### EMA break
- Must a candle close beyond the EMA, or is an intrabar cross sufficient?
- Does the break need a minimum price distance, candle body, or other strength condition?
- How is the direction of the break interpreted relative to the pre-existing trend?

### Retest
- What price interaction counts as a retest: touch, wick through, close near, or cross back over?
- Is there a maximum number of candles or elapsed time allowed between break and retest?
- What invalidates the setup before a retest occurs?

### Continuation confirmation and entry
- Is a rejection candle, structure break, close back in trend direction, or another condition required?
- Is entry at the retest, on confirmation, or on a subsequent breakout?
- How are gaps, spread, and executable bid/ask prices handled?

### Risk and trade lifecycle
- What determines stop-loss placement and target selection?
- Is risk fixed in absolute XAUUSD price units, volatility-based, or structure-based?
- What are the rules for trade invalidation, time-based exits, and multiple signals?

### Validation
- Which historical period and data granularity are required?
- What transaction costs and execution assumptions apply?
- How will in-sample, out-of-sample, walk-forward, and robustness tests be separated?

## 6. Research safeguards

- Do not use future candles to identify trends, breaks, retests, or confirmation.
- Record the exact time at which each condition becomes knowable.
- Preserve failed setups, missed entries, no-trade cases, and ambiguous sequences.
- Avoid tuning parameters against the same data used to report performance.
- Evaluate long and short results separately before combining them.
- Keep backtest, paper-trading, and live results clearly distinguished.
- Do not claim profitability or deploy based on a small number of chart examples.

## 7. Relationship to other XAUUSD strategies

This strategy is independent of:

- [Magic Levels](../magic_levels/README.md), whose current V1 research focuses on reversal entries from projected levels with fixed 5.00 XAUUSD price-unit SL and 15.00 price-unit TP.
- The separately observed Magic Levels break-and-retest continuation hypothesis, which is based on a broken Magic Level rather than an EMA interaction.

Similar words such as "continuation" or "retest" do not make these setups interchangeable. They must be separately specified and tested.

## 8. Next step

Complete the strategy definition through research discussion before creating implementation tasks. No code, backtester, indicator parameter optimisation, or live execution is authorised by this planning document alone.
