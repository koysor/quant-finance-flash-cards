# Compounding Conversion

**Topic:** Financial Mathematics
**Tags:** compounding, continuous compounding, interest rates, rate conventions, time value of money
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Compounding conversion restates an interest rate quoted under one compounding frequency as the equivalent rate under another, so that both give the same growth factor over a year. Two rates are equivalent when £1 invested at each grows to the same amount, not when the quoted numbers match.

## Key Formula

A rate $r_m$ compounded $m$ times a year, a continuously compounded rate $r_c$, and an annual rate $r_1$ are equivalent when:

$$\left(1 + \frac{r_m}{m}\right)^{m} = e^{r_c} = 1 + r_1$$

So converting between conventions:

$$r_c = m \ln\!\left(1 + \frac{r_m}{m}\right) \qquad r_m = m\left(e^{r_c/m} - 1\right) \qquad r_n = n\left[\left(1 + \frac{r_m}{m}\right)^{m/n} - 1\right]$$

Money-market rates use **simple** interest over a period of length $\tau$, which gives a growth factor of $1 + r_s\,\tau$.

## Example

A gilt yields 5.00% with semi-annual compounding, so the growth factor is $(1.025)^2 = 1.050625$.

| Convention | Equivalent rate |
|---|---|
| Annual | $1.050625 - 1 = 5.0625\%$ |
| Quarterly | $4\left(\sqrt{1.025} - 1\right) = 4.9691\%$ |
| Continuous | $2\ln(1.025) = 4.9385\%$ |

All four numbers describe the same investment. The gap between the annual and continuous rates is 12 bp.

## Remember

Each market quotes in its own convention: UK gilts and US Treasuries semi-annually, SONIA and €STR swaps annually, money-market deposits with simple interest, and pricing models continuously. Comparing rates without converting them first is a classic and costly error. Treating a 5% semi-annual gilt yield as an annual swap rate understates it by about 6 bp, which on a £100m 10-year swap (DV01 of roughly £77,000 per bp) is close to £480,000 of apparent "relative value" that does not exist. Curve libraries therefore store discount factors, which are free of any convention, and convert to each quote convention only at the edges.
