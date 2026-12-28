# Brent's Method

**Topic:** Calculus
**Tags:** root finding, bisection, secant method, inverse quadratic interpolation, implied volatility
**Created:** 2026-12-28
**Author:** Claude Sonnet 5.6

---

## Definition

**Brent's method** finds a root of a continuous function inside an interval where it changes sign. It tries fast interpolation steps (secant or inverse quadratic) and falls back to bisection whenever they are not making safe progress.

## Key Formula

Start with $a, b$ such that $f(a)\,f(b) < 0$. The **secant** step is

$$s = b - f(b)\,\frac{b - a}{f(b) - f(a)}$$

With three points and distinct values $f_0, f_1, f_2$, **inverse quadratic interpolation** fits $x$ as a quadratic in $f$ and reads it at $f = 0$:

$$s = \frac{x_0 f_1 f_2}{(f_0 - f_1)(f_0 - f_2)} + \frac{x_1 f_0 f_2}{(f_1 - f_0)(f_1 - f_2)} + \frac{x_2 f_0 f_1}{(f_2 - f_0)(f_2 - f_1)}$$

After each step the interval is updated so that it still brackets a sign change.

## Example

Find the yield solving $f(y) = \dfrac{5}{1+y} + \dfrac{105}{(1+y)^2} - 98 = 0$, starting from $[0, 0.10]$, where $f(0) = 12$ and $f(0.10) = -6.678$.

1. **Secant step:** $y = 0.064248$, where $f = -0.597$. The new bracket is $[0, 0.064248]$.
2. **Inverse quadratic step** through all three points: $y = 0.060906$, where $f = 0.0031$.

The exact root is $0.060923$, so two steps give an error of less than $0.002$ percentage points. Library versions add tests that decide when to bisect instead.

## Remember

Brent's method is a robust default for implied volatility and yield solvers: it needs no derivative and cannot leave its bracket. A common design uses Newton-Raphson first for speed and passes the awkward cases, such as deep out-of-the-money options with tiny vega, to Brent.
