# Autocallable

**Topic:** Derivatives
**Tags:** autocallable, structured products, barrier option, path dependence, monte carlo, vega
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

An autocallable is a structured note on an equity index or stock that **redeems early** (is "called") on the first observation date the underlying is at or above a call barrier, paying back the notional plus accumulated coupons. If it is never called, the investor gets the notional back at maturity unless the underlying has fallen below a lower **knock-in barrier**, in which case the investor bears the full loss of the underlying. The investor is effectively selling a down-and-in put to fund the coupon.

## Key Formula

With observation dates $t_1, \dots, t_n = T$, annual coupon $c$, call barrier $B_c$ (often $100\%$ of $S_0$) and knock-in barrier $B_{ki}$ (often $60\%$):

**Early redemption** at the first $t_i$ with $S_{t_i} \ge B_c$:

$$\text{Pay } N\,(1 + i\,c)$$

**At maturity**, if never called:

$$\text{Payoff} = \begin{cases} N & S_T \ge B_{ki} \\ N\,\dfrac{S_T}{S_0} & S_T < B_{ki} \end{cases}$$

The price is the discounted expected payoff over simulated paths:

$$V_0 = \mathbb{E}^{\mathbb{Q}}\!\left[\sum_{i=1}^{n} D(t_i)\,\text{CF}_{t_i}\right]$$

The early redemption depends on the path, so it is priced by Monte Carlo under a local or stochastic volatility model.

## Example

A 3-year note with notional 100, an 8% annual coupon, annual observations, a 100% call barrier and a 60% knock-in barrier at maturity:

| Path (index level at years 1, 2, 3) | Outcome | Paid |
|---|---|---|
| 105% | Called at year 1 | 108 at year 1 |
| 95%, 102% | Called at year 2 | 116 at year 2 |
| 90%, 80%, 70% | Not called; above 60% | 100 at year 3 |
| 90%, 85%, 50% | Not called; below 60% | 50 at year 3 |

An 8% coupon when rates are 4% is paid for by the put the investor has sold: the investor loses half the notional if the index halves.

## Remember

Autocallables are among the most widely sold retail structured products in Asia and Europe, and their volume is large enough to move equity volatility markets. The issuing banks own the down-and-in puts that investors sell, so they are long volatility and long skew, and they sell volatility to hedge it. That steady supply holds down implied volatility on indices such as the Nikkei, the Euro Stoxx 50 and the HSCEI. When the underlying falls close to the knock-in barrier, the issuer's exposure to small moves (gamma) and to volatility (vega) jumps, and its hedging can amplify the sell-off. Korean retail investors took heavy losses on HSCEI-linked autocallables when that index fell in 2015–16 and again in 2023–24. Pricing needs a model that fits the volatility smile, because the knock-in put sits far below the current price, where skew dominates.
