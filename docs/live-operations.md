# Operating an evolving game

**Should the creator launch a paid production boost before the next content update?** A boost can raise receipts today, accelerate content exhaustion and change what other players think is attainable. New content might bring back lapsed players while favoring veterans. The decision depends on the value of the whole game over time.

Keep lessons 1–2 intact. In lessons 3–8 add one lifecycle concept at a time. In lessons 9–11 supply fixed population traces while studying models and optimization. In lessons 12–14 switch on interactions, then evaluate a live operations calendar. These are synthetic hypotheses, including the direction of social effects.

## A population that ages and replenishes

Track calendar week $t$, acquisition cohort $c$, tenure $t-c$ and persistent type $z$. Seed the starting population with existing veterans, occasional players and dormant accounts with different inventories and content progress. Add first-time entrants every week from a finite addressable population. A returning account never counts as a new acquisition.

- **Engagement** Track new, casual, regular, dormant and permanently departed states. Allow players to slow down, miss several weeks and reactivate. Treat permanent departure as latent unless observed. Define operational churn windows separately.
- **Payment** Cross engagement with never paid, first purchase, repeat and lapsed payer status. Keep purchase recency and amount. A new player can pay immediately, and a regular may never spend. Show the new → casual → first purchase path alongside alternatives. Model purchase incidence and conditional amount separately.
- **Content** Record unlocked and unfinished challenges, time since update, fatigue and observed peer progress. A release adds content, may change discoverability and may reactivate dormant players. Specify who can access it. A boost can make a challenge accessible sooner or exhaust available content earlier.
- **Acquisition** Start with exogenous weekly arrivals common to all designs. Then let the remaining pool $M_t$ generate $A_t\sim\mathrm{Binomial}(M_t,q_t)$ and set $M_{t+1}=M_t-A_t$. Let $q_t$ depend on exposure, seasonality, releases and lagged referrals as explicit scenarios. Vary these assumptions separately from retention. Do not infer a platform discovery algorithm from a correlation with engagement.

For a row vector of counts by state within each cohort, start entrants in the new state, apply that week's rules and settle receipts, then advance the cohort using

$$
n_{c,t+1}=n_{c,t}P_{c,t}(d_t,m_t),\qquad n_{t,t}=A_t e_{\rm new}.
$$

Here $e_{\rm new}$ includes the starting type mix and $m_t$ summarizes relevant interactions. Use expected flows for the independent benchmark. With trading or raids simulate joint events before aggregating the counts. Verify mass conservation including departed players. Never multiply by a second retention rate if the counts already include attrition.

**Interactive view.** Link a release calendar, cohort-by-tenure heatmap, state flows and a revenue curve split into existing players, new cohorts and reactivations with mutually exclusive accounting. Let the learner switch between calendar and tenure axes. A large launch cohort can hide declining retention. Since calendar time equals cohort plus tenure, arbitrary effects for all three cannot be independently estimated without restrictions. Use staggered releases or explicit assumptions.

## Three interaction experiments

Run these as selectable scenarios on the same population. Start from a no-interaction control. Keep the two-player kit game as a solvable diagnostic. Do not require a single giant simulation.

### A. Visible advantage without transfers

Hold a free player's own rewards, eligibility and resource supply fixed. Vary the fraction of peers receiving a paid production boost and how visible their progress is. Define a possible social comparison cost

$$
r_{it}=r^{\rm own}_{it}-\lambda_z\,v_{it}\,[g^{\rm paid}_{-i,t}-g_{it}-b_z]_+ .
$$

Use progress per active hour $g$, a visible peer benchmark excluding self, exposure $v$, tolerance $b_z$ and a heterogeneous coefficient. Define zero exposure when there are no visible boosted peers. Include indifferent types and a competing aspiration model. If reduced utility already affects the decision to return, adding a separate direct exit hazard for the same channel needs justification.

**Predict** Will a larger boost hurt nonbuyers even with infinite supply? Toggle visibility, boost magnitude and peer composition. Compare perceived disadvantage, participation, conversion and later receipts. Separate social comparison from queues, trading prices and content exhaustion by disabling each mechanism. A response to visibility alone cannot establish a fairness motive. Collect independent evidence on perceptions.

