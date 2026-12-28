# Dupire Formula in Total Variance

**Topic:** Volatility
**Tags:** dupire formula, total variance, local volatility, log-moneyness, volatility surface
**Created:** 2026-12-28
**Author:** Claude Sonnet 5.6

---

## Definition

Dupire's formula can be written directly in terms of the **total implied variance** $w(y, T) = \sigma_{\text{imp}}^2 T$, where $y = \ln(K/F_T)$ is log-moneyness. Local variance is then the growth of $w$ with expiry divided by a correction for the shape of the smile.

## Key Formula

$$\sigma_{\text{loc}}^2 = \frac{\partial_T w}{g(y, T)}$$

$$g = 1 - \frac{y}{w}\,\partial_y w + \frac{1}{4}\left(-\frac{1}{4} - \frac{1}{w} + \frac{y^2}{w^2}\right)(\partial_y w)^2 + \frac{1}{2}\,\partial_{yy} w$$

Here $\partial_T w$ is taken at fixed $y$, interest rates and dividends are deterministic, and $\sigma_{\text{loc}}$ is evaluated at $K = F_T e^{y}$. The formula requires $w > 0$ and $g > 0$.

## Example

At $y = -0.10$, $T = 0.5$ suppose $w = 0.025$, $\partial_T w = 0.045$, $\partial_y w = -0.06$ and $\partial_{yy} w = 0.40$.

- $-\dfrac{y}{w}\,\partial_y w = -0.2400$
- $\dfrac{1}{4}\left(-\dfrac14 - 40 + 16\right)(0.0036) = -0.0218$
- $\dfrac12\,\partial_{yy} w = 0.2000$

So $g = 1 - 0.2400 - 0.0218 + 0.2000 = 0.9382$ and

$$\sigma_{\text{loc}} = \sqrt{\frac{0.045}{0.9382}} = \sqrt{0.0480} = 21.9\%$$

The implied volatility at the same point is $\sqrt{0.025/0.5} = 22.4\%$.

## Remember

This is the form usually coded in a local volatility pipeline: it needs no discounting of option prices, and with a flat smile it collapses to $\sigma_{\text{loc}}^2 = \partial_T w$. The same $g$ is the butterfly arbitrage test, so a small or negative denominator warns that the fitted surface, rather than the market, is producing extreme local volatility.
