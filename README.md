# Quant Street

**Quant Street is a research-first initiative for developing, testing, validating, and eventually executing systematic trading strategies.**

It is part of the broader WOLVSTREET vision. The project is intentionally separate from the main WOLVSTREET application repository: Quant Street has its own research, data, experimentation, risk, and execution lifecycle.

> **First principle:** a trading idea is a hypothesis, not an edge. We seek evidence through reproducible research and realistic validation. Nothing here promises profits or removes market risk.

## Long-term direction

Quant Street is intended to grow beyond a single instrument or strategy. Its first active research track is **XAUUSD**. Other XAUUSD strategy candidates are researched independently. Over time, research may expand to NASDAQ/USTECH, BTC, and other markets as data, hypotheses, and validation justify it.

The intended evolution is:

- **Market-specific research:** each market/instrument has its own collection of independently researched strategies.
- **Independent strategy evidence:** every strategy on every market has its own hypothesis, specification, parameters, data requirements, experiments, execution assumptions, risk rules, backtests, and validation record.
- **Cross-market strategy families:** shared strategy families are organised only after independent market-level validation.
- **Shared research infrastructure:** common capabilities such as market data handling, indicators, backtesting, experiment tracking, analytics, and validation may be reused across strategies and markets.
- **Risk:** strategy-level risk controls, portfolio-level risk, and exposure limits remain explicit concerns, distinct from signal generation.
- **Execution:** initially MetaTrader 5 (MT5), with broker and exchange adapters considered as needed.
- **WOLVSTREET integration:** a future connection to WOLVS Desk or the broader ecosystem, without requiring this repository to be merged into the main product codebase.

Reusable infrastructure does not imply universally valid strategy performance. Each market/strategy combination must earn its own evidence and approval.

See [Vision](docs/VISION.md), [Architecture](docs/ARCHITECTURE.md), and [Research Principles](docs/RESEARCH_PRINCIPLES.md).

## Intended project structure

This is a planned target architecture, not a mandate to implement everything now. Introduce directories and modules incrementally when research or implementation needs justify them.

```text
quant-street/
├── docs/
├── research/
│   ├── xauusd/
│   ├── nasdaq_ustech/
│   └── btc/
├── cross_market_strategies/
├── shared/
│   ├── market_data/
│   ├── indicators/
│   ├── backtesting/
│   ├── experiment_tracking/
│   ├── performance_analytics/
│   └── validation/
├── risk/
├── execution/
└── tests/
```

The conceptual architecture is intentionally strategy-agnostic. Do not build placeholder frameworks before a concrete use case requires them.

## Research and deployment lifecycle

- **Research candidate:** hypothesis recorded; rules may be incomplete.
- **Specification complete:** operational rules and assumptions are defined.
- **Backtested:** evaluated on historical data with documented assumptions.
- **Validated:** passed required out-of-sample and robustness checks for its stated scope.
- **Paper traded:** evaluated in forward simulation or a paper environment.
- **Approved for deployment:** separately reviewed for risk, execution, and operational readiness.
- **Deployed:** running in a controlled environment with monitoring and rollback/suspension rules.
- **Suspended / retired:** not currently authorised for use.

These are governance stages, not claims that every stage or supporting system currently exists.

## Current focus — 2026-11-21

### XAUUSD M5 Research Dataset v1

<badge-placeholder/>

The original local Exness MT5 XAUUSD M5 export is approved for **controlled historical research and backtester development** under [Issue #16](https://github.com/Roshan-Baghwar/quant-street/issues/16).

Dataset identity:
- Version: `xauusd-m5-exness-v1`
- Rows: 380,485
- Coverage: 2021-07-02 10:10 UTC to 2026-11-13 21:55 UTC
- SHA-256: `134a27660b097988a2cbae9b2ee65bb7a5ea79fddd0f4a0511f0fae15639fdf2`

The dataset contains 1,407 non-five-minute adjacent intervals: 1,059 recurring 65-minute patterns, 249 Friday-to-Sunday patterns, and 99 remaining intervals. Historical explanations remain incomplete. The 2021-08-08 22:00 UTC candle remains a suspected anomaly. Third-party tick archives used in selected investigations are unauthenticated and are not an authoritative source.

The raw CSV is local and immutable; it is not stored in Git. Every experiment must record the dataset fingerprint and explicit gap/anomaly handling. Do not fabricate missing candles, silently bridge discontinuities, or claim all gaps are verified.

Read:
- [Research Dataset v1 manifest](research/xauusd/data/RESEARCH_DATASET_V1.md)
- [Audit closure report](research/xauusd/data/AUDIT_CLOSURE_REPORT_2026-11-21.md)
- [Project state](research/PROJECT_STATE.md)

**Permitted:** strategy-agnostic backtester development, engine validation, and controlled historical experiments under the manifest.

**Not authorised:** demo forward-testing, live execution, or real-capital deployment. These require separate readiness reviews and explicit approval.

### Next engineering milestone

Design the reusable backtesting foundation independently of any one strategy. The engine should support correct event ordering and no look-ahead, time/session awareness, configurable execution assumptions and costs, risk controls, analytics, reproducible experiment metadata, and synthetic/hand-calculated validation cases. EMA Cross-and-Retest may later be an early research candidate; it must not dictate the generic engine design.

## Working approach

- Keep hypotheses, raw observations, and conclusions distinguishable.
- Keep each strategy's research record and evidence separate.
- Prefer small, testable changes and reproducible experiments.
- Record parameter choices before examining outcomes where possible.
- Include failed tests and negative results; do not cherry-pick.
- Keep historical backtests, demo forward tests, and live results clearly separated.
- Do not transfer performance claims across markets, brokers, data sources, timeframes, or execution models without separate validation.
- Treat capital preservation and operational safety as first-class concerns.

## Disclaimer

Quant Street is an experimental research project for educational and technical development. Trading financial instruments involves substantial risk, including the possible loss of capital. Backtest results are not guarantees of future performance. This repository is not investment advice, a signal service, or a promise of returns.
