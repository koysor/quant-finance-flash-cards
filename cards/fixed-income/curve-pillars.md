# Curve Pillars

**Topic:** Fixed Income
**Tags:** curve construction, pillars, bucketed risk, dv01, interpolation, hedging
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Curve pillars (or nodes) are the maturities at which a yield curve is pinned by a calibrating market instrument, such as a deposit, a futures contract or a swap. Values between pillars come from interpolation alone. Which pillars are chosen therefore decides both the shape the curve can take and the buckets into which interest-rate risk is reported and hedged.

## Key Formula

For a cash flow at time $t$ between pillars $T_a < t < T_b$, with linear interpolation in zero rates:

$$r(t) = w\,r(T_a) + (1-w)\,r(T_b), \qquad w = \frac{T_b - t}{T_b - T_a}$$

The cash flow's rate sensitivity is split between the two pillars in the same proportions:

$$\frac{\partial V}{\partial r(T_a)} = w\,\frac{\partial V}{\partial r(t)}, \qquad \frac{\partial V}{\partial r(T_b)} = (1-w)\,\frac{\partial V}{\partial r(t)}$$

To express risk against the quoted instruments rather than the zero rates, multiply by the Jacobian $\partial r(T_k)/\partial q_j$, the sensitivity of each zero rate to each market quote $q_j$.

## Example

A payment worth £10m in present value falls due in 7 years. The curve has pillars at 5 and 10 years only. With continuous compounding, the DV01 to the 7-year zero rate is $7 \times £10\text{m} \times 0.0001 = £7{,}000$.

$w = (10 - 7)/(10 - 5) = 0.6$, so:

- 5-year bucket: $0.6 \times £7{,}000 = £4{,}200$
- 10-year bucket: $0.4 \times £7{,}000 = £2{,}800$

The desk hedges with 5-year and 10-year swaps. If a 7-year pillar is added, the full £7,000 moves into the 7-year bucket and the hedge changes to a single 7-year swap.

## Remember

Pillars should sit where liquid hedging instruments trade, because bucketed DV01 is only useful if each bucket can be offset with a real trade. With too few pillars the curve cannot capture features such as central bank meeting dates or the year-end funding turn, and risk is smeared across distant hedges. With too many illiquid pillars the curve picks up noise from stale quotes, and the risk report demands hedges nobody can execute. A short end with daily or meeting-date pillars and a long end at 2, 3, 5, 7, 10, 15, 20 and 30 years is a common compromise. Risk-based capital rules use their own fixed tenor grids, so many banks also map pillar risk onto those regulatory tenors.
