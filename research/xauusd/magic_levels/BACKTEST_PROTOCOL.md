# XAUUSD Magic Levels — Backtest Protocol and Open Decisions

**Status:** protocol draft; implementation should wait until unresolved data, anchor, pip, and execution choices are frozen or explicitly represented as experiment variants.

## Objective

Determine whether the Magic Levels hypothesis has measurable, robust performance under reproducible historical simulation after realistic execution costs. The goal is not to confirm selected chart examples.

## Current candidate baseline (not yet implementation-ready)

The user-selected simplified V1 proposal is:
- Market entry on first touch/trade-through of a preselected level, in the preplanned direction.
- Fixed **50-pip Stop Loss**.
- Fixed **Take Profit of at least 3R**.
- No SL movement to cost-to-cost, no trailing stop, no dynamic TP, and no partial exits.
- No automatic re-entry after an exit.
- Trade exits by the fixed SL or fixed TP.

**Implementation blockers:** verify the XAUUSD pip-to-price conversion for the selected broker/feed; define exactly how “minimum 3R” maps to one deterministic TP price (exactly 3R or a predeclared target at/above 3R); and define fill/cost assumptions. Do not silently assume 1 pip = 0.01 price units.

## Pre-backtest decisions still required

1. **Feed/data:** exact broker or source, symbol specification, timezone/timestamp convention, data quality, and whether data is bid/ask or mid/OHLC.
2. **VIX session-open reference:** identify the candle designated as session-open by the relevant Vantage/TradingView feed. Do not hard-code 03:30 IST: the 9 Nov 2026 chart showed no 03:30 candle and used the 04:30 candle as session open. Make the detection rule reproducible across dates/feeds. Validate the VIX open input and coefficient 15.87.
3. **XAUUSD analysis start:** manual observation begins around 07:00 IST and ignores pre-session movement as analysis context. Decide whether pre-07:00 Day High/Low (e.g. 9 Nov low formed at 05:25) can be used as a known anchor, and how this maps to automated replay.
4. **Anchors:** causal definition of session Day High/Low and swing-point confirmation. No final-day extreme can be used before it forms.
5. **Multiples:** candidate grid includes 0.5x, 0.75x, 1.0x, 1.25x, 1.5x, 1.75x, 2.0x, 2.25x, etc. Decide whether all multiples are tested as independent variants or a predeclared selection rule chooses among them. Do not choose the best multiple after observing the trade.
6. **Setup taxonomy:** separate reversal, break/retest continuation, and temporary pullback/failed reaction; define eligibility and invalidation rules.
7. **Entry:** market order on first touch/trade-through. Define whether trigger uses bid, ask, last, or another executable quote, and how gaps/overshoots are filled.
8. **Risk:** confirm pip/point definition; freeze fixed 50-pip SL; define deterministic TP implementation for minimum 3R; position sizing, account currency, risk limits, and forced session close.
9. **Costs:** spread by time, commission, slippage model, latency/market impact where appropriate, and financing/swap if positions can remain open.
10. **Ambiguous bars:** use tick/lower-timeframe data or a conservative SL/TP ordering convention.
11. **Session cutoff:** choose exact time and treatment of open positions at cutoff.
12. **Regime hypotheses / filters:** create causal, measurable regime features before testing. First measure the unfiltered candidate-level baseline; only then test momentum, volatility, session context, or other filters as separate variants.

## Minimum experiment workflow

1. Freeze a strategy-spec version and experiment ID.
2. Build a clean dataset with timezone normalization and instrument metadata.
3. Identify the VIX session-open candle consistently and record its timestamp, open, and source.
4. Generate candidate anchors and levels using only information available at each timestamp.
5. Emit an audit trail for every candidate: eligible, triggered, not triggered, missed, rejected by rule, or invalidated.
6. Simulate market orders and fills with costs; record order intent and actual simulated fill separately.
7. Apply the frozen 50-pip SL and deterministic fixed TP rule; record trade outcome and exit reason.
8. Store trades and no-trade opportunities with parameters, timestamps, and source-data version. Record repeated level touches and whether a prior position was still active.
9. Report results by chronological segment and regime, including net expectancy, R distribution, drawdown, trade frequency, exposure, win/loss distribution, and uncertainty.
10. Conduct sensitivity checks on coefficient, multiple, spread/slippage, and session boundaries. Correct for the fact that many variants were tried.
11. Use chronological out-of-sample and preferably walk-forward tests. Do not repeatedly tune on the holdout.
12. Reproduce the result from a clean run and record code commit/data fingerprint before drawing a conclusion.

## Case-study policy

The 21–22 October and 9 November 2026 examples in [CASE_STUDIES.md](CASE_STUDIES.md) are discovery notes only. They may be used as unit-test fixtures for arithmetic or replay behavior, but not as a validation sample. Mark any test expectation derived from a hand-measured chart as approximate.

## Initial outputs expected from the first backtester

- Daily Magic percentage and VIX session-open reference timestamp/input.
- Timestamped causal anchors and level values, including quarter-step multiples.
- Complete level-touch events, including overshoots, temporary reactions, repeats, and no-trigger outcomes.
- Planned setup, order side, trigger quote, modeled fill, spread/slippage.
- Fixed stop/target, exit reason/time/price, net result in price, currency, and R.
- Trade/no-trade/missed/hypothetical classification.
- Per-day and aggregate diagnostics with versioned parameters.
- A machine-readable event/trade ledger and human-readable experiment report.

## Research integrity

A strategy is not “validated” because a handful of charts look convincing. A favorable result must survive realistic costs, out-of-sample evaluation, parameter sensitivity, and a range of market conditions. Negative findings and failed variants are part of the research record.
