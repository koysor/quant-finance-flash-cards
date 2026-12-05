# Worst-of Autocallable

**Topic:** Derivatives
**Tags:** worst-of, autocallable, correlation risk, structured products, basket, dispersion
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

A worst-of autocallable is an autocallable note on a basket of stocks or indices, in which every barrier test uses the **worst-performing** underlying. The note is called only if all the underlyings are above the call barrier, and the investor takes a loss if any single one falls below the knock-in barrier. Because the worst of several assets is more likely to breach a barrier than any one of them, the note pays a higher coupon, and its value depends on the **correlation** between the underlyings.

## Key Formula

With $m$ underlyings, the barrier tests use the worst performance:

$$X_t = \min_{1 \le j \le m} \frac{S^j_t}{S^j_0}$$

The payoff is the single-asset autocallable payoff with $S_t/S_0$ replaced by $X_t$. For two assets with knock-in probabilities $p_1$ and $p_2$ at maturity, the probability of a loss satisfies:

$$\max(p_1, p_2) \;\le\; \Pr(X_T < B_{ki}) \;\le\; p_1 + p_2$$

It equals $\max(p_1,p_2)$ under perfect correlation (when $p_1 = p_2$) and rises towards $p_1 + p_2$ as correlation falls.

## Example

A 3-year note on two stocks has a 60% knock-in barrier. Each stock alone has a 15% chance of ending below 60%.

| Correlation | Probability the worst ends below 60% |
|---|---|
| Perfect ($\rho = 1$) | 15% |
| Independent ($\rho = 0$) | $1 - 0.85^2 = 27.75\%$ |

At year 3, stock A is at 120% and stock B at 55%. The worst-of is 55%, below the barrier, so the investor receives **55** per 100 of notional, even though stock A has risen 20%. The extra coupon is payment for this risk.

## Remember

The investor in a worst-of note is short a worst-of put, whose value **falls** as correlation rises, so the investor gains when correlation is high. The issuing bank holds the opposite position and gains when correlation is low. Implied correlation trades in thin markets, so desks manage the resulting correlation exposure through dispersion trades (index volatility against single-stock volatility), correlation swaps and correlation limits. In a sell-off correlations jump towards one: every stock falls together, and both the realised and implied correlation used to price the books move sharply at the moment the barriers are being tested. Pricing therefore needs a multi-asset Monte Carlo with a correlation matrix and the volatility smile of every underlying.
