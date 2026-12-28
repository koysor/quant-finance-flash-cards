# Indefinite Integral

**Topic:** Calculus
**Tags:** calculus, integration, antiderivative, constant of integration, differential equations
**Created:** 2026-04-05
**Author:** Claude Sonnet 4.6

---

## Definition

An **indefinite integral** is the general antiderivative of a function: it finds a family of functions $F(x)$ whose derivative equals the integrand $f(x)$. Because any constant vanishes on differentiation, the result always includes an arbitrary constant $C$, representing infinitely many antiderivatives shifted vertically.

## Key Formula

$$\int f(x)\,dx = F(x) + C \qquad \text{where } F'(x) = f(x)$$

Common antiderivatives:

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \quad (n \neq -1), \qquad \int e^{ax}\,dx = \frac{1}{a}e^{ax} + C \quad (a \neq 0)$$

$$\int \frac{1}{x}\,dx = \ln|x| + C, \qquad \int e^x\,dx = e^x + C$$

## Example

Find $\displaystyle\int \left(6e^{2x} + \frac{4}{x}\right) dx$ for $x > 0$, given that $F(1) = 3e^2 + 5$.

Integrate term by term:

$$F(x) = 3e^{2x} + 4\ln x + C$$

**Verify:** $F'(x) = 6e^{2x} + \dfrac{4}{x}$ ✓

At $x = 1$, $\ln 1 = 0$, so $3e^2 + C = 3e^2 + 5$ and $C = 5$.

## Remember

An indefinite integral rebuilds a curve from its rate of change, and one known value picks out the right member of the family. If the instantaneous forward rate is $f(T) = 0.03 + 0.002T$, then $\dfrac{d}{dT}\ln P(0,T) = -f(T)$, so

$$\ln P(0,T) = -0.03T - 0.001T^2 + C$$

where $P(0,T)$ is today's price of a zero-coupon bond paying 1 at time $T$. Money paid today is worth its face value, $P(0,0) = 1$, so $C = 0$ and $P(0,5) = e^{-0.175} \approx 0.839$.
