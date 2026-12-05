# Treasury Basis Trade

**Topic:** Fixed Income
**Tags:** basis trade, treasury futures, repo, implied repo rate, leverage, hedge funds
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

The Treasury basis trade buys a cash Treasury bond, finances it in overnight or term repo, and sells the equivalent Treasury futures contract. The position is almost free of outright rate risk. It earns the gap between the **implied repo rate** (the financing return locked in by the futures price) and the **actual repo rate** paid to fund the bond.

## Key Formula

**Implied repo rate** of the deliverable bond, with dirty price $P$ today, futures price $F$, conversion factor $CF$, accrued interest $AI_T$ at delivery and $d$ days to delivery (no intervening coupon):

$$\text{IRR} = \frac{F \times CF + AI_T - P}{P} \times \frac{360}{d}$$

**Profit** on a bond position of size $N$ financed at repo rate $r_{\text{repo}}$:

$$\text{P\&L} \approx N\,(\text{IRR} - r_{\text{repo}})\,\frac{d}{360}$$

The hedge ratio is roughly $CF$ futures contracts per unit of bond, adjusted so that the DV01 of the futures matches the bond's.

## Example

A Treasury has a dirty price of 98.50. The futures invoice amount at delivery in 90 days, $F \times CF + AI_T$, is 99.70.

$$\text{IRR} = \frac{99.70 - 98.50}{98.50} \times \frac{360}{90} = 4.87\%$$

Repo costs 4.60%, so the spread is 27 bp a year. On \$1bn of bonds over 90 days:

$$\$1\text{bn} \times 0.27\% \times \tfrac{90}{360} = \$683{,}000$$

The return is tiny relative to the position. It becomes attractive only with leverage: funded with \$20m of capital (50 times leverage), the \$683,000 is about 3.4% in a quarter, roughly 14% a year.

## Remember

The trade exists because asset managers want long exposure through futures, which makes futures slightly rich to cash bonds, and hedge funds supply that exposure by holding the bonds against them. It turns a spread of a few basis points into equity-like returns, but only through leverage and only while repo funding stays available. In March 2020 the "dash for cash" pushed cash Treasuries cheap against futures, and margin calls forced funds to unwind, adding to the selling until the Fed bought Treasuries on a large scale. A repo spike like September 2019 attacks the funding leg directly. Official estimates put the trade at around \$1 trillion by 2024, and regulators monitor it as a systemic risk.
