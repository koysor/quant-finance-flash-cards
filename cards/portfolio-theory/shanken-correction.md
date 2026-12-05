# Shanken Correction

**Topic:** Portfolio Theory & Asset Pricing
**Tags:** shanken correction, fama-macbeth, errors in variables, standard errors, risk premia
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The Shanken correction (1992) widens the standard errors of Fama–MacBeth risk-premium estimates to account for the betas in the second-pass regression being **estimated** rather than known. Without it, the standard errors are too small and factors look more significant than they are.

## Key Formula

For a single factor with estimated premium $\hat\lambda$, factor variance $\sigma_f^2$ and $T$ periods:

$$\text{Var}_{\text{Shanken}}(\hat\lambda) = \left(1 + \frac{\hat\lambda^2}{\sigma_f^2}\right)\text{Var}_{\text{FM}}(\hat\lambda) + \frac{\sigma_f^2}{T}$$

- The multiplier $1 + (\hat\lambda/\sigma_f)^2$, one plus the factor's squared Sharpe ratio, corrects for errors in the estimated betas.
- The added term $\sigma_f^2/T$ accounts for the factor mean itself being estimated from a finite sample.

## Example

From a Fama–MacBeth test over $T = 60$ months: $\bar\gamma_1 = 0.40\%$ and $\text{SE}_{\text{FM}} = 0.323\%$. The market factor has a monthly standard deviation $\sigma_f = 4.5\%$.

$$\text{Multiplier} = 1 + \left(\frac{0.40}{4.5}\right)^2 = 1.008$$

$$\text{Var} = 1.008 \times 0.323^2 + \frac{4.5^2}{60} = 0.105 + 0.338 = 0.443 \;\Rightarrow\; \text{SE} = 0.666\%$$

The t-statistic falls from 1.24 to $0.40/0.666 = 0.60$. The standard error roughly doubles, almost entirely because of the $\sigma_f^2/T$ term.

## Remember

Each part of the correction matters in a different setting. The squared Sharpe multiplier is small for monthly equity factors but large for **non-traded** factors, such as consumption growth or macro surprises, whose implied risk premia are often big relative to their volatility. Those are exactly the studies where uncorrected Fama–MacBeth t-statistics have been most misleading. In factor-zoo research, where hundreds of candidate anomalies are tested, reporting Shanken-corrected (and multiple-testing-adjusted) t-statistics is now standard. A new factor that is significant only with uncorrected errors is unlikely to survive out of sample.
