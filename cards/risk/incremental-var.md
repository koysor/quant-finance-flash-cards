# Incremental VaR

**Topic:** Risk
**Tags:** incremental var, marginal var, pre-trade risk, var limits, diversification
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Incremental VaR is the change in a portfolio's Value at Risk from adding (or removing) a whole new trade: the VaR after the trade minus the VaR before. It is exact, but it needs the portfolio to be revalued with and without the trade. For small trades it is approximated by the trade size multiplied by the **marginal VaR** of the positions it changes.

## Key Formula

For a portfolio $P$ and a new trade $a$:

$$\text{IVaR} = \text{VaR}(P + a) - \text{VaR}(P)$$

For a small trade, the first-order approximation is

$$\text{IVaR} \approx \sum_i a_i\,\text{MVaR}_i = \mathbf{a}^\top \nabla\,\text{VaR}(P)$$

VaR is convex in position size. For a trade that adds to existing risk, the true IVaR is therefore **larger** than the marginal approximation, and the gap grows with trade size.

## Example

Equity and rates desks have daily P&L standard deviations of £20m and £10m, with correlation 0.3, so 99% VaR is £57.93m ($z = 2.326$). The rates desk's marginal VaR is £1.495m per £1m of standard deviation.

| Rates trade added | New rates σ | New VaR | True IVaR | Marginal estimate |
|---|---|---|---|---|
| +£1m σ | £11m | £59.45m | £1.52m | $1 \times 1.495 = £1.50\text{m}$ |
| +£5m σ | £15m | £66.00m | £8.08m | $5 \times 1.495 = £7.48\text{m}$ |

For the small trade the approximation is within 2%. For the large trade it understates the VaR increase by 7%.

## Remember

Incremental VaR is the pre-trade check: it answers "how much of the desk's VaR limit does this trade use?" A hedging trade has negative incremental VaR, which frees up limit even though it adds a position. Incremental VaRs are **not additive**: the IVaR of two trades together is not the sum of their separate IVaRs, because each depends on what is already in the book. Use component VaR to divide existing risk among desks, and incremental VaR to decide whether a new trade fits. For large or non-linear trades, such as options near a barrier, compute it by full revaluation rather than from marginal VaR.
