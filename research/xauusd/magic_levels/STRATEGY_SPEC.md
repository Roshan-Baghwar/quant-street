# XAUUSD Magic Levels — Strategy Specification

**Status:** Research hypothesis; not validated or approved for live trading  
**Version:** 0.2-draft  
**Market:** XAUUSD (gold priced in USD)  
**Chart/research timeframe:** 5-minute candles  
**Research timezone:** Asia/Kolkata (UTC+05:30)  
**Initial manual analysis start:** approximately 07:00 IST; exact backtest cutoff/start policy remains to be frozen.

This document captures the current research rules and distinguishes user decisions from unresolved implementation details. Do not silently fill unresolved items with assumptions.

## 1. Daily reference and Magic %

### VIX session-open reference
Use the **open of the VIX reference candle identified as the session-open candle on the relevant Vantage/TradingView chart/feed**.

- Do not hard-code 03:30 IST as a universal timestamp.
- Earlier observations used the 03:30 candle. On 9 November 2026, the 03:30 candle was absent on the observed chart (the sequence went from 02:40 to 04:30), and 04:30 appeared as the session-open candle.
- The operational observation is to use whichever candle the relevant chart/feed identifies as the session-open candle, even if its timestamp differs.
- The exact session identification rule must be made reproducible across feeds and dates before automated data collection.

The daily Magic percentage is:

\[
p_{day}=\frac{VIX_{session\ open\ candle\ open}}{15.87}
\]

The coefficient 15.87 is currently an observed/guru-supplied hypothesis, not a statistically validated constant. Preserve the unrounded result in calculations. A rounded percentage may be displayed on a chart, but must not replace the precise value in research calculations. Keep the daily p fixed for that day's level analysis.

Potential coefficient alternatives (including a value motivated by square-root-of-trading-days reasoning) are research variants only. Do not tune the coefficient on the same outcomes used to report performance.

### XAUUSD analysis window
The user's manual workflow begins analysis at approximately **07:00 IST** and does not use XAUUSD price action before the session open as the day's analysis context. The session-open reference and the manual analysis-start time are distinct:
- VIX session-open candle supplies the daily Magic input.
- XAUUSD observations before the user's analysis start may exist in the data and may be relevant to causal anchor construction, but the strategy must explicitly define which of them are eligible.
- The 9 November 2026 example used a Day Low formed at 05:25 and observed the chart around 07:00. This creates an unresolved causal-definition question: whether pre-07:00 Day High/Low is eligible as an anchor must be explicitly decided before backtesting.

## 2. Anchors and level arithmetic

Candidate anchors are XAUUSD **Day High**, **Day Low**, and qualifying swing highs/lows. An anchor must be known as of the simulated decision timestamp; a final-day high/low must never be retroactively treated as known earlier.

For an anchor price A, daily percentage p, and selected multiple m:

- Upper extension: \(L_{up}=A\times(1+m\times p/100)\)
- Lower extension: \(L_{down}=A\times(1-m\times p/100)\)

### Candidate multiples
The candidate grid now explicitly includes quarter-step increments:

**0.5x, 0.75x, 1.0x, 1.25x, 1.5x, 1.75x, 2.0x, 2.25x, ...**

The +0.25x levels are additional candidates between the familiar half-step levels (for example, 0.75x is 0.5x + 0.25x; 1.25x is 1.0x + 0.25x). No level is proven superior or “sure-shot.” The research must compare eligible levels systematically and retain failed/temporary reactions, not select only the level that ultimately reversed.

Directional framing observed so far:
- From a known Day High, lower extensions are examined for potential long/reversal reactions.
- From a known Day Low, upper extensions are examined for potential short/reversal reactions.
- If price has already crossed a level, the same level may be studied as a continuation/retest reference, but that is a distinct setup class and must be tagged separately.

Do not use a later swing or later-established day extreme to create a signal in an earlier replay state.

## 3. Entry trigger — current settled hypothesis

For a planned setup, **when market price first touches/trades through the preselected level, immediately submit a MARKET order in the preplanned direction**.

- No candle-close confirmation.
- No candle-colour confirmation.
- A candle does not need to close beyond a level for the level to be considered crossed/broken.
- The planned direction and level must be determined before the touch; do not choose them after seeing the reaction.
- A historical level touch is not automatically an exact-price fill. The backtest must model market execution, spread, slippage, gaps, and data resolution.
- Reversal and continuation/retest are distinct setup classes.

