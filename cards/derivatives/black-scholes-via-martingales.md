# Black-Scholes via Martingales

**Topic:** Derivatives
**Tags:** black-scholes, martingale, risk-neutral pricing, girsanov, discounting
**Created:** 2026-12-29
**Author:** Claude Sonnet 5.6

---

## Definition

Under the risk-neutral measure $\mathbb{Q}$, the discounted value $e^{-rt}V(S_t,t)$ of a replicable option on a non-dividend-paying share is a **martingale**: its expected future value equals its value today. This one condition gives both the Black-Scholes equation and the Black-Scholes formula, with $r$ and $\sigma$ constant.

## Key Formula

Under $\mathbb{Q}$, $dS = rS\,dt + \sigma S\,dW^{\mathbb{Q}}$. Itô's lemma gives:

$$d\left(e^{-rt}V\right) = e^{-rt}\left(\frac{\partial V}{\partial t} + rS\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2 S^2\frac{\partial^2 V}{\partial S^2} - rV\right)dt + e^{-rt}\sigma S\frac{\partial V}{\partial S}\,dW^{\mathbb{Q}}$$

A martingale has no drift, so the bracket is zero: the **Black-Scholes equation**. The same property, applied between today and expiry $T$, gives the price of a call with strike $K$ as an expectation:

$$V_0 = e^{-rT}\,\mathbb{E}^{\mathbb{Q}}\!\left[\max(S_T - K, 0)\right] = S_0 N(d_1) - Ke^{-rT}N(d_2)$$

where $N$ is the standard normal cumulative distribution function and

$$d_1 = \frac{\ln(S_0/K) + (r + \frac{1}{2}\sigma^2)T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$

## Example

Take $S_0 = K = 100$, $r = 0.05$, $\sigma = 0.2$ and $T = 1$, so $d_1 = 0.35$ and $d_2 = 0.15$.

- $\mathbb{Q}(S_T > K) = N(0.15) = 0.5596$
- Value of receiving the share if $S_T > K$: $100 \times N(0.35) = 63.68$
- Value of paying the strike if $S_T > K$: $100e^{-0.05} \times 0.5596 = 53.23$

So $V_0 = 63.68 - 53.23 = £10.45$. The share itself passes the same test: $\mathbb{E}^{\mathbb{Q}}[e^{-rT}S_T] = 100 = S_0$.

## Remember

This is why a quant desk can price by Monte Carlo: simulate the share with drift $r$, not its real-world expected return, then average the discounted payoffs. For a vanilla call the average converges to the Black-Scholes value of £10.45, and the same method extends to payoffs that have no closed formula. Checking that the simulated discounted share price averages to $S_0$ is a quick test of the code.
