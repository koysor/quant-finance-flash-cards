# Gamma–Theta Trade-off

**Topic:** Derivatives
**Tags:** gamma, theta, delta hedging, realised volatility, black-scholes
**Created:** 2026-12-29
**Author:** Claude Sonnet 5.6

---

## Definition

The **gamma–theta trade-off** is the balance in a delta-hedged option position between what it gains from curvature ($\Gamma$) when the share price moves and what it loses to time decay ($\Theta$). A long option usually gains on large moves and pays for this as time passes; a short option is the reverse.

## Key Formula

Buy one option, worth $V$, on a non-dividend-paying share and short $\Delta$ shares. Over a short time $\delta t$, the gain above the risk-free return on the money tied up is approximately:

$$\text{P\&L} \approx \tfrac{1}{2}\Gamma\,(\delta S)^2 + \Theta\,\delta t - r(V - \Delta S)\,\delta t$$

The Black-Scholes equation says $\Theta - r(V - \Delta S) = -\tfrac{1}{2}\sigma^2 S^2 \Gamma$, so:

$$\text{P\&L} \approx \tfrac{1}{2}\Gamma S^2\left[\left(\frac{\delta S}{S}\right)^2 - \sigma^2\,\delta t\right]$$

where $\sigma$ is the volatility used to price and hedge. The position breaks even when $\lvert \delta S \rvert = \sigma S\sqrt{\delta t}$.

## Example

A call has $S = K = 100$, $\sigma = 0.2$, $r = 0$ and $0.25$ years to expiry. Then $\Gamma = 0.03984$ and $\Theta = -7.969$ per year. Over one trading day, $\delta t = 1/252$, the time decay is $\Theta\,\delta t = -£0.0316$ and the break-even move is $0.2 \times 100 / \sqrt{252} = £1.26$.

| Share price move | $\tfrac{1}{2}\Gamma(\delta S)^2$ | P&L |
|---|---|---|
| £0.50 | £0.0050 | $-£0.027$ |
| £1.26 | £0.0316 | about zero |
| £2.00 | £0.0797 | $+£0.048$ |

## Remember

An options desk that is long gamma needs the share to move by more than about $\sigma\sqrt{\delta t}$ on a typical day, in root-mean-square terms, to pay for its theta. A desk that has sold options collects theta and loses on the large moves. Either way, delta hedging leaves a position on whether **realised** volatility will be higher or lower than the volatility paid.
