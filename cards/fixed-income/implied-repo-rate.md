# Implied Repo Rate

**Topic:** Fixed Income
**Tags:** implied repo rate, cheapest-to-deliver, bond futures, conversion factor, basis
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The implied repo rate (IRR) of a deliverable bond is the annualised return from buying the bond today, selling the bond futures contract, and delivering the bond into the contract at expiry. It is the financing rate implied by the futures price. The bond with the **highest** implied repo rate is the cheapest-to-deliver (CTD).

## Key Formula

With dirty price $P$ today, futures price $F$, conversion factor $CF$, accrued interest $AI_T$ at delivery, any coupon $C$ received before delivery, and $d$ days to delivery (ACT/360, ignoring interest on the coupon):

$$\text{IRR} = \frac{\bigl(F \times CF + AI_T\bigr) + C - P}{P} \times \frac{360}{d}$$

Comparing it with the market repo rate $r$:

- $\text{IRR} > r$: buying the bond and selling futures (long the basis) earns more than its funding cost.
- $\text{IRR} < r$: the shortfall is the price of the seller's **delivery options**, and the net basis is positive.

## Example

The futures price is 110.00 with 90 days to delivery. Three bonds are deliverable:

| Bond | $CF$ | Dirty price $P$ | $AI_T$ | Invoice $F \cdot CF + AI_T$ | IRR |
|---|---|---|---|---|---|
| A | 0.8900 | 98.00 | 1.20 | 99.10 | $\dfrac{1.10}{98.00} \times 4 = 4.49\%$ |
| B | 0.9200 | 101.30 | 0.80 | 102.00 | $\dfrac{0.70}{101.30} \times 4 = 2.76\%$ |
| C | 0.8500 | 94.00 | 1.50 | 95.00 | $\dfrac{1.00}{94.00} \times 4 = 4.26\%$ |

Bond A has the highest IRR, so it is the CTD. A futures seller who must deliver gets the most for their money by delivering A.

## Remember

Futures traders track the implied repo rate of every deliverable bond, because it determines which bond the contract tracks. The futures price follows the CTD, so a change of CTD changes the contract's duration and DV01, and with it every hedge ratio based on the futures. Comparing the CTD's implied repo rate with term repo or SOFR is the quickest measure of whether futures are rich or cheap to cash. Persistent rich futures, with the implied repo rate above market repo, are what make the leveraged Treasury basis trade profitable.
