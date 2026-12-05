# Discount Curve vs Projection Curve

**Topic:** Fixed Income
**Tags:** discount curve, projection curve, multi-curve, ois discounting, swap pricing, curve construction
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

In a multi-curve setting, a swap is priced with two different curves. The **discount curve** $P_d(0,T)$, normally the OIS curve set by the collateral agreement, converts future cash flows into present values. The **projection curve** (also called the forecasting curve) $P_p(0,T)$ generates the expected fixings of a floating index such as 3-month EURIBOR or term SOFR. The projection curve is never used to discount anything.

## Key Formula

Projected forward for the period $[t_{i-1}, t_i]$, with accrual fraction $\delta_i$:

$$F_i = \frac{1}{\delta_i}\left(\frac{P_p(0,t_{i-1})}{P_p(0,t_i)} - 1\right)$$

Value of a receive-floating, pay-fixed swap with fixed rate $K$ and notional $N$:

$$V = N \sum_{i=1}^{n} \delta_i\,P_d(0,t_i)\,\bigl(F_i - K\bigr)$$

**Dual-curve bootstrapping:** build $P_d$ from OIS quotes first. Then, holding $P_d$ fixed, solve for each $F_i$ so that each quoted swap has $V = 0$.

With a single curve ($P_d = P_p$), the floating leg collapses to $\sum \delta_i P(0,t_i) F_i = 1 - P(0,T)$, so a floater plus its notional is worth exactly par. With two curves this identity **fails**.

## Example

OIS discount factors are $P_d(0,1) = 0.9709$ and $P_d(0,2) = 0.9426$ (3% annual). The 2-year annual EURIBOR swap rate is $K = 4.0\%$, and the first fixing is $F_1 = 3.8\%$.

Solving for $F_2$ so that the swap is worth zero:

$$0.04\,(0.9709 + 0.9426) = 0.038 \times 0.9709 + F_2 \times 0.9426 \;\Rightarrow\; F_2 = 4.21\%$$

The floating leg is worth $0.0765$ per unit of notional, while $1 - P_d(0,2) = 0.0574$. A 2-year EURIBOR floater discounted on OIS is therefore worth **101.91**, not 100, because each EURIBOR coupon pays about 1% more than the OIS rate used to discount it.

## Remember

Separating the two curves separates the risks. A desk reports **discount risk** (sensitivity to the OIS curve, driven by collateral terms) apart from **projection risk** (sensitivity to the index forwards, driven by the market's rate expectations). It hedges the gap between them with basis swaps. Changing the collateral agreement moves only the discount curve. When the clearing houses switched EUR discounting from EONIA to €STR in July 2020, and USD discounting from Fed Funds to SOFR in October 2020, every cleared swap's projected cash flows stayed the same while its PV changed. The clearing houses paid cash compensation to offset exactly that discount-curve revaluation.
