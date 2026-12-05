# Avellaneda–Stoikov Market Making

**Topic:** Financial Mathematics
**Tags:** market making, inventory risk, bid-ask spread, optimal quoting, microstructure, hjb
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The Avellaneda–Stoikov model (2008) gives a market maker's optimal bid and ask quotes when holding inventory is risky. The mid-price follows Brownian motion, and orders fill at random with a probability that falls the further a quote sits from the mid. Solving the market maker's Hamilton–Jacobi–Bellman equation gives a **reservation price** that shifts with inventory, and an optimal spread around it.

## Key Formula

With mid-price $s$, inventory $q$, risk aversion $\gamma$, volatility $\sigma$, time remaining $T - t$, and order arrivals of intensity $\lambda(\delta) = A e^{-k\delta}$ at distance $\delta$ from the mid:

**Reservation price** (the market maker's indifference price):

$$r = s - q\,\gamma\,\sigma^2\,(T - t)$$

**Optimal total spread**, quoted symmetrically around $r$:

$$\delta^a + \delta^b = \gamma\,\sigma^2\,(T - t) + \frac{2}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right)$$

The first term is compensation for inventory risk. The second is the profit-maximising mark-up, given how quickly fills fall away with distance.

## Example

Take $s = 100$, $\sigma = 2$ (price units per $\sqrt{\text{day}}$), $\gamma = 0.1$, $k = 1.5$ and $T - t = 1$ day.

Spread: $0.1 \times 4 \times 1 + 20 \ln(1.0667) = 0.40 + 1.29 = 1.69$

| Inventory $q$ | Reservation price | Bid | Ask |
|---|---|---|---|
| 0 | 100.00 | 99.155 | 100.845 |
| +5 (long) | $100 - 5(0.1)(4)(1) = 98.00$ | 97.155 | 98.845 |

When long 5 units, the market maker shifts both quotes down by 2.00, so it is more likely to sell and less likely to buy, pushing inventory back towards zero.

## Remember

The model's main insight is that a market maker should **skew** quotes, not just widen them, to manage inventory. The quotes lean away from the side where inventory has built up, and the lean grows with volatility, risk aversion and time remaining. It is the starting point for most algorithmic market-making systems, including many open-source crypto market-making bots. Practical extensions add hard inventory limits (Guéant, Lehalle and Fernandez-Tapia), adverse selection from informed order flow, and fill intensities estimated from order-book data. Calibrating $k$ and $A$ from observed fill rates is the main empirical task.
