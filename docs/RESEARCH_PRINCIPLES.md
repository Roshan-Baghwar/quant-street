# Research Principles

These principles govern how Quant Street evaluates trading hypotheses.

## 1. Define before testing

Write down the hypothesis, market, timeframe, data source, decision timing, entry and exit rules, sizing, costs, and parameters before evaluating outcomes. If a rule changes, record it as a new version or experiment.

## 2. Prevent hindsight and look-ahead bias

Use only information available at the simulated decision time. Historical replay should preserve the information set that would have existed live. Record missed, hypothetical, and executable opportunities separately.

## 3. Keep a complete record

Retain negative results, failed variants, and trades that did not trigger. Do not report only attractive examples. Preserve original observations when later corrections are made; add a correction rather than silently rewriting history.

## 4. Model execution realistically

Account for spread, commissions, slippage, latency where relevant, order type, market gaps, and the possibility that a touch does not guarantee a fill. Avoid assuming fills at an idealized level when the actual rule submits a market order.

## 5. Validate beyond the sample

Where data permits, use chronological train/test separation, out-of-sample evaluation, walk-forward analysis, parameter sensitivity, and multiple market regimes. Guard against overfitting from trying many variants.

## 6. Report more than win rate

Evaluate expectancy, distribution of returns, drawdown, risk of ruin or capital impairment, trade frequency, exposure, and performance after costs. Include uncertainty and limitations.

## 7. Separate stages

Clearly label results as research observation, backtest, out-of-sample test, paper trading, or live trading. Results from one stage must not be presented as evidence from another.

## 8. Risk and capital protection

No fixed monthly income is assumed or guaranteed. Strategy sizing and deployment decisions must be based on tested risk characteristics, available capital, and explicit loss limits. Never increase risk to recover losses.

## 9. Reproducibility

Record data source/version, time zone, instrument specification, code revision, parameters, and execution assumptions for each meaningful experiment. Keep calculations precise and make chart-based approximations visible as approximations.

## 10. Honest conclusions

A small sample can generate questions, not establish an edge. State what the evidence supports, what it does not support, and what test would be needed next.
