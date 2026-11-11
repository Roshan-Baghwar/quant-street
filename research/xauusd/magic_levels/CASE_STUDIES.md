# XAUUSD Magic Levels — Preliminary Case Studies

**Evidence status:** exploratory manual chart observations, not a validated backtest.  
**Timezone:** IST (UTC+05:30).  
**Warning:** Entries/levels may have been manually measured on TradingView and can contain approximation error. Some choices were made after the future chart was visible. These cases must not be used as unbiased performance estimates.

The purpose is to preserve what was discussed, including missed trades, failed/temporary reactions, and hindsight caveats, before implementing a systematic replay.

## 2026-10-21

### Daily reference
- VIX (Vantage) 03:30 IST candle open: **18.250**
- Coefficient: **15.87**
- Exact Magic % recorded: **1.14996849401%**
- Displayed/rounded value: about **1.15%**
- 08:00 IST qualitative regime note: low/moderate directional movement (subjective, not an objective classifier).

### Case 1 — Day High lower 0.5x extension; hypothetical long
- Anchor: Day High **4131.812**
- 0.5x lower extension: **4108.111** (recorded)
- Observed low: **4106.028**
- Approximate reaction time: **06:35 IST**
- Hypothetical plan: long at 4108.111; SL **4102.98**; TP **4120.005**
- Outcome: target was reached before the 08:00 observation.
- Classification: **missed / hypothetical**, not a trade taken. Recorded as “No Trade” with hypothetical WIN.
- Price-distance result from listed prices: reward 11.894 / risk 5.131 ≈ **2.32R**, not 3R.
- Chart: https://www.tradingview.com/x/JQFORDuB/

### Case 2 — Day Low upper 0.5x extension; short reversal
- Anchor: Day Low **4105.941**
- 0.5x upper extension recorded: **4129.642**
- Approximate touch: **11:00 IST**
- Plan: short; SL **4134.59**; TP **4113.84**
- Outcome: reported target hit; reported approximately **3.19R** based on manually recorded levels.
- Context: sideways conditions were noted; the user described waiting for the level.
- Status: preliminary reported win; exact market-fill/cost model not applied.
- Chart: https://www.tradingview.com/x/dMrasgaB/

### Case 3 — Day Low upper extension; 0.75x short
- Anchor: Day Low **4105.941**
- 0.75x upper level recorded: **4141.536**
- Plan: short; SL **4146.658**; TP **4125.82**
- Outcome: reported target hit; approximately **3.07R** by the recorded price distances.
- **Hindsight warning:** the 0.75x multiple was selected after seeing the reversal. The user stated that without seeing the future they likely would have waited for 1x. This is not eligible as a baseline executable result unless 0.75x is chosen by a rule frozen before the touch.
- Chart: https://www.tradingview.com/x/skpXvXaI/

## 2026-10-22

### Daily reference
- VIX (Vantage) 03:30 IST candle open: **18.200**
- Coefficient: **15.87**
- Exact Magic % recorded: **1.1468178954%**
- User's rounded chart value: **1.14%**. Use exact p in research calculations.
- Early context: XAUUSD had been moving down from the 04:30 session reference; around 08:00 it appeared directional down. “Directional” is a subjective note, not a classifier.

### Case 1 — 0.5x break/retest continuation short
- Anchor: session/Day High reference **4146.25** (high of 03:30 candle, recorded)
- 0.5x level: around **4122.55**
- 0.75x level was reportedly rejected around **06:55 IST**; price had already traded below the 0.5x reference before 08:00.
- Around 08:00, price retested the 0.5x level from below; touch noted on the 08:00 candle.
- Plan: short on touch using market order; SL **4127.41**; TP **4098.74** (lower 1x level).
- Outcome: reported win. Listed price distances: risk 4.86, reward 23.81, approximately **4.90R** (before costs); user estimated about 4.8R.
- Classification: **continuation/retest**, distinct from a reversal setup. Candle-close confirmation was not part of the final entry rule.
- Chart: https://www.tradingview.com/x/jPg5pFqi/

