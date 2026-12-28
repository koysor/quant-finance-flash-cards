# Numerical Methods

**Topic:** Computational Finance
**Tags:** numerical methods, iteration, approximation, tolerance, truncation error, bond yield
**Created:** 2026-12-28
**Author:** Claude Sonnet 5.6

---

## Definition

**Numerical methods** are algorithms that find approximate solutions to mathematical problems using a finite number of arithmetic steps. They are used when an exact formula does not exist or is impractical, and their accuracy can usually be improved by doing more computation.

## Key Formula

Many methods are **iterative**: start with a guess $x_0$, apply a rule repeatedly and stop once the change is smaller than a chosen tolerance $\varepsilon$:

$$x_{n+1} = g(x_n), \qquad \text{stop when } \lvert x_{n+1} - x_n\rvert < \varepsilon$$

For solving $f(x) = 0$, the **Newton-Raphson** rule is one choice of $g$, valid while $f'(x_n) \neq 0$:

$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$$

A numerical answer carries **truncation error** (from stopping or simplifying an infinite process) and **rounding error** (from storing numbers to limited precision).

## Example

A 2-year bond with a face value of £100 pays a 5% annual coupon and costs £98. Its yield $y$ solves

$$f(y) = \frac{5}{1+y} + \frac{105}{(1+y)^2} - 98 = 0$$

Apply Newton-Raphson from the coupon rate, $y_0 = 0.05$:

| $n$ | $y_n$ | $f(y_n)$ | $f'(y_n)$ |
|---|---|---|---|
| 0 | 0.050000 | 2.000000 | $-185.94$ |
| 1 | 0.060756 | 0.030072 | $-180.39$ |
| 2 | 0.060923 | 0.000007 | $-180.30$ |

The next iterate is $y_3 = 0.060923$. It agrees with $y_2$ to six decimal places, so the yield is **6.09%**.

## Remember

A pricing function usually runs easily in one direction only: yield gives bond price, and volatility gives option price. Markets quote prices, so a quant must run these backwards numerically to recover yields and implied volatilities. Choosing a method is a trade-off between speed, reliability and accuracy: Newton-Raphson is fast but can fail from a poor starting guess or where $f'$ is close to zero, so production solvers often fall back on a slower bracketing method such as bisection.
