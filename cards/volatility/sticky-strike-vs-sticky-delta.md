# Sticky-Strike vs Sticky-Delta

**Topic:** Volatility
**Tags:** smile dynamics, sticky strike, sticky delta, local volatility, hedging, moneyness
**Created:** 2026-07-07
**Author:** Claude Sonnet 5

---

## Definition

Sticky-strike and sticky-delta are two competing rules of thumb for how the implied volatility smile behaves when the underlying spot price moves. **Sticky-strike** assumes each fixed strike keeps its implied volatility unchanged; **sticky-delta** (sticky-moneyness) assumes the smile shifts with spot so that implied volatility stays constant at a fixed level of moneyness. Which rule holds determines the correct delta to use for hedging, since it governs how much the option's implied volatility — and hence its price — is expected to change as spot moves.

## Key Formula

Under **sticky-strike**, implied volatility at a fixed strike is unchanged by a spot move:

$$\frac{\partial \sigma_{\text{imp}}(K)}{\partial S} = 0 \quad \Rightarrow \quad \delta = \delta_{BS}$$

Under **sticky-delta**, implied volatility is constant at fixed moneyness $y = \ln(K/F)$, so as spot (and hence forward $F$) moves, the smile slides with it:

$$\frac{\partial \sigma_{\text{imp}}}{\partial S}\bigg|_{\text{sticky-delta}} \approx -\frac{K}{S}\frac{\partial \sigma_{\text{imp}}}{\partial K}$$

The corrected ("smile-adjusted") delta under sticky-delta dynamics is:

$$\delta_{\text{smile}} = \delta_{BS} + \mathcal{V}_{BS}\,\frac{\partial \sigma_{\text{imp}}}{\partial S}$$

where $\mathcal{V}_{BS}$ is Black-Scholes vega. With a downward-sloping skew this puts the delta of a call **above** $\delta_{BS}$. Local volatility behaves as a third regime: implied volatility at a fixed strike falls as spot rises, which puts the delta **below** $\delta_{BS}$.

## Example

SPX trades at $S = 4{,}500$. A 1-month call struck at $K = 4{,}550$ has implied vol 18%, and the smile slope is $\partial\sigma_{\text{imp}}/\partial K = -0.00008$ per point of strike (a typical downward-sloping equity skew).

If spot falls 50 points to $S = 4{,}450$: under **sticky-strike**, the $K=4{,}550$ option's implied volatility stays at 18%. Under **sticky-delta**, the whole smile shifts down with spot, so the option, now further out-of-the-money, takes the volatility that used to sit at a strike about 51 points **higher**:

$$\Delta\sigma_{\text{imp}} \approx -\frac{4{,}550}{4{,}500}\times(-0.00008)\times(-50) \approx -0.004$$

giving about $17.6\%$. Vega multiplied by this change is the extra price move that $\delta_{BS}$ alone does not capture.

## Remember

The choice of smile dynamic changes the hedge even when two desks agree on today's prices. For a call on an equity index with a downward skew, sticky-delta gives a delta above $\delta_{BS}$, sticky-strike gives $\delta_{BS}$ and local volatility gives a delta below it. Empirical studies such as Hull and White (2017) find that the minimum-variance delta of equity index calls is usually **below** $\delta_{BS}$, because implied volatility tends to rise when the index falls. A sticky-delta correction therefore moves the hedge in the opposite direction from the data, so check the sign of any smile adjustment before trading on it.
