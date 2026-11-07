# Architecture Direction

This document describes the intended shape of Quant Street. It is deliberately aspirational in places. The implementation should remain small until experiments establish what is needed.

## Conceptual layers

```text
Research Tracks
  ├── XAUUSD / strategy modules
  ├── NASDAQ-USTECH / strategy modules
  └── BTC / strategy modules
          │
          ▼
Shared Research Infrastructure
  ├── Market Data
  ├── Backtesting
  ├── Experiment Tracking
  ├── Performance Analytics
  └── Validation
          │
          ▼
Risk
  ├── Strategy Risk
  ├── Portfolio Risk
  └── Exposure Limits
          │
          ▼
Execution Adapters
  ├── MT5
  ├── Broker Integrations
  └── Exchange Integrations
```

The diagram is a conceptual map, not a claim that all layers exist or that every strategy must use every component.

## Responsibilities

### Research

Instrument- and strategy-specific code, assumptions, notebooks, and experiment records belong in the relevant research track. Strategy logic should be explicit and testable.

### Shared research infrastructure

Common components may eventually provide:

- Market data ingestion, normalization, quality checks, and provenance.
- Backtesting primitives with realistic event ordering and execution assumptions.
- Experiment metadata, parameter records, and reproducible results.
- Metrics and visual analytics, including drawdown and risk-adjusted performance.
- Validation methods such as out-of-sample testing, walk-forward analysis, sensitivity checks, and robustness tests.

Avoid extracting a shared abstraction until at least one concrete use case demonstrates the need.

### Risk

Risk responsibilities should be distinct from signal generation. Potential areas include per-trade/strategy limits, portfolio exposure and correlation, and aggregate limits. Any future live system should have explicit safeguards and failure behavior.

### Execution

Execution adapters should isolate broker/platform-specific details from research logic. MT5 is the initial direction; future broker and exchange support is conditional on actual requirements. A backtest fill model is not equivalent to live execution.

## Repository layout

The README contains the current proposed tree. Folders and packages will be introduced as working code arrives. A directory name in the target layout does not imply that a production-ready subsystem exists.

## Future WOLVSTREET relationship

Quant Street remains a separate research source of truth. If a strategy or service later becomes part of WOLVS Desk, integration should be designed explicitly—potentially through APIs, packages, or services—with clear ownership, security, operational controls, and deployment boundaries.
