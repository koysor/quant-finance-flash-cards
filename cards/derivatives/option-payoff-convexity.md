# Option Payoff Convexity

**Topic:** Derivatives
**Tags:** convexity, option payoff, gamma, positive gamma, theta-gamma tradeoff, jensen
**Created:** 2026-06-15
**Author:** Claude Sonnet 4.6

---

## Definition

The expiry payoff of a long vanilla call or put is a **convex** function of the underlying: the payoff curve bends upward. This means that at expiry a move in either direction gains at least as much as delta predicts, and before expiry (holding time fixed) strictly more — the mathematical origin of **positive gamma** for long vanilla options.

## Key Formula

The kink at strike $K$ makes the payoff non-smooth; in the distributional sense:

$$\frac{d^2}{dS_T^2}\max(S_T - K,\, 0) = \delta(S_T - K) \geq 0$$

Prior to expiry this smooths to a finite positive gamma:

$$\Gamma = \frac{\partial^2 V}{\partial S^2} = \frac{N'(d_1)}{S\,\sigma\sqrt{T}} > 0$$

By Jensen's inequality, convexity means a call is worth at least its discounted forward intrinsic value:

$$V = e^{-rT}E^Q[\max(S_T - K,\,0)] \geq e^{-rT}\max(E^Q[S_T] - K,\,0)$$

On a non-dividend-paying share the right-hand side is $\max(S - Ke^{-rT},\,0)$, so with $r \geq 0$ and $\sigma > 0$ a call is worth more than its intrinsic value $\max(S - K,\,0)$. The same need not hold for a put.

## Example

Spot $S = 100$, strike $K = 100$, $\sigma = 20\%$, $T = 1$ yr, $r = 0$, giving $\Delta \approx 0.54$ and $\Gamma \approx 0.020$. If the spot moves to $S = 110$ (+10):

- Delta predicts: $+10 \times 0.54 = \$5.40$
- Gamma correction: $+\tfrac{1}{2} \times 0.01985 \times 100 = +\$0.99$
- Total P&L $\approx \$6.39$ — more than delta alone predicts

The extra \$0.99 is **gamma profit**, the reward for holding a convex payoff.

## Remember

Positive gamma is not free: the option buyer pays **theta** (time decay) to the seller in return for this convexity. In the Black–Scholes world, time decay and convexity offset each other apart from the cost of financing the delta-hedged position, giving the theta-gamma identity on a non-dividend-paying share: $\Theta + \tfrac{1}{2}\sigma^2 S^2 \Gamma = r(V - \Delta S)$. In practice, traders buy gamma when they expect realised volatility to exceed the implied volatility embedded in the option price, and sell gamma otherwise — making option payoff convexity the central concept behind volatility trading.
