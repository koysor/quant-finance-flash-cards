# September 2019 Repo Spike

**Topic:** Fixed Income
**Tags:** repo, sofr, reserves, money markets, federal reserve, funding stress
**Created:** 2026-12-05
**Author:** Claude Opus 5.5

---

## Definition

On 16 and 17 September 2019, US overnight repo rates jumped far above the Federal Reserve's policy range. Bank reserves had become scarce, and on the same days corporate tax payments and Treasury settlements drained cash from the banking system. SOFR fixed at 5.25% on 17 September, against a fed funds target range of 2.00–2.25%, and some general collateral repo traded as high as 10% during the day.

## Key Formula

When reserves are abundant, repo trades close to the interest rate the Fed pays on reserves (IOER), because banks lend out spare reserves whenever repo pays more. When reserves are scarce, banks need what they hold to meet liquidity requirements, so they stop lending. The spread then becomes very sensitive to cash outflows:

$$\text{Spread} = r_{\text{repo}} - r_{\text{IOER}}, \qquad \text{small when reserves } R \gg R^{*}, \text{ steep when } R \to R^{*}$$

where $R^{*}$ is the level of reserves banks need to hold.

On 17 September 2019: $5.25\% - 2.10\% = 315$ bp.

## Example

A hedge fund funds a \$1bn Treasury position overnight in repo. SOFR fixed at 2.43% on 16 September and 5.25% on 17 September. The extra cost of one night (ACT/360) is:

$$\$1\text{bn} \times (5.25\% - 2.43\%) \times \tfrac{1}{360} = \$78{,}333$$

On a position designed to earn a few basis points a year, a handful of nights like this can wipe out the trade's expected profit.

## Remember

The spike showed that SOFR, the new USD benchmark, inherits the volatility of repo funding, and it widened the Fed Funds–SOFR basis to nearly 300 bp in a day. The Fed ran its first overnight repo operations since 2008, injecting \$53bn on 17 September. From October 2019 it bought Treasury bills to rebuild reserves, and in 2021 it set up a permanent Standing Repo Facility to cap repo rates. For quants the lesson is that the "risk-free" overnight rate used for discounting can briefly reflect a funding squeeze. This matters for leveraged basis trades, SOFR-linked floating rate notes, and any model that assumes the overnight rate stays inside the policy range.
