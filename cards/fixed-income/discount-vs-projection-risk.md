# Discount Risk vs Projection Risk

**Topic:** Fixed Income
**Tags:** discount risk, projection risk, dv01, multi-curve, swap hedging, basis risk
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

In a multi-curve setting, a swap's interest-rate risk splits in two. **Projection risk** is the sensitivity to the index forwards that set the floating coupons. **Discount risk** is the sensitivity to the OIS curve that discounts every cash flow. The total DV01 for a parallel move of both curves is the sum of the two.

## Key Formula

For a receive-fixed swap with notional $N$, fixed rate $K$, projected forwards $F_i$ and OIS discount factors $P_d(0,t_i)$:

$$V = N \sum_{i=1}^{n} \delta_i\,P_d(0,t_i)\,\bigl(K - F_i\bigr)$$

**Projection risk** (1 bp on every forward):

$$\frac{\partial V}{\partial F} \times 0.0001 = -N \sum_{i} \delta_i P_d(0,t_i) \times 0.0001 = -N \cdot A \times 0.0001$$

where $A$ is the annuity factor.

**Discount risk** (1 bp on continuously compounded OIS zero rates, $\partial P_d/\partial r = -t_i P_d$):

$$\frac{\partial V}{\partial r_d} \times 0.0001 = -N \sum_{i} t_i\,\delta_i P_d(0,t_i)\bigl(K - F_i\bigr) \times 0.0001$$

Projection risk is close to the full annuity whatever the swap's value. Discount risk scales with the swap's PV, so it is roughly **zero for an at-market swap**.

## Example

A £100m 5-year receive-fixed swap has an annuity factor $A = 4.5$.

- **At-market** (PV = 0): projection DV01 $= £100\text{m} \times 4.5 \times 0.0001 = £45{,}000$ per bp. Discount DV01 is close to £0.
- **Off-market** (PV = +£5m, average cash-flow time about 3 years): projection DV01 is still about £45,000. Discount DV01 $\approx £5\text{m} \times 3 \times 0.0001 = £1{,}500$ per bp, a loss if OIS rates rise.

## Remember

The split tells a desk which instrument hedges which risk. Projection risk is hedged with swaps on the same index, such as 6-month EURIBOR swaps. Discount risk is hedged with OIS swaps or with basis swaps against OIS. A book of old, deep in-the-money swaps can be perfectly hedged against index forwards yet still lose money when OIS moves relative to EURIBOR, because its large PV carries discount risk. The same applies to a change of collateral terms: a new CSA or a clearing-house discounting switch changes only the discount curve, so it affects only discount risk, and only trades with a non-zero PV.