**Identify** In a proposed study randomize exposure saturation across isolated groups, then eligibility within groups where feasible. Compare untreated players across saturation levels for spillovers and eligible versus ineligible players at fixed saturation for direct assignment effects. Define nonpayer status before assignment. Restricting analysis to players who never buy afterward selects on treatment. Measure cross-group friendships and migration. Partial interference is an assumption.

### B. Trading with earned trade tokens

Give players complementary inventories and distinct values. A completed bilateral swap consumes one earned trade token from each party. Require valid ownership, token balance and consent. Settle both legs atomically. Unmatched offers cost time and consume no token. Compare a posted market with bilateral matching under the same arrival stream.

**Predict** Does a tighter gate improve the economy or strand newcomers? Move token earn rate and expiry independently. Inspect the order book, fill probability, waiting time, gains from trade, inventory concentration, reference prices and newcomer access. Stress a large holder withholding supply. Check item totals and reconcile token minting, expiry and burns. A transfer between players creates no developer revenue by itself.

### C. Raids and protection

Each turn choose produce, attempt an inventory raid, invest in protection or secure stock. Use a game-only contest probability $p=\sigma(a_i-d_j)$ for abstract ratings. On success transfer a capped fraction of exposed inventory. Record action costs, protection decay, target eligibility and cooldown. No negative balances or duplication.

**Predict** Can individually sensible investment reduce total output? Change the protected share and recovery window. Inspect best responses, repeated victimization, defensive spending, production displaced and exit by baseline experience. Compare fixed opponents, adaptive opponents and an opponent archive. Test whether newcomer protection changes who is targeted. Separate value transferred from value created or destroyed.

## The creator objective

For a policy $\eta$ selecting release timing, access rules and game offers from available aggregate history, maximize expected cumulative developer revenue over a declared horizon and continuation assumption,

$$
J(\eta)=\mathbb E_\eta\left[\sum_{t=0}^{H-1}\beta^t
\sum_{c\le t}\sum_s n_{c,t,s}\,\bar r_{c,t,s}(\eta)
+\beta^H V_{\rm tail}(X_H)\right].
$$

Here $\bar r$ is expected developer receipts per account in that state during the week, including zeros. Cohorts before week zero represent incumbents. Use a single revenue unit after declared platform deductions and refunds. Show undiscounted totals with $\beta=1$ and discount sensitivity separately. Player utility, virtual currency sinks and developer receipts are three different ledgers. Constrain content production by team capacity and release lead times. Subtract production costs only in a separately labeled profit analysis.

Use 52 weeks as an illustrative planning window. Compare a zero tail, an extended rollout with a common continuation rule and a conservative decay scenario. The continuation includes remaining potential entrants. Report whether the winner changes. Hold the initial population and exogenous shocks common. For endogenous acquisition share random draws while allowing realized arrivals to differ.

**Worked reversal.** Consider 100 existing players and 50 entrants in week two. Baseline week-one receipts are 100. A boost earns 130. In week two, 80 incumbents return under baseline versus 60 under the boost. Each returning incumbent earns the creator 2. Each entrant generates 1 under either design. Two-week totals are 310 and 300. The boost needs 65 returning incumbents to tie. Now let a content update restore ten more returners under the boost. Ask whether the same update also helps baseline before declaring a winner.

## Final decision exercise

Compare no change, boost only, release only and the combination with a common content budget. Vary cadence, size and access for a scheduled release. Compare that schedule with a rule responding to backlog and inactivity, subject to the same lead time. Evaluate at launch, maturity and decline by changing the starting pool, backlog and incumbent mix. The main lab uses the visibility scenario. Replay the trade and raid scenarios as separate stress tests.

Report cumulative revenue, timing of break-even, new arrivals, reactivation, active stock, first and repeat purchases, revenue concentration and cohort survival. Include progression, nonpayer experience, newcomer losses and economy stability as explicit guardrails. Measure player experience independently where possible. Use aggregate design policies and avoid targeting individual vulnerability. Show how the ranking changes across credible response models, lifecycle phases and tail assumptions. Recommend a limited experiment or defer if evidence is weak.

For inference, predefine the population or market denominator before treatment. A per-active-player gain can accompany a total revenue loss. Include acquisition effects only when the experimental unit encompasses the acquisition channel. Otherwise report within-population effects and separate scenario bounds for discovery. Use uncertainty at the assignment level and a long enough follow-up to see displacement of later purchases. See [readings J](literature.md) and the [forecast protocol](research.md#a-research-question-for-roblox).
