# Gradient Descent

**Topic:** Machine Learning
**Tags:** gradient descent, optimisation, learning rate, loss function, calibration, iterative
**Created:** 2026-04-06
**Author:** Claude Sonnet 4.6

---

## Definition

**Gradient descent** is an iterative optimisation algorithm that minimises a differentiable loss function $\mathcal{L}(\mathbf{w})$ by repeatedly updating the parameters $\mathbf{w}$ in the direction opposite to the gradient — the direction of steepest descent. It is the standard training algorithm for machine learning models and is also used directly for model calibration in quantitative finance.

## Key Formula

**Update rule:**

$$\mathbf{w}_{t+1} = \mathbf{w}_t - \eta\, \nabla_\mathbf{w} \mathcal{L}(\mathbf{w}_t)$$

where $\eta > 0$ is the **learning rate** (step size) and $\nabla_\mathbf{w} \mathcal{L}$ is the gradient of the loss with respect to the parameters.

**Convergence:** suppose $\mathcal{L}$ is convex, has a minimum and has a gradient that changes no faster than a constant $M$ times the change in $\mathbf{w}$. Then a fixed learning rate $0 < \eta < 2/M$ drives the loss down to its global minimum. For a non-convex loss there is no such guarantee: the algorithm may settle at a local minimum or stall near a saddle point.

**Variants:**
- **Batch GD:** gradient over all $n$ samples — exact but slow.
- **Stochastic GD (SGD):** gradient over one sample — fast but noisy.
- **Mini-batch GD:** gradient over a small batch — standard in practice.

## Example

Calibrate a volatility $\sigma$ to one at-the-money option (share price £100, one year, zero interest rate) with market price £8.80. Use the approximation $C(\sigma) \approx 0.4 S \sqrt{T}\,\sigma = 40\sigma$, so the loss and its gradient are

$$\mathcal{L}(\sigma) = (40\sigma - 8.8)^2, \qquad \frac{d\mathcal{L}}{d\sigma} = 80(40\sigma - 8.8)$$

Start at $\sigma_0 = 0.30$ with $\eta = 0.0002$:

| $t$ | $\sigma_t$ | Model price | Gradient | $\sigma_{t+1}$ |
|---|---|---|---|---|
| 0 | 0.3000 | £12.00 | 256.0 | 0.2488 |
| 1 | 0.2488 | £9.95 | 92.2 | 0.2304 |
| 2 | 0.2304 | £9.21 | 33.2 | 0.2237 |

The error $\sigma_t - 0.22$ shrinks by a factor of $0.36$ at each step, so $\sigma_t \to 0.22$, or 22%. Here $M = 3200$: any $\eta$ above $2/M = 0.000625$ would make the iterates move further away at each step.

## Remember

Gradient descent is the engine of **model calibration** in quantitative finance. Calibrating the Heston stochastic volatility model requires fitting five parameters $(\kappa, \theta, \xi, \rho, v_0)$ to minimise the sum of squared differences between model and market option prices — a non-convex optimisation solved by gradient-based methods. The learning rate $\eta$ is the key tuning parameter: too large and the algorithm overshoots the minimum (prices oscillate); too small and convergence is impractically slow. Adaptive methods such as Adam adjust $\eta$ per parameter, making them the practical choice for high-dimensional calibration problems.
