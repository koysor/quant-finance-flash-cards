# Monotone-Convex Interpolation

**Topic:** Fixed Income
**Tags:** interpolation, forward rate, curve construction, hagan-west, yield curve
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Monotone-convex interpolation (Hagan and West, 2006) builds a continuous instantaneous forward curve from the discrete forwards between curve pillars. Within each interval it uses a quadratic chosen so that the curve's **average** over the interval equals the discrete forward, so every input discount factor is still repriced exactly. Where a plain quadratic would overshoot, it is modified to keep the forwards monotone and positive.

## Key Formula

Let $f_i$ be the discrete forward on $[\tau_{i-1}, \tau_i]$, set by the discount factors. First, set the forward at each pillar to a weighted average of the neighbouring discrete forwards:

$$f(\tau_i) = \frac{\tau_i - \tau_{i-1}}{\tau_{i+1} - \tau_{i-1}}\,f_{i+1} + \frac{\tau_{i+1} - \tau_i}{\tau_{i+1} - \tau_{i-1}}\,f_i$$

Then, with $x = (t - \tau_{i-1})/(\tau_i - \tau_{i-1}) \in [0,1]$, $g_0 = f(\tau_{i-1}) - f_i$ and $g_1 = f(\tau_i) - f_i$:

$$f(t) = f_i + g_0\,(1 - 4x + 3x^2) + g_1\,(-2x + 3x^2)$$

The correction term integrates to zero over $[0,1]$, so $\int f\,dt$, and therefore $P(0,\tau_i)$, is unchanged. The forward also equals $f(\tau_{i-1})$ at $x=0$ and $f(\tau_i)$ at $x=1$, so the curve is continuous across pillars.

## Example

Discrete forwards: 4.0% on $[0,1]$, 5.0% on $[1,2]$ and 5.4% on $[2,3]$. With equal spacing, the pillar forwards are $f(1) = 4.5\%$ and $f(2) = 5.2\%$.

On $[1,2]$: $g_0 = -0.5\%$ and $g_1 = +0.2\%$. At the midpoint $x = 0.5$:

$$f(1.5) = 5.0\% + (-0.5\%)(-0.25) + (0.2\%)(-0.25) = 5.075\%$$

The forward rises smoothly from 4.5% to 5.2% instead of jumping from 4% to 5% at year 1, as flat forwards would. Its average over the year is still exactly 5%, so $P(0,2)$ is unchanged.

## Remember

Monotone-convex is the default interpolator on many rates desks because it fixes the two common failures in practice. Linear interpolation in zero rates gives sawtooth forwards, which distort the projected floating coupons of a swap. Cubic splines can overshoot and produce negative or oscillating forwards around a steep section of the curve. Monotone-convex is also **local**: bumping one pillar moves the forwards only in nearby intervals. That keeps bucketed DV01 hedges clean, since a 2-year quote change does not leak risk into the 30-year bucket.
