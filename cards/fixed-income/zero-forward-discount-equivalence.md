# Zero Rates, Forward Rates and Discount Factors

**Topic:** Fixed Income
**Tags:** zero rate, forward rate, discount factor, term structure, interpolation, curve construction
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Discount factors $P(0,T)$, zero rates $r(T)$ and forward rates $f(T_1,T_2)$ are three equivalent ways of describing the same yield curve. Any one of them determines the other two exactly. However, interpolating a curve between quoted maturities is **not** neutral: a smooth curve in one representation can be jagged in another.

## Key Formula

With continuous compounding:

$$P(0,T) = e^{-r(T)\,T} \qquad r(T) = -\frac{\ln P(0,T)}{T}$$

$$f(T_1,T_2) = \frac{\ln P(0,T_1) - \ln P(0,T_2)}{T_2 - T_1} = \frac{r(T_2)\,T_2 - r(T_1)\,T_1}{T_2 - T_1}$$

Going from forwards back to discount factors:

$$P(0,T_n) = \exp\!\left(-\sum_{i=1}^{n} f(T_{i-1},T_i)\,(T_i - T_{i-1})\right)$$

The quantity $r(T)\,T = -\ln P(0,T)$ links all three: zero rates are its average, forward rates are its slope.

## Example

| $T$ | Zero rate $r(T)$ | Discount factor $P(0,T)$ | Forward over the preceding year |
|---|---|---|---|
| 1 | 4.00% | $e^{-0.04} = 0.9608$ | 4.00% |
| 2 | 4.50% | $e^{-0.09} = 0.9139$ | $0.09 - 0.04 = 5.00\%$ |
| 3 | 4.80% | $e^{-0.144} = 0.8659$ | $0.144 - 0.09 = 5.40\%$ |

Now find the 1.5-year point between the 1-year and 2-year quotes:

- **Linear in zero rates:** $r(1.5) = 4.25\%$. The forward is $4.75\%$ on $[1, 1.5]$ and $5.25\%$ on $[1.5, 2]$, so the forward curve becomes a sawtooth.
- **Linear in $\ln P$ (flat forwards):** the forward is $5.00\%$ across the whole of $[1, 2]$, so $r(1.5) = 0.065/1.5 = 4.33\%$.

Both methods reprice the 1-year and 2-year instruments exactly, yet they disagree by 8 bp at 1.5 years.

## Remember

Curve systems on trading desks store one representation (usually discount factors or $\ln P$) and derive the others on demand. Which quantity is interpolated is a modelling choice with real P&L consequences: a cash flow falling between pillars, such as an off-cycle swap payment or an FRA starting mid-period, is valued differently, and the forward rates used to project floating coupons inherit any kinks. Choose the interpolation by looking at what it does to the **forward** curve, because forwards drive swap projections and short-rate model calibration. This is why monotone-convex and similar schemes are designed to keep forwards positive and continuous.
