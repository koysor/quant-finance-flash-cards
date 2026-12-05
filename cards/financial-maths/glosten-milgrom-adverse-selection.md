# Glosten–Milgrom Adverse Selection

**Topic:** Financial Mathematics
**Tags:** adverse selection, glosten-milgrom, bid-ask spread, informed trading, microstructure, market making
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The Glosten–Milgrom model (1985) explains the bid-ask spread as protection against **informed traders**. A competitive market maker does not know the asset's true value, but some of the traders it faces do. It sets the ask equal to the expected value **given that someone buys**, and the bid equal to the expected value given that someone sells. The losses to informed traders are recovered from uninformed traders through the spread.

## Key Formula

The true value is $V_H$ or $V_L$ with equal probability. A fraction $\mu$ of traders are informed and trade in the direction of the true value. The rest buy or sell with probability $\tfrac12$ each.

By Bayes' theorem:

$$\Pr(V_H \mid \text{buy}) = \frac{1 + \mu}{2}, \qquad \text{Ask} = \mathbb{E}[V \mid \text{buy}] = \bar V + \mu\,\frac{V_H - V_L}{2}$$

$$\text{Bid} = \mathbb{E}[V \mid \text{sell}] = \bar V - \mu\,\frac{V_H - V_L}{2}, \qquad \text{Spread} = \mu\,(V_H - V_L)$$

The spread grows with the share of informed traders and with how uncertain the value is. After each trade the market maker updates its beliefs, so quotes move towards the true value.

## Example

The value is either 101 or 99, so $\bar V = 100$.

| Informed share $\mu$ | Bid | Ask | Spread |
|---|---|---|---|
| 0.2 | 99.80 | 100.20 | 0.40 |
| 0.5 | 99.50 | 100.50 | 1.00 |

With $\mu = 0.2$, buys arrive with probability $0.6$ when the value is high and $0.4$ when it is low, so $\Pr(V_H \mid \text{buy}) = 0.6$. Selling at 100.20, the market maker loses $0.80$ if the value is 101 and gains $1.20$ if it is 99:

$$0.6 \times (-0.80) + 0.4 \times 1.20 = 0$$

It breaks even on average, as competition requires: its losses to informed buyers are exactly paid for by uninformed ones.

## Remember

Adverse selection is why spreads widen before earnings announcements, around macro data releases and in thinly covered stocks: the informed share $\mu$ rises. It is also why market makers classify order flow as "toxic" or "benign". Retail orders are mostly uninformed, so wholesale market makers pay brokers for this order flow and still offer price improvement. Measures of flow toxicity such as VPIN estimate $\mu$ in real time, and quoting models like Avellaneda–Stoikov are extended with an adverse-selection term so that quotes back away when recent trades predict the next price move.
