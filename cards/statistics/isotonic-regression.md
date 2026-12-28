# Isotonic Regression

**Topic:** Statistics
**Tags:** isotonic regression, pool adjacent violators, least squares, monotonicity, arbitrage repair
**Created:** 2026-12-28
**Author:** Claude Sonnet 5.6

---

## Definition

**Isotonic regression** finds the non-decreasing sequence closest, in weighted least squares, to a set of data. The **pool adjacent violators algorithm** (PAVA) solves it exactly by repeatedly replacing neighbouring values that are out of order with their weighted average.

## Key Formula

$$\min_{\hat z_1 \le \hat z_2 \le \dots \le \hat z_n} \sum_{i=1}^{n} \omega_i\,(\hat z_i - z_i)^2, \qquad \omega_i > 0$$

When $z_i > z_{i+1}$, pool the pair:

$$\hat z_i = \hat z_{i+1} = \frac{\omega_i z_i + \omega_{i+1} z_{i+1}}{\omega_i + \omega_{i+1}}$$

The pooled block then has weight $\omega_i + \omega_{i+1}$; continue until no neighbouring blocks are out of order.

## Example

Call prices at strikes 90, 100, 110, 120, 130 are 15, 8, 5, 0.5 and 0. With no arbitrage, the slopes between strikes must be non-decreasing, but they are

$$-0.70, \quad -0.30, \quad -0.45, \quad -0.05$$

The middle pair is out of order, so with equal weights it is pooled to $-0.375$. Rebuilding the prices from the first one gives 15, 8, **4.25**, 0.5 and 0: a single price moves and the butterfly arbitrage disappears.

A running maximum would give slopes $-0.70, -0.30, -0.30, -0.05$, with a squared error of 0.0225 against PAVA's 0.01125.

## Remember

On a volatility surface, PAVA applied to call price slopes repairs butterfly arbitrage while changing the slopes as little as possible, which matters because Dupire's formula differentiates the result. It minimises the error in the slopes, not the prices, and does not promise that each repaired price stays inside its bid-ask spread, so check that afterwards. A pooled stretch is a straight line with $\partial_{KK}C = 0$, where Dupire's formula breaks down, so those points must be smoothed or excluded. Calendar arbitrage is a separate condition across expiries and needs its own repair.
