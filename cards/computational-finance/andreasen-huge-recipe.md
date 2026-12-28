# Andreasen-Huge Recipe

**Topic:** Computational Finance
**Tags:** local volatility, dupire formula, calibration, arbitrage-free, implicit scheme, finite differences
**Created:** 2026-07-07
**Author:** Claude Sonnet 5

---

## Definition

The **Andreasen-Huge recipe** (2011) builds an arbitrage-free call price surface by solving Dupire's forward equation with **one fully implicit finite-difference step** from each quoted expiry to the next. A volatility function for each step is calibrated so that the step reproduces the quoted option prices, and local volatility comes out of the same fit.

## Key Formula

With zero rates and dividends, the step from expiry $T_i$ to $T_{i+1}$ solves

$$\left[1 - \tfrac{1}{2}\,\Delta T\,\nu_i(K)^2\,\partial_{KK}\right] C(K, T_{i+1}) = C(K, T_i), \qquad \Delta T = T_{i+1} - T_i$$

where $\nu_i(K)$ is an absolute volatility in price units (local volatility times strike) and $\partial_{KK}$ is replaced by a second difference. On an unevenly spaced grid, with $h_- = K_j - K_{j-1}$ and $h_+ = K_{j+1} - K_j$:

$$\partial_{KK} C \approx \frac{2}{h_- + h_+}\left(\frac{C_{j+1} - C_j}{h_+} - \frac{C_j - C_{j-1}}{h_-}\right)$$

## Example

The share price is £100, strikes are £80 to £120 in steps of £10, $\Delta T = 1$ year and $\nu = 20$ at every strike. Start from the payoff at $T_0 = 0$: $C = (20, 10, 0, 0, 0)$, and hold the end values at 20 and 0.

Here $\alpha = \tfrac{1}{2}\Delta T\,\nu^2 / h^2 = \tfrac{1}{2}\times 1 \times 400 / 100 = 2$, so each interior strike satisfies

$$-2C_{j-1} + 5C_j - 2C_{j+1} = C_j^{\text{old}}$$

Solving the three equations gives $C_{90} = 12.35$, $C_{100} = 5.88$ and $C_{110} = 2.35$. The new prices are decreasing and convex in strike, so there is no butterfly or call spread arbitrage, and each is at least its old value, so there is no calendar arbitrage. A grid this coarse is for illustration only.

## Remember

An implicit step preserves the shape conditions that rule out arbitrage for **any** positive $\nu$ and any step size, so calibration can concentrate on matching quotes without a separate repair stage. It solves only a tridiagonal system per step, which makes it fast enough to recalibrate a surface repeatedly. Do not confuse it with simply differencing interpolated call prices in Dupire's formula, which carries no such guarantee.
