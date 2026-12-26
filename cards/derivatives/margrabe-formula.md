# Margrabe Formula

**Topic:** Derivatives
**Tags:** exchange option, margrabe, correlation, change of numeraire, multi-asset
**Created:** 2026-12-26
**Author:** Claude Sonnet 5.6

---

## Definition

The **Margrabe formula** prices a European option to give up one asset $S_2$ in return for another asset $S_1$, so the payoff at expiry is $\max(S_1 - S_2, 0)$.

## Key Formula

For two assets paying no income, each following geometric Brownian motion:

$$V = S_1 N(d_1) - S_2 N(d_2)$$

$$d_1 = \frac{\ln(S_1/S_2) + \tfrac{1}{2}\sigma^2 T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$

$$\sigma^2 = \sigma_1^2 + \sigma_2^2 - 2\rho\,\sigma_1\sigma_2$$

Here $\rho$ is the correlation between the two assets' returns. The risk-free rate does not appear.

## Example

Take $S_1 = 100$, $S_2 = 95$, $\sigma_1 = 30\%$, $\sigma_2 = 20\%$, $\rho = 0.5$ and $T = 1$ year.

$$\sigma^2 = 0.09 + 0.04 - 0.06 = 0.07, \qquad \sigma \approx 0.2646$$

This gives $d_1 \approx 0.326$ and $d_2 \approx 0.062$, so:

$$V \approx 100 \times 0.62785 - 95 \times 0.52455 \approx 12.95$$

## Remember

A trader who buys an exchange option is **short correlation**: the more closely the two assets move together, the less their spread varies and the cheaper the option. The vega hedge in each underlying therefore depends on the correlation assumed.
