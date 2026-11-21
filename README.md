# Quant Street

**Quant Street is a research-first initiative for developing, testing, validating, and eventually executing systematic trading strategies.**

It is part of the broader WOLVSTREET vision. The project is intentionally separate from the main WOLVSTREET application repository: Quant Street has its own research, data, experimentation, risk, and execution lifecycle.

> **First principle:** a trading idea is a hypothesis, not an edge. We seek evidence through reproducible research and realistic validation. Nothing here promises profits or removes market risk.

## Long-term direction

Quant Street is intended to grow beyond a single instrument or strategy. Its first active research track is **XAUUSD Magic Levels**. Other XAUUSD strategy candidates are being documented separately. Over time, research may expand to NASDAQ/USTECH, BTC, and other markets as data, hypotheses, and validation justify it.

The intended evolution is:

- **Market-specific research:** each market/instrument has its own collection of independently researched strategies. For example, XAUUSD strategies belong under `research/xauusd/`, NASDAQ/USTECH strategies under `research/nasdaq_ustech/`, and BTC strategies under `research/btc/`.
- **Independent strategy evidence:** every strategy on every market has its own hypothesis, specification, parameters, data requirements, experiments, execution assumptions, risk rules, backtests, and validation record. A strategy's success on one market is not evidence that it works on another.
- **Cross-market strategy families:** if the same underlying strategy logic is later shown to work on multiple markets, it may be represented in `cross_market_strategies/`. This is a way to organise a genuinely shared strategy family after independent market-level validation, not a shortcut for assuming that performance transfers.
- **Shared research infrastructure:** common capabilities such as market data handling, indicators, backtesting, experiment tracking, analytics, and validation may be reused across strategies and markets.
- **Risk:** strategy-level risk controls, portfolio-level risk, and exposure limits remain explicit concerns, distinct from signal generation.
- **Execution:** initially MetaTrader 5 (MT5), with broker and exchange adapters considered as needed.
- **WOLVSTREET integration:** a future connection to WOLVS Desk or the broader ecosystem, without requiring this repository to be merged into the main product codebase.

**Important distinction:** reusable code and infrastructure do not imply universally valid strategy performance. Each market/strategy combination must earn its own evidence and approval.

See [Vision](docs/VISION.md), [Architecture](docs/ARCHITECTURE.md), and [Research Principles](docs/RESEARCH_PRINCIPLES.md) for the fuller direction.

## Intended project structure

This is a **planned target architecture, not a mandate to implement everything now**. It records the intended organisation so future research and engineering decisions remain consistent. We will introduce directories and modules incrementally when real research or implementation needs justify them. Placeholder folders and premature framework-building are intentionally avoided.

```text
quant-street/
├── README.md
├── docs/
│   ├── VISION.md
│   ├── ARCHITECTURE.md
│   └── RESEARCH_PRINCIPLES.md
│
├── research/
│   ├── xauusd/
│   │   ├── magic_levels/
│   │   ├── ema_break_retest/
│   │   └── future_strategies/
│   │
│   ├── nasdaq_ustech/
│   │   ├── strategy_a/
│   │   ├── strategy_b/
│   │   └── future_strategies/
│   │
│   └── btc/
│       ├── strategy_a/
│       ├── strategy_b/
│       └── future_strategies/
│
├── cross_market_strategies/
│   └── <independently-validated strategy families>
│
├── shared/
│   ├── market_data/
│   ├── indicators/
│   ├── backtesting/
│   ├── experiment_tracking/
│   ├── performance_analytics/
│   └── validation/
│
├── risk/
│   ├── strategy_risk/
│   ├── portfolio_risk/
│   └── exposure_limits/
│
├── execution/
│   ├── mt5/
│   ├── brokers/
│   └── exchanges/
│
└── tests/
```

The names `strategy_a`, `strategy_b`, and `future_strategies` are illustrative placeholders in this conceptual tree, not directories that must be created now. Actual strategy folders should use meaningful names once a research candidate exists.

### How strategies move across markets

1. A hypothesis is first recorded and researched within a specific market/instrument track.
2. Its rules, data, costs, risk, and execution assumptions are specified for that market.
3. It is tested and validated using that market's own evidence.
4. If the same strategy logic is proposed for another market, that market gets a separate research instance and validation process.
5. Only after the evidence supports a shared strategy family across markets should we organise it under `cross_market_strategies/`. Market-specific parameters, constraints, and validation records remain explicit.

