# Black-Scholes via Itô's Lemma

**Topic:** Derivatives
**Tags:** black-scholes, itô's lemma, delta hedging, no-arbitrage, pde
**Created:** 2026-12-29
**Author:** Claude Sonnet 5.6

---

## Definition

**Itô's lemma** is the step that turns a model for the share price into the Black-Scholes equation: it shows how the option value $V(S,t)$ moves when $S$ moves, so that the random part can be hedged away. It assumes a non-dividend-paying share, constant $r$ and $\sigma$, continuous trading and no transaction costs.

## Key Formula

With $dS = \mu S\,dt + \sigma S\,dW$, Itô's lemma gives:

$$dV = \left(\frac{\partial V}{\partial t} + \mu S\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2 S^2\frac{\partial^2 V}{\partial S^2}\right)dt + \sigma S\frac{\partial V}{\partial S}\,dW$$

Buy the option and short $\Delta = \frac{\partial V}{\partial S}$ shares, giving $\Pi = V - \Delta S$. Holding $\Delta$ fixed over the instant $dt$:

$$d\Pi = dV - \Delta\,dS = \left(\frac{\partial V}{\partial t} + \frac{1}{2}\sigma^2 S^2\frac{\partial^2 V}{\partial S^2}\right)dt$$

Both $dW$ and $\mu$ cancel. A riskless portfolio must earn $d\Pi = r\Pi\,dt$, so:

$$\frac{\partial V}{\partial t} + rS\frac{\partial V}{\partial S} + \frac{1}{2}\sigma^2 S^2\frac{\partial^2 V}{\partial S^2} - rV = 0$$

## Example

A call has $S = K = 100$, $r = 0.05$, $\sigma = 0.2$, $\mu = 0.10$ and one year to expiry. Then $V = 10.45$, $\Delta = 0.6368$, $\frac{\partial V}{\partial t} = -6.41$ and $\frac{\partial^2 V}{\partial S^2} = 0.01876$.

- Itô's lemma: the drift of $V$ is $-6.41 + 6.37 + 3.75 = 3.71$ and the coefficient of $dW$ is $20 \times 0.6368 = 12.74$.
- Hedged portfolio: the drift is $-6.41 + 3.75 = -2.66$, with no $dW$ term.
- Riskless return: $r\Pi = 0.05 \times (10.45 - 63.68) = -2.66$.

The last two agree, as the equation requires.

## Remember

A trader who sells this call buys about 0.64 shares to hedge it, and must keep adjusting that holding as $\Delta$ changes. The $\frac{1}{2}\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2}$ term from Itô's lemma is the profit or cost from curvature that the hedge leaves behind. At the volatility used to price, it nets to zero against time decay and the cost of financing the position. If realised volatility differs, they no longer net to zero and the hedged book makes or loses money.
