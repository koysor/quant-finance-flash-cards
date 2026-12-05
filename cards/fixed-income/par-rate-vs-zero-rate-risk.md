# Par-Rate Risk vs Zero-Rate Risk

**Topic:** Fixed Income
**Tags:** par rate risk, zero rate risk, bucketed dv01, jacobian, hedging, risk reporting
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Bucketed DV01 can be reported in two ways. **Zero-rate risk** bumps each node of the zero curve by 1 bp and holds the other nodes fixed. **Par-rate risk** bumps each quoted par instrument by 1 bp, rebuilds the curve and holds the other quotes fixed. They describe the same portfolio but spread its risk differently across the buckets, because moving one par rate moves several zero rates.

## Key Formula

The two are linked by the curve build Jacobian $J_{jk} = \partial q_j / \partial z_k$:

$$\frac{\partial V}{\partial \mathbf{q}} = \left(\mathbf{J}^{-1}\right)^{\!\top} \frac{\partial V}{\partial \mathbf{z}}$$

For a portfolio of par instruments, the par-rate risk sits only in each instrument's own bucket. Its zero-rate risk, however, appears at every node up to the instrument's maturity, because the instrument's coupons are discounted at the earlier nodes.

## Example

A £100m receive-fixed 2-year annual par swap at $K = 4.082\%$, with zero rates of 4% (continuous), $P(0,1) = 0.9608$ and $P(0,2) = 0.9231$:

**Zero-rate risk** (per bp):

- 1-year: $-£100\text{m} \times 0.04082 \times 0.9608 \times 0.0001 = -£392$
- 2-year: $-£100\text{m} \times 2 \times 0.9231 \times 1.04082 \times 0.0001 = -£19{,}215$

**Par-rate risk**, using $\mathbf{J}^{-1}$ from the 2×2 curve:

- 1-year: $0.9608(-392) - 0.0196(-19{,}215) = £0$
- 2-year: $0.9804(-19{,}215) = -£18{,}838$

The zero-rate report shows £392 of 1-year risk, while the par-rate report shows none. The swap is hedged by one opposite 2-year swap, as the par-rate view says.

## Remember

Par-rate risk is the view traders hedge with, because each bucket corresponds to an instrument they can trade: offset each bucket with that instrument and the book is flat. Zero-rate risk is the view of the model and of many regulatory and VaR systems. It is easier to compute and its scenarios are easier to interpret, but its buckets do not map one-to-one onto hedges. When the two systems disagree on a desk's risk, the gap is usually not an error. It comes from the Jacobian, and therefore from the curve's choice of instruments, pillars and interpolation.