A strategy may be adapted for another market, but a materially different rule set should be treated as a distinct strategy or version rather than quietly grouped under the same name.

### Research and deployment lifecycle

Use explicit status labels rather than treating a documented idea as a working system:

- **Research candidate:** hypothesis recorded; rules may be incomplete.
- **Specification complete:** operational rules and assumptions are defined.
- **Backtested:** evaluated on historical data with documented assumptions.
- **Validated:** passed the required out-of-sample and robustness checks for its stated scope.
- **Paper traded:** evaluated in forward simulation or a paper environment.
- **Approved for deployment:** separately reviewed for risk, execution, and operational readiness.
- **Deployed:** running in a controlled environment; subject to monitoring and rollback/suspension rules.
- **Suspended / retired:** not currently authorised for use, with the reason recorded.

These are research governance stages, not claims that every stage or supporting system currently exists.

## Current focus

1. Preserve and formalize the XAUUSD Magic Levels hypothesis and its observed rules.
2. Keep other XAUUSD strategy candidates, such as EMA Break-and-Retest, documented and evaluated independently.
3. Record research decisions at the time they would have been made, not with future candles visible.
4. Build reliable historical data and a reproducible backtest before considering automation.
5. Validate costs, slippage, execution assumptions, robustness, and risk before any live deployment.

The initial work is research and documentation. No live trading system is implied by this repository's existence.

## Current XAUUSD research-data status (2026-11-21)

The original local Exness MT5 XAUUSD M5 export is approved for **controlled historical research and backtester development** under [Issue #16](https://github.com/Roshan-Baghwar/quant-street/issues/16).

Research Dataset v1 identity:
- Version: `xauusd-m5-exness-v1`
- Rows: 380,485
- Coverage: 2021-07-02 10:10 UTC to 2026-11-13 21:55 UTC
- SHA-256: `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2`

The dataset contains 1,407 non-five-minute adjacent intervals: 1,059 recurring 65-minute patterns, 249 Friday-to-Sunday patterns, and 99 remaining intervals. Historical explanations remain incomplete. The 2021-08-08 22:00 UTC candle remains a suspected anomaly. Third-party tick archives used in selected investigations are unauthenticated diagnostic evidence, not authoritative data.

The raw CSV is local and immutable; it is not stored in Git. Every experiment must record the dataset fingerprint and explicit gap/anomaly handling. Do not fabricate missing candles, silently bridge discontinuities, or claim all gaps are verified.

See the [Research Dataset v1 manifest](research/xauusd/data/RESEARCH_DATASET_V1.md), [audit closure report](research/xauusd/data/AUDIT_CLOSURE_REPORT_2026-11-21.md), and [QuantStreet Project State](research/PROJECT_STATE.md).

**Permitted:** strategy-agnostic backtester development, engine validation, and controlled historical experiments under the manifest.

**Not authorised:** demo forward-testing, live execution, or real-capital deployment. These require separate readiness reviews and explicit approval.

The next engineering milestone is a strategy-agnostic backtesting foundation. Correct event ordering, no look-ahead, time/session awareness, configurable execution assumptions and costs, risk controls, analytics, reproducible experiment metadata, and synthetic/hand-calculated validation cases must be designed before strategy-specific implementation. EMA Cross-and-Retest may be an early research candidate, but it must not dictate the generic engine design.

## Working approach

- Keep hypotheses, raw observations, and conclusions distinguishable.
- Keep each strategy's research record and evidence separate, including when strategies share indicators or infrastructure.
- Prefer small, testable changes and reproducible experiments.
- Record parameter choices before examining outcomes where possible.
- Include failed tests and negative results; do not cherry-pick.
- Keep research, backtest, paper-trading, and live results clearly separated.
- Do not transfer performance claims from one market, broker, data source, timeframe, or execution model to another without separate validation.
- Treat capital preservation and operational safety as first-class concerns.

## Disclaimer

Quant Street is an experimental research project for educational and technical development. Trading financial instruments involves substantial risk, including the possible loss of capital. Backtest results are not guarantees of future performance. This repository is not investment advice, a signal service, or a promise of returns.
