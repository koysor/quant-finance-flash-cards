# Fama–MacBeth Regression

**Topic:** Portfolio Theory & Asset Pricing
**Tags:** fama-macbeth, cross-sectional regression, risk premia, factor models, asset pricing tests
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Fama–MacBeth regression (1973) is a two-pass method for estimating whether a factor carries a risk premium. It first estimates each asset's exposure (beta) to the factor. It then runs a separate cross-sectional regression of returns on those betas **in every period**, and uses the time series of slope estimates to measure the premium and its standard error.

## Key Formula

**Pass 1** (time series, one regression per asset $i$) estimates the betas:

$$r_{i,t} = a_i + \beta_i\,f_t + \varepsilon_{i,t}$$

**Pass 2** (cross-section, one regression per period $t$):

$$r_{i,t} = \gamma_{0,t} + \gamma_{1,t}\,\hat\beta_i + u_{i,t}$$

**Estimate and test** using the $T$ slope estimates:

$$\bar\gamma_1 = \frac{1}{T}\sum_{t=1}^{T}\hat\gamma_{1,t}, \qquad \text{SE}(\bar\gamma_1) = \frac{s(\hat\gamma_{1,t})}{\sqrt{T}}, \qquad t = \frac{\bar\gamma_1}{\text{SE}(\bar\gamma_1)}$$

If the factor is priced, $\bar\gamma_1$ is significantly positive. If the model is complete, the intercept $\bar\gamma_0$ equals the risk-free rate.

## Example

Market betas are estimated for 25 portfolios. Over 60 months the cross-sectional slopes $\hat\gamma_{1,t}$ have mean 0.40% and standard deviation 2.5% per month.

$$\text{SE} = \frac{2.5\%}{\sqrt{60}} = 0.323\%, \qquad t = \frac{0.40}{0.323} = 1.24$$

With $t < 2$, the market-beta premium is not significantly different from zero over this sample. This echoes the long-standing finding that the security market line is flatter than CAPM predicts.

## Remember

Fama–MacBeth is the standard tool for testing whether a factor or characteristic earns a premium across assets, such as value, momentum or a new anomaly. Its key advantage is that the period-by-period slopes automatically handle residuals that are correlated **across** assets on the same day, which would make a pooled regression's standard errors far too small. It has two known weaknesses. Betas from pass 1 are estimated with error, which biases slopes towards zero, so tests use diversified portfolios and the Shanken correction. Slopes that are autocorrelated over time need Newey–West standard errors.
