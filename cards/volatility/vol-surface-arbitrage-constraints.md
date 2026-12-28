# Volatility Surface Arbitrage Constraints

**Topic:** Volatility
**Tags:** arbitrage-free, volatility surface, butterfly arbitrage, calendar spread, static arbitrage, no-arbitrage
**Created:** 2026-06-02
**Author:** Claude Sonnet 4.6

---

## Definition

An implied volatility surface is **free of static arbitrage** if and only if it satisfies the following constraints: **butterfly arbitrage** (no negative probability density at any strike), **calendar spread arbitrage** (total variance non-decreasing in maturity at each forward log-moneyness), and **call spread arbitrage** (call prices non-increasing in strike, falling no faster than the discount factor), together with call prices tending to zero as the strike grows large. Violating any constraint allows a model-free profit from a portfolio of traded options — a fundamental requirement for any vol surface used in production pricing.

## Key Formula

Let $w(k, T) = \hat{\sigma}^2(k,T)\cdot T$ be the total implied variance as a function of log-moneyness $k$ and maturity $T$.

**Butterfly arbitrage free** (positive density): the probability density of $\ln(S_T/F)$ is non-negative iff:

$$g(k) = \left(1 - \frac{k\,\partial_k w}{2w}\right)^2 - \frac{(\partial_k w)^2}{4}\!\left(\frac{1}{w} + \frac{1}{4}\right) + \frac{\partial_{kk} w}{2} \ge 0 \quad \forall k$$

**Calendar spread arbitrage free**: for $T_1 < T_2$:

$$w(k, T_1) \le w(k, T_2) \quad \forall k$$

i.e. total implied variance must be non-decreasing in maturity at each fixed log-moneyness $k = \ln(K/F_T)$.

**Call spread arbitrage free**: $-e^{-rT} \le \partial_K C(K,T) \le 0$. (Convexity in $K$, $\partial_{KK}C \ge 0$, is the butterfly condition.)

## Example

A generated surface gives a 1-week ATM implied volatility of 40% and a 1-month ATM implied volatility of 18%:

$$w_{1W} = \frac{0.40^2}{52} = 0.0031, \qquad w_{1M} = \frac{0.18^2}{12} = 0.0027$$

Total variance **falls** with maturity, a calendar violation. With zero rates and dividends and a share price of £100, the at-the-money calls cost about £2.21 (1 week) and £2.07 (1 month). Sell the 1-week call and buy the 1-month call for a credit of £0.14. After one week the longer call is worth at least its intrinsic value, which covers whatever is owed on the shorter one, so the £0.14 is riskless profit.

## Remember

Arbitrage constraints are the **sanity checks** that any generated or calibrated vol surface must pass before being used for pricing. Normalising flows and RL-trained pricing models do not automatically respect these constraints — a flow that maximises likelihood on historical surfaces may occasionally generate a surface with a localised butterfly violation in the far wings or a calendar spread violation at short maturities. Production systems therefore apply a **post-processing filter**: check all three constraint families on the generated surface and either reject the sample or apply a convex projection to the nearest arbitrage-free surface. For SVI slices written in total variance, Lee's moment formula requires $b(1+\lvert\rho\rvert) \le 2$: a quick filter on the wings that is necessary but not sufficient, so $g(k) \ge 0$ must still be checked.
