# Settled-to-Market vs Collateralised-to-Market

**Topic:** Fixed Income
**Tags:** settled-to-market, collateralised-to-market, variation margin, clearing, price alignment interest
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

These are two legal treatments of the daily variation margin on a cleared derivative. Under **collateralised-to-market (CTM)**, margin is collateral posted against an open trade, so the trade keeps its mark-to-market value and the margin is a separate asset or liability. Under **settled-to-market (STM)**, margin is a final settlement of the day's gain or loss, so the trade's value resets to zero each day.

## Key Formula

At the end of day $t$, with mark-to-market value $V_t$ and cumulative margin $C_t = V_t$:

| | Trade value carried | Margin balance | Interest on margin |
|---|---|---|---|
| CTM | $V_t$ | $C_t$ held as collateral | Price alignment interest |
| STM | $0$ (reset daily) | none; margin is settled | Price alignment amount |

The interest leg is the same under both treatments:

$$\text{PAI}_t = \text{PAA}_t = C_{t-1}\,r_{\text{on}}\,\Delta t$$

The cash flows, and hence the P&L, are identical. Only the classification differs.

## Example

A bank is receiving fixed on a cleared USD swap now worth +\$20m. It has received \$20m of variation margin.

- **CTM:** the balance sheet shows a \$20m derivative asset and a \$20m liability to return the collateral. Gross derivative assets are \$20m.
- **STM:** the \$20m is income already settled. The swap is carried at roughly \$0, and gross derivative assets fall by \$20m.

Both report the same P&L, and both pay the same \$20m $\times$ $r_{\text{on}}$ $\times \Delta t$ of interest each day.

## Remember

The cash flows are identical, but the capital treatment is not. Measures based on gross derivative values, such as the leverage-ratio exposure and the replacement cost in SA-CCR, can be much lower under STM, because the trade's value is extinguished each day instead of being offset by collateral. From around 2017 the major clearing houses began offering STM treatment for cleared swaps, and many banks moved to it to free up balance-sheet capacity. For pricing, nothing changes: an STM swap is still discounted on the overnight curve, because the price alignment amount reproduces exactly the interest that collateral would have earned.