A pending limit order is not the current entry rule.

## 4. Setup categories to keep separate

At minimum tag each candidate as one of:

1. **Reversal:** price approaches an extension from the anchor side and the planned trade fades the move.
2. **Continuation / retest:** price has crossed a reference level; a later retest is used to enter in the direction of the break.
3. **Missed / not executable:** the level or setup was identified only after its trigger, or execution could not be justified from the contemporaneous record.
4. **Hypothetical:** useful for studying a rule, but not counted as an executable trade under the frozen rules.
5. **Temporary reaction / pullback:** price reacts against the approach direction at a level but the move does not develop into a sustained reversal. Record its subsequent MFE/MAE and later path; do not label it a successful reversal based only on the initial candle.

A regime label such as sideways, ordinary directional, or strong one-way movement is currently an unvalidated hypothesis. It must eventually be defined using objective, causal features rather than retrospective chart judgement.

## 5. V1 risk, stop, and target proposal

The current simplified V1 research configuration selected in discussion is:

- **Fixed Stop Loss: 50 pips.**
- **Fixed Take Profit: minimum 3R.**
- No moving SL to cost-to-cost.
- No trailing stop or dynamic SL.
- No dynamic TP or partial exit in this V1 proposal.
- No automatic re-entry after an exit in V1.
- A trade is closed by its fixed SL or fixed TP.

With a 50-pip stop, 1R is 50 pips and 3R corresponds to 150 pips, **once the XAUUSD pip-to-price convention is formally defined**.

**Unresolved implementation blocker:** do not assume that 1 pip equals 0.01 XAUUSD price units until the selected broker/feed's symbol specification is verified. Until then, “50 pips” is a risk parameter in pip units, not a known price distance. The exact deterministic interpretation of “minimum 3R” also needs to be frozen (for example, exactly 3R versus a predefined target at or beyond 3R). Do not code an arbitrary interpretation.

Historical examples used manually selected stops and targets and must not be retroactively relabelled as trades following this new V1 configuration. In particular, the 9 November chart's approximately 50–60 pip stop and large observed move are discovery observations, not a verified 50-pip/3R simulation.

Before a performance backtest, also freeze:
- account currency, risk fraction/fixed risk, volume calculation, lot-step/minimum, and leverage/margin assumptions;
- spread, commission, slippage, fill policy, and handling of gaps;
- session cutoff, overnight positions, and forced exit policy;
- quote side used for triggers and fills (bid, ask, last, or other executable quote);
- ambiguous OHLC-bar handling.

When SL and TP are both touched within one OHLC candle and their order cannot be inferred, use higher-resolution data or a conservative ambiguity rule. Never assume the favorable sequence.

## 6. Required decision-time record

For every replayed decision, capture at least:
- date, timestamp, timezone, instrument/feed, timeframe;
- VIX session-open candle timestamp and open, coefficient, precise p;
- XAUUSD analysis-start timestamp and current known session/day high and low plus their timestamps;
- each eligible anchor, how/when it became known, level multiple, calculated level;
- setup class, planned side, trigger timestamp and market fill assumptions;
- fixed SL and TP, pip convention, sizing and cost assumptions (or mark unresolved);
- decision made at that time, including no-trade/missed alternatives;
- outcome and whether it is executable, hypothetical, temporary reaction, or retrospective;
- chart link/source, notes, and any correction history.

Keep all eligible candidate levels and negative/no-trigger observations, not only winners. Record repeated touches separately and state whether they occurred while an earlier trade was still active or after it had exited.

## 7. Current evidence and interpretation

The case log in [CASE_STUDIES.md](CASE_STUDIES.md) records a small number of manually reviewed chart examples from 21–22 October and 9 November 2026. They are **exploratory anecdotes**, selected during strategy discovery, with some manually approximated chart measurements and acknowledged hindsight/selection risk. They do not establish expectancy, win rate, robustness, or an edge.

## 8. Open specification items

See [BACKTEST_PROTOCOL.md](BACKTEST_PROTOCOL.md) and the QuantStreet XAUUSD research discussion issue for unresolved decisions and the minimum validation protocol. Any rule change must be versioned and evaluated as a separate experiment.
