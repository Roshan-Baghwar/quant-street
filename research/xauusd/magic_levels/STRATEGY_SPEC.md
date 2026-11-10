# XAUUSD Magic Levels — Strategy Specification

**Status:** Research hypothesis; not validated or approved for live trading  
**Version:** 0.1-draft  
**Market:** XAUUSD (gold priced in USD)  
**Chart/research timeframe:** 5-minute candles  
**Research timezone:** Asia/Kolkata (UTC+05:30)  
**Initial research window:** session reference through approximately 18:30–19:00 IST; exact cutoff is an experiment parameter to freeze before testing.

This document captures the rules discussed so far. It intentionally distinguishes established observations from implementation details that still require a decision. Do not silently fill unresolved items with assumptions.

## 1. Daily reference and Magic %

Two daily reference candles are used:

- **VIX reference:** Vantage VIX 5-minute candle opening at **03:30 IST**. Use its **open**.
- **XAUUSD session reference:** XAUUSD 5-minute candle opening at **04:30 IST**.

The daily Magic percentage is calculated as:

\[
p_{day}=\frac{VIX_{03:30\ open}}{15.87}
\]

The coefficient 15.87 is the currently observed/guru-supplied value, not a statistically validated constant. Research should preserve the unrounded result. A rounded percentage may be displayed on a chart, but must not replace the precise value in calculations. The day's p remains fixed for all subsequent level calculations.

Potential coefficient alternatives (including a value motivated by square-root-of-trading-days reasoning) are research variants only. Do not tune the coefficient on the same outcomes used to report performance.

## 2. Anchors and level arithmetic

Candidate anchors are the XAUUSD **Day High**, **Day Low**, and qualifying swing highs/lows. An anchor must be known as of the simulated decision timestamp; a final-day high/low must never be retroactively treated as known earlier.

For an anchor price A, daily percentage p, and selected multiple m:

- Upper extension: \(L_{up}=A\times(1+m\times p/100)\)
- Lower extension: \(L_{down}=A\times(1-m\times p/100)\)

The currently discussed multiples include **0.5x, 0.75x, 1.0x, and 1.5x**. These are candidate variants, not a claim that one is optimal.

Directional framing observed so far:
- From a known Day High, lower extensions are examined for potential long/reversal reactions.
- From a known Day Low, upper extensions are examined for potential short/reversal reactions.
- If price has already crossed a level, the same level may be studied as a continuation/retest reference, but that is a distinct setup class and must be tagged separately.

Do not use a later swing or later-established day extreme to create a signal in an earlier replay state.

## 3. Entry trigger — current settled rule

For a planned setup, **when market price first touches/trades through the planned level, immediately submit a MARKET order in the preplanned direction**.

- No candle-close confirmation.
- No candle-color filter.
- A candle does not need to close beyond a level for the level to be considered crossed/broken.
- The planned direction and level must be determined before the touch; do not choose them after seeing the reaction.
- A historical level touch is not automatically an exact-price fill. The backtest must model market execution, spread, slippage, gaps, and data resolution.

A pending limit order is not the current entry rule.

## 4. Setup categories to keep separate

At minimum tag each candidate as one of:

1. **Reversal:** price approaches an extension from the anchor side and the planned trade fades the move.
2. **Continuation / retest:** price has crossed a reference level; a later retest is used to enter in the direction of the break.
3. **Missed / not executable:** the level or setup was identified only after its trigger, or execution could not be justified from the contemporaneous record.
4. **Hypothetical:** useful for studying a rule, but not counted as an executable trade under the frozen rules.

A regime label such as sideways, ordinary directional, or strong one-way movement is currently an unvalidated hypothesis. It must eventually be defined using objective, causal features rather than retrospective chart judgement.

## 5. Risk, stop, target, and sizing

Historical examples have used manually chosen stops and targets, including roughly 50-pip stops, 1:3 reward/risk targets, and targets at other Magic Levels. **There is not yet one settled universal SL/TP rule.** Do not treat these examples as the formal strategy.

Before a performance backtest, freeze and version:
- exact XAUUSD pip/point convention and broker contract specification;
- stop placement formula and whether stop is fixed-distance or structure/level based;
- target formula, including whether partial exits are allowed;
- account currency, risk fraction/fixed risk, volume calculation, lot-step/minimum, and leverage/margin assumptions;
- spread, commission, slippage, fill policy, and handling of gaps;
- session cutoff, overnight positions, and forced exit policy.

When SL and TP are both touched within one OHLC candle and their order cannot be inferred, use higher-resolution data or a conservative ambiguity rule. Never assume the favorable sequence.

## 6. Required decision-time record

For every replayed decision, capture at least:
- date, timestamp, timezone, instrument/feed, timeframe;
- VIX reference open, coefficient, precise p;
- current known session/day high and low plus their timestamps;
- each eligible anchor, how/when it became known, level multiple, calculated level;
- setup class, planned side, trigger timestamp and market fill assumptions;
- SL, TP, sizing and cost assumptions (or mark unresolved);
- decision made at that time, including no-trade/missed alternatives;
- outcome and whether it is executable, hypothetical, or retrospective;
- chart link/source, notes, and any correction history.

Keep all eligible candidate levels and negative/no-trigger observations, not only winners.

## 7. Current evidence and interpretation

The case log in [CASE_STUDIES.md](CASE_STUDIES.md) records a small number of manually reviewed chart examples from 21–22 October 2026. They are **exploratory anecdotes**, selected during strategy discovery, with some manually approximated chart measurements and acknowledged hindsight/selection risk. They do not establish expectancy, win rate, robustness, or an edge.

## 8. Open specification items

See [BACKTEST_PROTOCOL.md](BACKTEST_PROTOCOL.md) for unresolved decisions and the minimum validation protocol. Any rule change must be versioned and evaluated as a separate experiment.
