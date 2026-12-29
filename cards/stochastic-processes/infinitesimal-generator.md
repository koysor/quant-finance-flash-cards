# Infinitesimal Generator

**Topic:** Stochastic Processes
**Tags:** infinitesimal generator, SDE, drift, diffusion, Itô's lemma, PDE
**Created:** 2026-12-29
**Author:** Claude Sonnet 5.6

---

## Definition

The **infinitesimal generator** $\mathcal{L}$ of a diffusion process is the operator that gives the expected rate of change of a smooth function $f$ of the process, starting from the current value $x$. It combines the drift and diffusion coefficients in a single expression.

## Key Formula

$$\mathcal{L}f(x) = \lim_{t \to 0^+} \frac{\mathbb{E}[f(X_t) \mid X_0 = x] - f(x)}{t}$$

For $dX_t = a(X_t)\,dt + b(X_t)\,dW_t$, where $W_t$ is Brownian motion and $f$ is suitably well behaved (for example, twice continuously differentiable and zero outside a bounded interval), Itô's lemma gives:

$$\mathcal{L}f(x) = a(x)\,f'(x) + \tfrac{1}{2}\,b(x)^2\,f''(x)$$

The first term comes from the drift and the second from the diffusion. The formula also holds for many functions that grow without bound, such as $x^2$ under geometric Brownian motion.

## Example

A share follows $dS = \mu S\,dt + \sigma S\,dW$ with $S = 100$, $\mu = 0.08$ and $\sigma = 0.2$ per annum. Take $f(S) = S^2$, so $f'(S) = 2S$ and $f''(S) = 2$:

$$\mathcal{L}f(100) = (0.08 \times 100)(200) + \tfrac{1}{2}(0.2 \times 100)^2(2) = 1600 + 400 = 2000$$

So $\mathbb{E}[S^2]$ starts growing at 2000 units per year. Over $t = 0.01$ years the estimated rise is $2000 \times 0.01 = 20$, close to the exact value $10000\,(e^{0.002} - 1) \approx 20.02$.

## Remember

The Black-Scholes PDE for a non-dividend-paying share is a generator equation:

$$\frac{\partial V}{\partial t} + \mathcal{L}V - rV = 0, \qquad \mathcal{L}V = rS\,\frac{\partial V}{\partial S} + \tfrac{1}{2}\sigma^2 S^2\,\frac{\partial^2 V}{\partial S^2}$$

Here $\mathcal{L}$ is the generator under the **risk-neutral** measure, so the drift is $rS$, not $\mu S$. It says that the option's expected growth rate, $\frac{\partial V}{\partial t} + \mathcal{L}V$, equals the risk-free return $rV$. Changing the model for the underlying changes $\mathcal{L}$, and therefore the pricing equation.
