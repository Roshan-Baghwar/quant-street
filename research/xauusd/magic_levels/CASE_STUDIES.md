# XAUUSD Magic Levels — Preliminary Case Studies

**Evidence status:** exploratory manual chart observations, not a validated backtest.  
**Timezone:** IST (UTC+05:30).  
**Warning:** Entries/levels may have been manually measured on TradingView and can contain approximation error. Some choices were made after the future chart was visible. These cases must not be used as unbiased performance estimates.

The purpose is to preserve what was discussed, including missed trades and hindsight caveats, before implementing a systematic replay.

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
- Chart: https://www.tradingview.com/x/em5x6fMc/

## Data quality and follow-up

- These records do not include complete tick/bid-ask data, confirmed broker specifications, exact order timestamps/fills, or uniform costs.
- Some anchors and measurements were read from chart tools; recalculation from raw data is required.
- The collection process was not a pre-registered exhaustive sample and may suffer from selection bias.
- Preserve the original narrative; corrections should be appended or versioned rather than silently erasing it.
- Do not calculate an aggregate win rate or claim a positive edge from these cases.
