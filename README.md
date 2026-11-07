# Quant Street

**Quant Street is a research-first initiative for developing, testing, validating, and eventually executing systematic trading strategies.**

It is part of the broader WOLVSTREET vision. The project is intentionally separate from the main WOLVSTREET application repository: Quant Street has its own research, data, experimentation, risk, and execution lifecycle.

> **First principle:** a trading idea is a hypothesis, not an edge. We seek evidence through reproducible research and realistic validation. Nothing here promises profits or removes market risk.

## Long-term direction

Quant Street is intended to grow beyond a single instrument or strategy. Its first active research track is **XAUUSD Magic Levels**. Over time, research may expand to NASDAQ/USTECH, BTC, and other markets as data, hypotheses, and validation justify it.

The intended evolution is:

- **Research:** instrument- and strategy-specific hypotheses, experiments, and research notebooks.
- **Shared research infrastructure:** common market data handling, backtesting, experiment tracking, analytics, and validation.
- **Risk:** strategy-level risk controls, portfolio-level risk, and exposure limits.
- **Execution:** initially MetaTrader 5 (MT5), with broker and exchange adapters considered as needed.
- **WOLVSTREET integration:** a future connection to WOLVS Desk or the broader ecosystem, without requiring this repository to be merged into the main product codebase.

See [Vision](docs/VISION.md), [Architecture](docs/ARCHITECTURE.md), and [Research Principles](docs/RESEARCH_PRINCIPLES.md) for the fuller direction.

## Intended project structure

This is a **target architecture, not a mandate to implement everything now**. We will introduce modules incrementally when research and evidence require them. Empty abstractions and premature framework-building are intentionally avoided.

```text
quant-street/
├── README.md
├── docs/
│   ├── VISION.md
│   ├── ARCHITECTURE.md
│   └── RESEARCH_PRINCIPLES.md
├── research/
│   ├── xauusd/
│   │   └── magic_levels/
│   ├── nasdaq_ustech/
│   └── btc/
├── shared/
│   ├── market_data/
│   ├── backtesting/
│   ├── experiment_tracking/
│   ├── performance_analytics/
│   └── validation/
├── risk/
│   ├── strategy_risk/
│   ├── portfolio_risk/
│   └── exposure_limits/
├── execution/
│   ├── mt5/
│   ├── brokers/
│   └── exchanges/
└── tests/
```

## Current focus

1. Preserve and formalize the XAUUSD Magic Levels hypothesis and its observed rules.
2. Record research decisions at the time they would have been made, not with future candles visible.
3. Build reliable historical data and a reproducible backtest before considering automation.
4. Validate costs, slippage, execution assumptions, robustness, and risk before any live deployment.

The initial work is research and documentation. No live trading system is implied by this repository's existence.

## Working approach

- Keep hypotheses, raw observations, and conclusions distinguishable.
- Prefer small, testable changes and reproducible experiments.
- Record parameter choices before examining outcomes where possible.
- Include failed tests and negative results; do not cherry-pick.
- Keep research, backtest, paper-trading, and live results clearly separated.
- Treat capital preservation and operational safety as first-class concerns.

## Disclaimer

Quant Street is an experimental research project for educational and technical development. Trading financial instruments involves substantial risk, including the possible loss of capital. Backtest results are not guarantees of future performance. This repository is not investment advice, a signal service, or a promise of returns.
