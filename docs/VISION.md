# Quant Street Vision

## Purpose

Quant Street is WOLVSTREET's dedicated research and systematic-trading initiative. Its purpose is to turn market hypotheses into explicit rules, test those rules with reproducible methods, and only then consider whether a strategy is suitable for paper or live execution.

It is a separate repository because its working cycle—market data, Python research, experiments, statistical validation, risk analysis, and execution adapters—is distinct from the main WOLVSTREET product/application cycle.

## Long-term ambition

The project should be capable of supporting multiple markets and strategy families without being tied to one guru method, instrument, broker, or execution platform.

The broad areas are:

- **Research tracks:** XAUUSD, NASDAQ/USTECH, BTC, and future markets as justified.
- **Shared research capabilities:** market data, backtesting, experiment tracking, performance analytics, and validation.
- **Risk capabilities:** strategy risk, portfolio risk, and exposure limits.
- **Execution connectivity:** MT5 first; broker and exchange integrations later where appropriate.
- **Ecosystem relationship:** a possible future integration with WOLVS Desk / WOLVSTREET, while maintaining independent development and research records.

## First research track

XAUUSD Magic Levels is the initial hypothesis being studied. It is a starting point, not the identity or limit of Quant Street.

The strategy's rules, assumptions, and observations should be documented in its own research area. We will not treat early chart observations or a small number of examples as proof of an edge.

## Evolution principles

1. **Research before automation.** A script or EA should encode a clearly defined and tested strategy, not replace strategy definition.
2. **Evidence before expansion.** Add infrastructure and markets when a real research need emerges.
3. **Modularity without overengineering.** Share stable, genuinely common capabilities; keep market-specific behavior close to its research module.
4. **Reproducibility.** Data versions, parameters, assumptions, and experiment outcomes should be traceable.
5. **Risk first.** No return target overrides risk limits or evidence quality.
6. **Integration, not repository coupling.** Future WOLVSTREET integration can happen through well-defined APIs, packages, or services; a repository merge is not a prerequisite.
