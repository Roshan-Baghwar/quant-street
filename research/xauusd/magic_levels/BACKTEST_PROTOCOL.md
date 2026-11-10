# XAUUSD Magic Levels — Backtest Protocol and Open Decisions

**Status:** protocol draft; implementation should wait until the core execution/risk choices below are frozen or explicitly represented as experiment variants.

## Objective

Determine whether the Magic Levels hypothesis has measurable, robust performance under reproducible historical simulation after realistic execution costs. The goal is not to confirm selected chart examples.

## Pre-backtest decisions still required

1. **Feed/data:** exact broker or source, symbol specification, timezone/timestamp convention, data quality, and whether data is bid/ask or mid/OHLC.
2. **P calculation:** validate Vantage VIX 03:30 open input, coefficient 15.87, and whether the formula itself is well-defined for all relevant values. Freeze candidate coefficients before comparing outcomes.
3. **Anchors:** causal definition of session Day High/Low (including when they become known) and swing-point confirmation. No final-day extreme can be used before it forms.
4. **Multiples:** decide whether all multiples are tested as independent variants or whether a selection rule chooses among them. Do not choose the best multiple after observing the trade.
5. **Setup taxonomy:** separate reversal, break/retest continuation, and other variants; define their eligibility and invalidation rules.
6. **Entry:** market order at first touch/trade-through. Define whether the trigger uses bid, ask, last, or another executable quote, and how gaps/overshoots are filled.
7. **Risk:** pip/point definition, stop rule, target rule, position sizing, account currency, risk limits, partial exits, and forced session close.
8. **Costs:** spread by time, commission, slippage model, latency/market impact where appropriate, and any financing/swap if positions can remain open.
9. **Ambiguous bars:** use tick/lower-timeframe data or a conservative SL/TP ordering convention.
10. **Session cutoff:** choose exact time and treatment of open positions at cutoff.
11. **Regime hypotheses:** create causal, measurable regime features before testing; avoid subjective labels derived from the full chart.

## Minimum experiment workflow

1. Freeze a strategy-spec version and experiment ID.
2. Build a clean dataset with timezone normalization and instrument metadata.
3. Generate candidate anchors and levels using only information available at each timestamp.
4. Emit an audit trail for every candidate: eligible, triggered, not triggered, missed, rejected by rule, or invalidated.
5. Simulate market orders and fills with costs; record order intent and actual simulated fill separately.
6. Store trades and no-trade opportunities with parameters, timestamps, and source-data version.
7. Report results by chronological segment and regime, including net expectancy, R distribution, drawdown, trade frequency, exposure, win/loss distribution, and uncertainty.
8. Conduct sensitivity checks on coefficient, multiple, stops/targets, spread/slippage, and session boundaries. Correct for the fact that many variants were tried.
9. Use chronological out-of-sample and preferably walk-forward tests. Do not repeatedly tune on the holdout.
10. Reproduce the result from a clean run and record code commit/data fingerprint before drawing a conclusion.

## Case-study policy

The 21–22 October 2026 examples in [CASE_STUDIES.md](CASE_STUDIES.md) are discovery notes only. They may be used as unit-test fixtures for arithmetic or replay behavior, but not as a validation sample. Mark any test expectation derived from a hand-measured chart as approximate.

## Initial outputs expected from the first backtester

- Daily Magic percentage and reference inputs.
- Timestamped causal anchors and level values.
- Complete level-touch events, including overshoots and repeats.
- Planned setup, order side, trigger quote, modeled fill, spread/slippage.
- Stop/target, exit reason/time/price, net result in price, currency, and R.
- Trade/no-trade/missed/hypothetical classification.
- Per-day and aggregate diagnostics with versioned parameters.
- A machine-readable event/trade ledger and human-readable experiment report.

## Research integrity

A strategy is not “validated” because a handful of charts look convincing. A favorable result must survive realistic costs, out-of-sample evaluation, parameter sensitivity, and a range of market conditions. Negative findings and failed variants are part of the research record.
