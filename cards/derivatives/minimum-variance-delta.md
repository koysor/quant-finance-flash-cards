# Minimum-Variance Delta

**Topic:** Derivatives
**Tags:** delta hedging, minimum variance delta, smile dynamics, vega, hedging effectiveness, sticky delta
**Created:** 2026-07-07
**Author:** Claude Sonnet 5

---

## Definition

The **minimum-variance delta (MVD)**, $\delta_{MV}$, is the hedge ratio that minimises the variance of a delta-hedged option position's daily P&L, rather than assuming a purely mechanical Black-Scholes sensitivity. It corrects $\delta_{BS}$ for the empirical fact that when the underlying moves, implied volatility tends to move with it (a negative spot–vol correlation for equity indices), so the option's true sensitivity to spot differs from the constant-volatility textbook delta.

## Key Formula

Hull and White's (2017) regression-based estimator, fitted across the range of deltas using a rolling window of past daily hedging errors:

$$\Delta f - \delta_{BS}\,\Delta S = \frac{\mathcal{V}_{BS}}{S\sqrt{\tau}}\left(a + b\,\delta_{BS} + c\,\delta_{BS}^2\right)\Delta S + \varepsilon$$

giving

$$\delta_{MV} = \delta_{BS} + \frac{\mathcal{V}_{BS}}{S\sqrt{\tau}}\left(a + b\,\delta_{BS} + c\,\delta_{BS}^2\right)$$

A surface-based alternative needs an assumed smile dynamic:

$$\delta = \delta_{BS} + \mathcal{V}_{BS}\,\frac{\partial \sigma_{\text{imp}}}{\partial S}$$

Near the money, local volatility dynamics give approximately $\partial\sigma_{\text{imp}}/\partial S \approx \partial\sigma_{\text{imp}}/\partial K$, which is negative for an equity index skew, so the delta falls below $\delta_{BS}$. Sticky-delta dynamics give the opposite sign.

Here $\Delta f$ is the daily change in option price, $\mathcal{V}_{BS}$ is Black-Scholes vega (per 1.00 of volatility), $S$ is spot, $\tau$ is time to expiry, and $a, b, c$ are regression coefficients re-estimated on a rolling window.

## Example

An SPX call has $\delta_{BS} = 0.50$, vega $\mathcal{V}_{BS} = 1{,}270$, spot $S = 4{,}500$ and $\tau = 0.5$ years. Suppose the fitted coefficients are $a = -0.05$, $b = 0.10$ and $c = -0.02$.

$$a + b(0.50) + c(0.50)^2 = -0.05 + 0.05 - 0.005 = -0.005$$

$$\delta_{MV} = 0.50 + \frac{1{,}270}{4{,}500\sqrt{0.5}}\times(-0.005) = 0.50 - 0.0020 = 0.498$$

The desk holds slightly less of the index than Black-Scholes suggests.

## Remember

For equity indices, implied volatility tends to rise when the index falls, so a call loses less than $\delta_{BS}$ predicts and the variance-minimising hedge is usually smaller than $\delta_{BS}$. Its effectiveness is measured by the **Gain statistic**, the proportional reduction in the sum of squared hedging errors compared with Black-Scholes. The improvement varies with delta and maturity and need not hold in every sample, so report Gain by bucket as well as in aggregate, and test it out of sample.
