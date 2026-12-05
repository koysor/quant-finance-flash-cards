# Carry and Roll-Down

**Topic:** Fixed Income
**Tags:** carry, roll-down, swap, yield curve, expected return, p&l explain
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Carry and roll-down make up the P&L a fixed-income position earns over a horizon if the yield curve does not move. **Carry** is the income earned minus the funding paid. **Roll-down** is the revaluation as the position ages and is priced off a shorter, usually lower, point on an unchanged curve.

## Key Formula

For a receive-fixed swap with notional $N$, fixed rate $K$ and maturity $T$, over a horizon $h$ during which the floating leg pays an average fixing $\bar r$:

$$\text{Carry} \approx N\,(K - \bar r)\,h$$

$$\text{Roll-down} \approx \bigl(K_T - K_{T-h}\bigr) \times \text{DV01}_{T-h}$$

where $K_T$ and $K_{T-h}$ are today's par swap rates at the two maturities, in basis points, and $\text{DV01}_{T-h}$ is the DV01 of the remaining swap.

The **break-even** rise in rates is the move that wipes out both:

$$\Delta y_{\text{break-even}} = \frac{\text{Carry} + \text{Roll-down}}{\text{DV01}_{T-h}}$$

## Example

Receive fixed on £100m for 5 years at 4.00%. The 4-year swap rate is 3.85%, the expected average SONIA fixing over the next year is 3.50%, and a 4-year swap has a DV01 of about £36,000 per bp. Over one year:

- Carry: $£100\text{m} \times (4.00\% - 3.50\%) \times 1 = £500{,}000$
- Roll-down: $15\text{ bp} \times £36{,}000 = £540{,}000$
- Total: $£1{,}040{,}000$ if the curve stays where it is
- Break-even: $1{,}040{,}000 / 36{,}000 \approx 29$ bp

The 5-year rate can rise by about 29 bp over the year before the position loses money.

## Remember

Carry and roll-down are what a rates trader expects to earn if nothing happens, so they are the first number checked in any relative-value trade. A steep curve offers high carry and roll-down for receiving fixed at the point where the curve is steepest, which is why curve-steepness trades cluster there. In daily P&L explain they are reported separately from P&L caused by quote moves. A desk that is making money only from carry while its quotes are not moving has a position that pays slowly and can lose quickly, and the break-even shows how much room it has. Carry trades in currencies and credit follow the same logic.
