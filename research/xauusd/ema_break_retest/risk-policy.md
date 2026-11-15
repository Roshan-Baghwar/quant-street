# XAUUSD EMA Strategy — Initial MT5 Demo Risk Policy

**Status:** Approved initial research/demo controls  
**Applies to:** EMA Cross-and-Retest Rejection Strategy (Variants A and B)  
**Starting demo balance:** USD 10,000  
**Execution environment:** Exness MT5 demo (contract and execution specifications must be verified before implementation)

This document records the initial account-level risk controls. It does not establish that the strategy has an edge and does not authorise live trading.

## 1. Fixed position size during research

- Use **0.01 lot XAUUSD** for every trade during initial research, backtesting execution modelling, and initial live-validation planning.
- Do not automatically increase lot size as demo equity grows.
- The future capital-sizing idea of 0.01 lot per USD 100 capital (e.g. 0.10 lot per USD 1,000) is a later hypothesis only. It requires separate analysis and explicit approval before use.
- Do not increase lot size to compensate for a tighter stop.

## 2. Per-trade risk ceiling

- Maximum permitted risk for a new trade: **USD 25** (0.25% of the initial USD 10,000 demo balance).
- This is a ceiling, not a target. Lower-risk trades are acceptable.
- Calculate risk from the strategy's technically valid stop-loss distance using verified symbol contract specifications and include estimated spread, commission, and slippage.
- If a valid setup's stop would exceed USD 25 risk at 0.01 lot, **skip the trade**.
- Never tighten, relocate, or otherwise manipulate the technically determined stop to force a trade within the monetary ceiling.
- Do not take a trade merely because it appears to be a rare, exceptional, or “golden” opportunity.

## 3. Daily loss protection

- Initial daily loss ceiling: **USD 100** (1% of the initial USD 10,000 demo balance).
- The daily loss calculation must include realised P&L, floating/unrealised P&L, and trading costs.
- Once the daily loss limit is reached, block all new entries until the next trading day.
- No manual override because a later signal appears attractive.
- Existing positions continue under their original technical SL/exit rules. Do not manipulate their management to disguise or evade the daily loss.
- The exact daily reset boundary (broker trading-day boundary versus another defined boundary) remains open and must be verified against the Exness MT5 server timezone before implementation.

## 4. General principles

- Capital preservation takes priority over taking every signal.
- No forced trades, revenge trades, or risk-limit overrides.
- A technically valid setup can still be rejected by the account-level risk controls.
- Position sizing and risk limits must remain separate from strategy signal generation.
- All risk calculations must use verified XAUUSD contract size, tick size/value, account currency, commission, spread, and realistic slippage assumptions. Do not rely on an unverified generic contract calculation.

## 5. Status and limitations

These controls are approved for the initial USD 10,000 demo research configuration. They are not a final real-capital policy. Any change to fixed lot size, per-trade ceiling, daily ceiling, or scaling formula requires separate research and explicit approval.

The policy does not settle the strategy's stop buffer, take-profit method, broker-time reset boundary, or execution model.
