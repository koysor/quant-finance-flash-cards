# Price Alignment Interest (PAI)

**Topic:** Fixed Income
**Tags:** price alignment interest, variation margin, clearing, ois discounting, collateral
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Price alignment interest (PAI) is the daily interest a clearing house charges on cumulative variation margin. The member that has **received** variation margin pays interest on it at the overnight rate, and the member that **posted** it receives that interest. Without PAI, a cleared swap would be worth a different amount from an identical bilateral swap collateralised with interest-bearing cash.

## Key Formula

With cumulative variation margin $\text{VM}_{t-1}$ held by a member at the end of the previous day, overnight rate $r_{\text{on}}$ and accrual fraction $\Delta t$:

$$\text{PAI}_t = \text{VM}_{t-1} \times r_{\text{on}} \times \Delta t$$

paid by the holder of the margin to the poster.

The PAI rate and the discounting rate are the **same** overnight rate. Collateral that earns $r_{\text{on}}$ makes the trade's cash flows effectively funded at $r_{\text{on}}$, so they are discounted at

$$P(0,t) = \exp\!\left(-\int_0^t r_{\text{on}}(u)\,du\right)$$

## Example

A member is receiving fixed on a cleared sterling swap that has risen in value. It has received £50m of cumulative variation margin, and SONIA is 4.50% (ACT/365).

$$\text{PAI} = £50\text{m} \times 0.045 \times \tfrac{1}{365} = £6{,}164 \text{ per day}$$

Over a year this is roughly £2.25m, paid to the counterparties that posted the margin. It exactly offsets the interest the member earns by investing the margin cash overnight, so holding the margin creates no extra profit.

## Remember

PAI is why a cleared swap is valued on the OIS curve. The collateral earns the overnight rate, so the overnight rate is the funding and discounting rate. When the clearing houses switched discounting in 2020, they changed the PAI rate to €STR or SOFR on the **same day**, because a PAI rate that differed from the discount rate would mean cleared swaps were mispriced against their own collateral. Some clearing houses instead treat daily margin as a final settlement ("settled-to-market"), which resets the trade's value to zero each day. They then pay PAI as a separate cash flow to reproduce the same economics, a distinction that matters for accounting and capital treatment.
