# Discounting Switch Compensation

**Topic:** Fixed Income
**Tags:** discounting switch, ois discounting, clearing, estr, sofr, collateral
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Discounting switch compensation is the cash payment a clearing house makes, or charges, when it changes the overnight rate used to discount and pay interest on collateral for every cleared swap. The trades' projected cash flows do not change, but their PVs do. The compensation offsets each member's revaluation so that the switch itself creates no profit or loss.

## Key Formula

For each cleared trade, the clearing house values the cash flows $CF_i$ under the old and the new discount curves:

$$\Delta V = \sum_{i} CF_i\,\bigl[P_{\text{new}}(0,t_i) - P_{\text{old}}(0,t_i)\bigr]$$

The cash compensation is $C = -\Delta V$, so that $\Delta V + C = 0$ for every member.

When the new rate is the old rate minus a fixed spread $s$ (continuous compounding):

$$P_{\text{new}}(0,t) = P_{\text{old}}(0,t)\,e^{s\,t} \quad \Rightarrow \quad \Delta V \approx s \sum_i t_i\,CF_i\,P_{\text{old}}(0,t_i)$$

## Example

From October 2019, EONIA was published as €STR plus a fixed 8.5 bp. Take a cleared swap whose net cash flow is €10m received in 10 years, with €STR at 3.00% (continuous):

- Old discounting at EONIA (3.085%): $10\text{m} \times e^{-0.3085} = €7{,}345{,}450$
- New discounting at €STR (3.000%): $10\text{m} \times e^{-0.3000} = €7{,}408{,}182$

The PV rises by €62,732, and the approximation gives $0.00085 \times 10 \times 7.35\text{m} \approx €62{,}450$. The clearing house therefore debits the member €62,732 in cash, which cancels the gain. A member paying that cash flow receives the same amount.

## Remember

LCH and Eurex switched EUR discounting from EONIA to €STR in July 2020, and LCH and CME switched USD discounting from Fed Funds to SOFR in October 2020. Cash compensation neutralised PV, but not risk. After the switch, each book's discount risk referred to the new rate. For USD the clearing houses therefore also allocated SOFR/Fed Funds basis swaps to members, to restore their previous risk profile; members could keep these or sell them back in an auction. For EUR, a fixed spread links the two rates, so cash alone was enough. That makes this a clean illustration of the discount curve and the projection curve as separate objects: the switch revalued every cleared swap while leaving every projected coupon unchanged.
