# XAUUSD Research

This area contains XAUUSD-specific research. Keep strategy-specific logic and observations within the relevant subdirectory, while reusable capabilities may later move to shared infrastructure after their common requirements are established.

## Strategy tracks

- [Magic Levels](magic_levels/) — active initial research track focused on projected levels and reversal setups. Its formal rules, case studies, and backtest protocol are maintained in [the strategy research record](magic_levels/README.md).
- [EMA Break-and-Retest Continuation](ema_break_retest/) — separate research candidate using a potential 20 EMA break/retest sequence to study trend continuation. Specification is incomplete; no implementation or edge is assumed.

Each strategy must maintain its own hypotheses, operational rules, experiments, risk model, and validation record. Shared indicators or infrastructure do not merge strategy logic.
