# Dual-Curve Bootstrapping

**Topic:** Fixed Income
**Tags:** dual-curve, bootstrapping, projection curve, ois discounting, curve construction, multi-curve
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

Dual-curve bootstrapping builds a projection curve for a floating index tenor by tenor, using an OIS discount curve that has already been built. At each maturity it solves for the one new forward that makes the quoted swap worth zero, given the OIS discount factors and the forwards found so far. When the two curves depend on each other, the sequential solve is replaced by a simultaneous one.

## Key Formula

At maturity $T_n$, with OIS discount factors $P_d(0,t_i)$ and the earlier forwards $F_1,\dots,F_{n-1}$ known, the par swap rate $K_n$ fixes the new forward:

$$F_n = \frac{K_n \displaystyle\sum_{i=1}^{n} \delta_i P_d(0,t_i) - \sum_{i=1}^{n-1} \delta_i P_d(0,t_i)\,F_i}{\delta_n\,P_d(0,t_n)}$$

The projection discount factors are then chained from the forwards:

$$P_p(0,t_n) = \frac{P_p(0,t_{n-1})}{1 + \delta_n F_n}$$

**Simultaneous case:** stack the pricing errors of every instrument into a vector $\mathbf{R}(\mathbf{q})$ of curve values $\mathbf{q}$, and solve with Newton–Raphson:

$$\mathbf{q}_{k+1} = \mathbf{q}_k - \mathbf{J}^{-1}\mathbf{R}(\mathbf{q}_k)$$

where $\mathbf{J}$ is the Jacobian of the pricing errors with respect to the curve values.

## Example

OIS discount factors (3% annual): $0.9709$, $0.9426$, $0.9151$ for 1 to 3 years. Annual EURIBOR swap rates: 3.80%, 4.00%, 4.10%.

| $n$ | Solve | $F_n$ | $P_p(0,t_n)$ |
|---|---|---|---|
| 1 | $F_1 = K_1$ | 3.80% | $1/1.038 = 0.9634$ |
| 2 | $0.04(1.9135) - 0.0369 = F_2(0.9426)$ | 4.21% | $0.9634/1.0421 = 0.9245$ |
| 3 | $0.041(2.8286) - 0.0765 = F_3(0.9151)$ | 4.31% | $0.9245/1.0431 = 0.8863$ |

The projection factors $P_p$ are lower than the OIS factors because EURIBOR forwards exceed OIS rates. They are used only to generate forwards, never to discount.

## Remember

The order of the build is part of the curve's definition. OIS first, then each index curve, then curves built from basis swaps that quote one index against another. Pricing libraries store this as a dependency graph. In USD before SOFR, the OIS curve was itself implied from Fed Funds/LIBOR basis swaps, so the discount and projection curves depended on each other and had to be solved together with Newton–Raphson. The Jacobian from that solve is reused afterwards: it converts curve sensitivities into hedge quantities in the actual quoted swaps that traders can execute.
