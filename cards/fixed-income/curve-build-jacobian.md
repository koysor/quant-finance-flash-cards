# Curve Build Jacobian

**Topic:** Fixed Income
**Tags:** jacobian, curve construction, hedging, bucketed risk, dv01, par rate risk
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The curve build Jacobian is the matrix of sensitivities linking the market quotes used to build a yield curve to the curve's internal node values (zero rates or discount factors). Its inverse converts a portfolio's sensitivities to the curve nodes into sensitivities to the quoted instruments. Those can be hedged directly by trading the instruments.

## Key Formula

With node zero rates $\mathbf{z}$ and par quotes $\mathbf{q}$, the Jacobian is $J_{jk} = \partial q_j / \partial z_k$, found by repricing each instrument with each node bumped in turn. Then, by the chain rule:

$$\frac{\partial V}{\partial \mathbf{q}} = \left(\mathbf{J}^{-1}\right)^{\!\top} \frac{\partial V}{\partial \mathbf{z}}$$

An instrument trading at par is sensitive only to its own quote. So the hedge in instrument $j$, with DV01 per unit of notional $D_j$, is:

$$h_j = -\frac{\partial V / \partial q_j}{D_j}$$

## Example

Take a curve with 1-year and 2-year nodes, zero rates at 4% (continuous), $P(0,1) = 0.9608$ and $P(0,2) = 0.9231$. Bumping each node and repricing the 1-year and 2-year annual par swaps gives:

$$\mathbf{J} = \begin{pmatrix} 1.0408 & 0 \\ 0.0208 & 1.0200 \end{pmatrix}, \qquad \mathbf{J}^{-1} = \begin{pmatrix} 0.9608 & 0 \\ -0.0196 & 0.9804 \end{pmatrix}$$

A book has node risk $\partial V/\partial \mathbf{z} = (-£2{,}000,\; -£18{,}000)$ per bp. Its quote risk is:

- 1-year: $0.9608(-2{,}000) - 0.0196(-18{,}000) = -£1{,}568$ per bp
- 2-year: $0.9804(-18{,}000) = -£17{,}647$ per bp

A receive-fixed swap has a DV01 of £96 per £1m notional at 1 year and £188 per £1m at 2 years. The book is hedged by **paying fixed** on £16.3m of 1-year swaps and £93.7m of 2-year swaps.

## Remember

Traders cannot trade a zero rate; they trade the quoted deposits, futures and swaps. The Jacobian translates the model's internal risk into a list of executable trades. It is also why the same portfolio can show different bucketed risk on two systems: different curve nodes, interpolation or instrument sets give different Jacobians. In dual-curve and simultaneous builds the Jacobian comes free from the Newton–Raphson solve that built the curve. Desks keep it to convert risk quickly without rebuilding the curve, and to explain day-to-day P&L as quote changes multiplied by quote risk.
