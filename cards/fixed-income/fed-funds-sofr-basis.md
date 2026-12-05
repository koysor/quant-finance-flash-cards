# Fed Funds–SOFR Basis

**Topic:** Fixed Income
**Tags:** fed funds, sofr, basis swap, overnight rates, repo, basis risk
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The Fed Funds–SOFR basis is the spread between the two main USD overnight rates. The effective federal funds rate (EFFR) is an **unsecured** overnight interbank rate. SOFR is a **secured** rate from overnight repo backed by US Treasuries. The basis is traded and hedged with basis swaps that exchange compounded EFFR for compounded SOFR plus a spread.

## Key Formula

The basis at maturity $T$ is the gap between the two OIS par rates:

$$b(T) = K^{\text{FF}}(T) - K^{\text{SOFR}}(T)$$

Value to the receiver of the EFFR leg of a basis swap paying SOFR plus a spread $s$, with OIS discount factors $P(0,t_i)$:

$$V = N \sum_{i=1}^{n} \delta_i\,P(0,t_i)\,\bigl(F_i^{\text{FF}} - F_i^{\text{SOFR}} - s\bigr)$$

A position with discount DV01 $D$ to one curve, hedged only with instruments on the other curve, has an unhedged P&L of $D \times \Delta b$ when the basis moves by $\Delta b$ basis points.

## Example

Before the October 2020 switch, a dealer's cleared USD book had a discount DV01 of \$250,000 per bp to the Fed Funds curve, hedged with Fed Funds OIS. After the switch, the book was discounted on SOFR but still hedged on Fed Funds. A 2 bp widening in the basis would then cost

$$\$250{,}000 \times 2 = \$500{,}000$$

To prevent this, the clearing houses allocated each member Fed Funds/SOFR basis swaps that reversed the change in risk.

## Remember

The basis has no fixed sign, because the two rates reflect different markets. SOFR follows repo funding conditions and Treasury supply. EFFR follows unsecured lending, largely by Federal Home Loan Banks with spare cash. On 17 September 2019 a squeeze in repo funding drove SOFR to 5.25% while EFFR stayed close to 2.30%, a basis of nearly 300 bp in a single day. In periods of plentiful reserves SOFR has instead sat a few bp **below** EFFR. Any book that discounts on one rate and hedges with the other carries this basis risk, which is why the USD discounting switch needed basis swaps as well as cash compensation.