### Case 2 — Day Low upper 0.75x short reversal
- Day Low anchor: **4066.83**, formed around **11:15 IST**
- Price had traded above the 0.5x extension; 0.5x was crossed without the expected reversal.
- 0.75x upper extension recorded: **4102.63**
- Approximate touch: **11:50 IST**
- Plan: short at market on touch; SL **4108.30**; TP1 **4078.81** (described as midpoint of lower half of the 1x range).
- Outcome: reported TP hit. Listed distances: risk 5.67, reward 23.82, approximately **4.20R** before costs.
- Alternative target at Day Low should be tested as a separate predefined variant, not substituted after seeing outcome.
- **Hindsight/selection warning:** user explicitly noted that 0.75x was selected with the reversal visible; if 0.5x had reversed, that level might have been declared “respected.” 0.75x is not established as the preferred multiple.

## 2026-11-09

### Daily reference and context
- VIX session-open candle open: **24.248**.
- The 03:30 candle was not present on the observed Vantage/TradingView chart; after the 02:40 candle, the next visible candle was 04:30, which appeared as the session-open candle. This case motivates the rule to use the chart/feed's session-open candle rather than hard-code 03:30.
- Coefficient: **15.87**.
- Exact Magic %: **24.248 / 15.87 = 1.52791430372%**.
- Chart value used by the user: **1.52%**.
- XAUUSD Day Low: **4054.32**, formed at **05:25 IST**.
- User's manual analysis begins around **07:00 IST**; price had rallied sharply from the low and crossed the 0.5x level by then. Pre-session XAUUSD movement is not used as the day's manual analysis context, though the Day Low formed at 05:25 was used as the anchor in this observation. Whether pre-07:00 extremes are eligible in a formal causal strategy remains an open decision.

### Level interactions and observed path
- Day Low upper 1.0x level: approximately **4116.08**.
- Day Low upper 1.25x level: approximately **4131.51**.
- Day Low upper 0.5x level: approximately **4085.19**.
- A short reversal was considered at 1.0x and the user noted it would have been stopped. The user is not certain whether they would actually have entered at 1.0x; retain this as a possible/hypothetical attempt, not a confirmed executed trade.
- Price also showed an attempted large red candle / bearish reaction at 0.75x. The user clarified this was a **temporary pullback** before price continued upward toward 1.0x and 1.25x, not the sustained reversal.
- At approximately **07:35 IST**, price touched 1.25x and reversed down toward 1.0x.
- From around 1.0x, price moved back up to 1.25x for a second touch, creating a double-top-like structure.
- On the second 1.25x touch, price developed sharp downside momentum and fell to the 0.5x level around **4085.19**.
- The user observed that a short from the 1.25x area could have captured a very large move, described as nearly **1:8 RR** relative to an approximately 50-pip stop. This is an observed chart excursion, not a validated average reward or a backtested trade outcome.

### Trade-management discussion and final V1 direction
- A fixed SL/TP approach was compared with moving SL to cost-to-cost after +1.5R or +2R and potentially re-entering after a cost-to-cost exit.
- The user chose to keep V1 simple: **fixed SL and fixed TP only**; no cost-to-cost movement, no trailing stop, no dynamic TP, and no automatic re-entry after exit.
- Current V1 risk proposal is **50-pip fixed SL and minimum 3R fixed TP**. The pip-to-price conversion and exact deterministic interpretation of “minimum 3R” are unresolved, so this case must not be recalculated as though those specifications were already applied.
- An earlier manually described stop around **4136.84** (roughly 50–60 pips by the user's chart convention) is not the same thing as the new formal 50-pip V1 parameter until the pip convention is confirmed.
- Chart: https://www.tradingview.com/x/th3b34HL/

## Data quality and follow-up

- These records do not include complete tick/bid-ask data, confirmed broker specifications, exact order timestamps/fills, or uniform costs.
- Some anchors and measurements were read from chart tools; recalculation from raw data is required.
- The collection process was not a pre-registered exhaustive sample and may suffer from selection bias.
- Preserve the original narrative; corrections should be appended or versioned rather than silently erasing it.
- Do not calculate an aggregate win rate or claim a positive edge from these cases.
