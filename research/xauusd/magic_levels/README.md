# XAUUSD Magic Levels

This is the first Quant Street research track.

## Research record

- [Strategy specification](STRATEGY_SPEC.md) — session-open VIX reference, Magic % calculation, anchor/level arithmetic, quarter-step candidate grid, market-on-touch entry hypothesis, and current V1 risk proposal.
- [Preliminary case studies](CASE_STUDIES.md) — preserved notes for 21–22 October and 9 November 2026, including missed/hypothetical examples, temporary pullbacks, repeated touches, and explicit hindsight caveats.
- [Backtest protocol and open decisions](BACKTEST_PROTOCOL.md) — data, causal anchors, pip convention, fixed SL/TP, execution, and validation requirements.

## Current research state

The current V1 proposal is a fixed 50-pip SL and fixed TP of at least 3R, with no cost-to-cost movement, trailing, dynamic TP, partial exit, or automatic re-entry. This is not implementation-ready until the XAUUSD pip-to-price convention and deterministic TP interpretation are confirmed.

Candidate Magic multiples include 0.5x, 0.75x, 1.0x, 1.25x, 1.5x, 1.75x, 2.0x, 2.25x, and further quarter-step extensions. No level has been established as superior. The next research stage is to define causal anchors and collect all eligible level interactions, including failed/temporary reactions and no-trade events, before testing filters.

**Important:** chart examples are exploratory observations, not proof of profitability. Keep parameters, decision-time information, negative cases, and hindsight corrections explicit. Refer to the project research principles before interpreting outcomes.

## Discussion

The durable XAUUSD strategy discussion and decision log is maintained in [GitHub Issue #3 — XAUUSD Magic Levels Research Discussion](https://github.com/Roshan-Baghwar/quant-street/issues/3).