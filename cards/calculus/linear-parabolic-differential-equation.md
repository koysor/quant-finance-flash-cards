# Linear Parabolic Differential Equation

**Topic:** Calculus
**Tags:** pde, linear, parabolic, superposition, black-scholes
**Created:** 2026-12-29
**Author:** Claude Sonnet 5.6

---

## Definition

A **linear parabolic differential equation** is a partial differential equation that is first order in time and second order in space, in which the unknown function and its derivatives appear only to the first power and are never multiplied together. Linearity means that solutions of the version with no source term can be added and scaled to give new solutions.

## Key Formula

With one space variable $x$ and time $\tau$ running forwards from the initial condition:

$$\frac{\partial u}{\partial \tau} = a(x,\tau)\,\frac{\partial^2 u}{\partial x^2} + b(x,\tau)\,\frac{\partial u}{\partial x} + c(x,\tau)\,u + f(x,\tau), \qquad a > 0$$

The terms describe diffusion ($a$), drift ($b$), growth or decay ($c$) and a source ($f$). If $f = 0$ and $u_1$, $u_2$ are solutions, then so is $\alpha u_1 + \beta u_2$ for any constants $\alpha$ and $\beta$.

The Black-Scholes equation is of this type, with $x = S > 0$, $\tau = T - t$, $a = \frac{1}{2}\sigma^2 S^2$, $b = rS$, $c = -r$ and $f = 0$.

## Example

A call and a put on a non-dividend-paying share have $S = K = 100$, $r = 0.05$, $\sigma = 0.2$ and one year to expiry. Their values are $C = 10.45$ and $P = 5.57$.

- **Adding:** the straddle (call plus put) solves the same equation, so it is worth $10.45 + 5.57 = £16.02$.
- **Subtracting:** $C - P$ has payoff $S_T - K$. The share $S$ and the cash amount $Ke^{-r(T-t)}$ each solve the equation, so $S - Ke^{-r(T-t)}$ does too and has the same payoff.

Hence $C - P = 100 - 100e^{-0.05} = 4.88$, which matches $10.45 - 5.57$. This is **put-call parity**.

## Remember

Linearity is why a desk can value a book of European options under one Black-Scholes model trade by trade and add up the results. It stops working when the pricing equation becomes **non-linear**, for example with different borrowing and lending rates, or transaction costs on the net hedge. Then the value of a portfolio is generally not the sum of its parts, and positions must be priced together.
