# Local Volatility Admissibility Test

**Topic:** Volatility
**Tags:** local volatility, admissibility, dupire formula, model validation, extrapolation
**Created:** 2026-12-28
**Author:** Claude Sonnet 5.6

---

## Definition

An **admissibility test** is a set of checks deciding which grid points of a fitted volatility surface give a trustworthy local volatility. Points that fail are excluded rather than reported.

## Key Formula

In total variance $w(y, T)$, Dupire's formula is $\sigma_{\text{loc}}^2 = \partial_T w / g$, where $g$ depends on the smile's slope and curvature. A typical test accepts a point only if

$$w > 0, \qquad \partial_T w > 0, \qquad g \ge g_{\min} > 0, \qquad y \in [y_{\text{low}}, y_{\text{high}}]$$

The threshold $g_{\min}$ and the liquid log-moneyness range $[y_{\text{low}}, y_{\text{high}}]$ are choices made by the modeller.

## Example

Take $g_{\min} = 0.1$ and test three points inside the liquid range, all with $w > 0$:

| Point | $\partial_T w$ | $g$ | $\partial_T w / g$ | Verdict |
|---|---|---|---|---|
| A | 0.040 | 0.90 | 0.044 | accept: $\sigma_{\text{loc}} = 21.1\%$ |
| B | $-0.005$ | 0.80 | $-0.006$ | reject: negative variance |
| C | 0.040 | 0.02 | 2.000 | reject: $\sigma_{\text{loc}} = 141\%$ from a tiny $g$ |

## Remember

A backward PDE pricer needs a volatility at every node, including those outside the accepted region, so the surface must be extrapolated. Holding the edge value flat is simple but invents the wings, and repricing or hedging errors there may reflect the extrapolation rather than the calibration. Record which values were extrapolated, and report results inside and outside the region separately.
