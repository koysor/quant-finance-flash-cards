# Yield Curve Calibration

**Topic:** Fixed Income
**Tags:** calibration, yield curve, short-rate model, forward rate, no-arbitrage, term structure
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Yield curve calibration chooses a term-structure model's time-dependent drift so that the model reproduces **every** market discount factor exactly, $P_{\text{model}}(0,T) = P_{\text{market}}(0,T)$ for all maturities $T$. Unlike fitting, which minimises residuals, calibration leaves no residual. It takes a smooth, differentiable forward curve as input, so the market curve must first be fitted or interpolated.

## Key Formula

The calibration condition, written with the instantaneous forward curve $f(0,t)$:

$$P_{\text{market}}(0,T) = \exp\!\left(-\int_0^T f(0,t)\,dt\right) = \mathbb{E}^{\mathbb{Q}}\!\left[\exp\!\left(-\int_0^T r_t\,dt\right)\right]$$

For a Hull–White short rate $dr_t = (\theta(t) - \alpha r_t)\,dt + \sigma\,dW_t$, solving this for every $T$ gives:

$$\theta(t) = \underbrace{\frac{\partial f(0,t)}{\partial t}}_{\text{curve slope}} + \underbrace{\alpha f(0,t)}_{\text{curve level}} + \underbrace{\frac{\sigma^2}{2\alpha}\left(1 - e^{-2\alpha t}\right)}_{\text{convexity}}$$

The drift depends on the **derivative** of the forward curve, so any kink or jump in $f(0,t)$ feeds straight into $\theta(t)$.

## Example

Take $\alpha = 0.1$ and $\sigma = 0.01$. Bootstrapped forwards are 3% out to 2 years and 4% beyond.

- **Piecewise-flat forwards:** $\partial f/\partial t = 0$ everywhere except at $t = 2$, where the 1% jump makes the slope infinite. $\theta(t)$ then has a spike at year 2 that cannot be simulated.
- **Smoothed forwards:** the curve rises linearly from 3% to 4% between years 1.5 and 2.5, a slope of $0.01$ per year.
  - At $t = 1$: $\theta = 0 + 0.1(0.03) + 0.0005(1 - e^{-0.2}) = 0.0031$.
  - At $t = 2$: $\theta = 0.01 + 0.1(0.035) + 0.0005(1 - e^{-0.4}) = 0.0137$.

Both curves reprice the same bonds, but only the smoothed one gives a usable drift.

## Remember

On a rates desk, calibration is what lets an exotic (a Bermudan swaption or a callable bond) be priced consistently with the swaps used to hedge it: the model cannot disagree with the vanilla curve, so any P&L comes from the optionality, not from a mispriced curve. How the curve is interpolated therefore matters a great deal. Jagged forwards produce a jagged $\theta(t)$, which shows up as noisy Greeks and unstable hedge ratios from day to day. This is why desks calibrate to a smoothly interpolated curve (monotone-convex or spline) rather than to raw piecewise-flat forwards.
