# Component VaR

**Topic:** Risk
**Tags:** component var, marginal var, euler allocation, risk contribution, capital allocation, diversification
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Component VaR splits a portfolio's total Value at Risk into contributions from each position or desk, and the contributions add up exactly to the total. Each contribution is the position's size multiplied by its **marginal VaR**, the rate at which portfolio VaR changes as that position grows. A position that hedges the rest of the book has a negative component.

## Key Formula

For a normally distributed P&L with exposure vector $\mathbf{w}$ (in £), covariance matrix $\Sigma$ and confidence multiplier $z$:

$$\text{VaR}_p = z\,\sigma_p = z\sqrt{\mathbf{w}^\top \Sigma\,\mathbf{w}}$$

$$\text{MVaR}_i = \frac{\partial\,\text{VaR}_p}{\partial w_i} = z\,\frac{(\Sigma\mathbf{w})_i}{\sigma_p}, \qquad \text{CVaR}_i = w_i\,\text{MVaR}_i$$

VaR is homogeneous of degree one (doubling every position doubles VaR), so Euler's theorem guarantees:

$$\sum_i \text{CVaR}_i = \text{VaR}_p$$

In a historical or Monte Carlo VaR, the component is estimated as position $i$'s loss in the scenarios at or near the VaR quantile.

(Here "CVaR" means component VaR, not conditional VaR.)

## Example

An equity desk has a daily P&L standard deviation of £20m and a rates desk £10m, with correlation 0.3. At 99% ($z = 2.326$):

$$\sigma_p^2 = 20^2 + 10^2 + 2(0.3)(20)(10) = 620 \;\Rightarrow\; \sigma_p = £24.90\text{m}, \quad \text{VaR}_p = £57.93\text{m}$$

| Desk | Standalone VaR | Covariance with total | Component VaR | Share |
|---|---|---|---|---|
| Equity | £46.53m | $400 + 60 = 460$ | $2.326 \times 460/24.90 = £42.98\text{m}$ | 74% |
| Rates | £23.26m | $100 + 60 = 160$ | $2.326 \times 160/24.90 = £14.95\text{m}$ | 26% |

The standalone VaRs add up to £69.79m. Diversification saves £11.86m, and the components divide the £57.93m that remains.

## Remember

Banks use component VaR, or component expected shortfall, to set desk limits and allocate capital. A desk is charged for the risk it **adds** to the firm, not for its standalone risk. This rewards a desk whose positions offset the rest of the book: a negative component means the desk reduces firm-wide VaR, even if its own VaR is large. Do not confuse component VaR with **incremental VaR**, which is the change in VaR from adding a whole new trade. Marginal VaR approximates incremental VaR only for small trades. Expected shortfall is also homogeneous of degree one, so the same Euler decomposition works under FRTB.
