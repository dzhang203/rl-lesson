# One economy, three questions

Use a fictional cooperative workshop with individual progression. Start with one player. Introduce interaction in lesson 12. The [live operations specification](live-operations.md) extends the short workshop to the game lifecycle. All numbers here are teaching fixtures, with no inference about Roblox users.

## A two-turn example to do on paper

A player has a basic tool and two work turns left. **Craft** delivers three parts with a basic tool or eight with an upgraded tool. **Upgrade** consumes the turn, delivers nothing, costs one utility unit of effort and permanently changes the tool. Upgrading twice is illegal. One part gives one unit of utility. There is no inventory value after the deadline. After the first action an independent interruption ends the run with probability $h$. Otherwise play continues. Use discount $\gamma=0.95$ and $h=0.1$.

Let $n$ count turns left and $b$ indicate tool quality. Set $V_0=0$. With one turn left, craft for 3 or 8. With two turns left and a basic tool, optimal continuation gives

$$
Q_2(0,C)=3+\gamma(1-h)3=5.565,\qquad
Q_2(0,U)=-1+\gamma(1-h)8=5.84.
$$

The advantage is $-4+5\gamma(1-h)=0.275$. At $h=0.2$ the advantage is $-0.2$. At equality show both actions. A player who upgrades and gets interrupted realizes $-1$ even when upgrade maximizes expected utility. An observer who sees only surviving runs overstates its appeal.

**A second disagreement.** Count a first order as fulfilled at six parts. Both uninterrupted strategies complete it. Raise the order to seven and only the upgrade path completes it. Changing this reporting threshold alone leaves the policy unchanged. Add an announced completion bonus and cumulative parts must now enter the decision state. This is the first test of whether the learner can specify a state.

## Expanded game, introduced incrementally

Keep the two-turn fixture intact. For lessons 3–11 use the following starting specification. Version each change. Treat parameter values as hypotheses.

- Start with two tokens, no parts and the basic tool. One session has at most six actions. A player can return for up to three daily sessions. The target is a first order of 18 cumulative parts by the end of day three. Track time to first order and all subsequent output. Never discard non-completers.
- Craft yields 3 or 8 parts as above and mints one token. Upgrade now also charges a posted price $p$ in tokens, initially 4. Require sufficient balance. A rest action ends the session. An interruption after a work action may also close the session. Neither event by itself implies permanent exit. Unspent tokens and tools carry across days.
- After a session draw next-day return from a specified model. Allow a missed day followed by a return using a daily inactive state. Day three ends the task. In a separate continuing-world exercise, cut the observation window on day three and retain the distinction between unobserved future play and zero future utility.
- First use deterministic yields and a known return probability. Then add a failed craft with probability depending on skill, giving zero parts and still paying one token. Give the player an explicit chance to see the upgrade offer. Distinguish eligibility, exposure and selection. Introduce hidden skill or fatigue one at a time.
- A candidate flow utility is $r_z=v_z\Delta y+b_z\mathbf{1}\{\text{first order}\}-c_z(a)-f_z F\mathbf{1}\{a=C\}$, with parts $y$, fatigue $F$ and type $z$. Specify rest utility and terminal value explicitly, initially zero. Tokens have opportunity value through eligibility. Charging the price again in utility requires a separate behavioral hypothesis.
- Let $d$ denote creator rules, $x$ full simulator state, $o$ player information, $H_t$ observed history, $z$ persistent type and $\pi$ player policy. Include remaining time, balances, progress, tool, session status and any persistent transition drivers in $x$. Write down which fields the player, analyst and simulator each see. A transient shock is drawn once at its specified event.

### Timing and records

At each decision, snapshot pre-action state, construct legal actions, determine what is visible, choose, settle ledger and reward, then draw interruption and advance the clock. At day boundaries draw attendance. Distinguish player beliefs about these draws from their actual law. With variable durations use $\gamma^{\Delta t}$ for a declared time unit. If a terminal transition is already sampled, do not multiply its continuation by survival again.

| Record | Minimum fields for the synthetic study |
| --- | --- |
| Assignment | Synthetic player, cohort, version, assignment unit, assignment probability if known, start time |
| Opportunity | Decision ID, day and step, pre-state, eligibility, visible menu, posted terms, chosen action, duration |
| Settlement | Decision ID, parts and token flows, post-state, order indicator, interruption, end reason |
| Follow-up | Day at risk, observed attendance, last observable day, censoring reason |
| Simulation truth, kept separate | Type, hidden state, random draws, latent utility, true action probabilities and counterfactual outcomes |

A version assignment probability is different from the probability that a player chooses upgrade. A click stream alone usually lacks the opportunity denominator. Require a field-by-field feasibility review before mapping to any approved real data. No internal schema is assumed.

## Population and evaluation protocol

1. Start with two interpretable types. Expand to 20, 50 and 100 weighted parameter draws from a fitted distribution or scenario grid. Vary costs, reward weights, skill, patience and attention. Hold a draw fixed across a trajectory. Sample starting states separately. Track weights and effective sample size. These draws approximate a distribution, they do not establish a count of real segments.
2. Generate independent synthetic players under multiple prices and exposure regimes. Use disjoint players for fitting and validation. Reserve a whole rule change for final evaluation, including its baseline comparison on fresh players. Keep future information out of features. Separate interpolation from extrapolation.
3. Compare a fixed heuristic, masked choice model, bounded planner and full-information optimizer. Specify how each responds to newly legal actions. For the synthetic benchmark also run the known generator under every candidate. Measure action log loss, upgrade timing, attendance curves, order completion and error in predicted *differences* across versions. Compare calibration within pre-defined starting groups.
4. For paired simulations reuse random draws keyed by player, day, opportunity and event kind so divergent paths do not shift every later draw. Report Monte Carlo error separately from uncertainty across fitted samples, training seeds and plausible model families. Resample whole players or assignment clusters. Re-evaluate shortlisted designs with fresh draws.
5. For a real change propose randomized validation with pre-specified exposure, horizon, outcomes, uncertainty and stopping criteria. Use assignment-level analysis, including players who never see the offer. With shared markets consider server-level assignment and cross-server spillovers. Historical changes alone need a defensible identification strategy.

### Creator report to produce

For the early progression study, show baseline and candidate price and yield, completion per eligible starter, early exits, low-skill outcomes, token creation minus sinks and a representative trajectory explaining the difference. Define low skill using pre-treatment information. Give predicted changes with intervals, support warnings, model disagreements and the smallest experiment that would reverse the recommendation. Label simulated evidence throughout. A gain in completion alone does not demonstrate enjoyment. For lesson 14 use the [full revenue and lifecycle report](live-operations.md#final-decision-exercise).

## Shared kits and adaptive prices

**Lesson 12 fixture.** Start two eligible players with enough tokens and one kit. Each can request now or wait. Waiting earns zero incremental utility. A request costs 2 effort units and securing the kit adds 3 utility units before effort. Simultaneous requests face a fair lottery and both pay effort. The row and column payoffs are

| Row choice | Column requests | Column waits |
| --- | --- | --- |
| Request | (−0.5, −0.5) | (1, 0) |
| Wait | (0, 1) | (0, 0) |

Against request probability $q$, the gain from requesting is $1-1.5q$. Both asymmetric pure equilibria and the independent symmetric mixture $q=2/3$ are possible. Simultaneous deterministic best responses from both waiting cycle between identical choices. Sequential updates can pick a winner. A 50% request rate per player across the cycle masks a very different joint outcome from players alternating who wins. Compare collisions, allocation and utility. This is a counterexample to validating independent policies on marginal shares alone.

For a larger server, publish supply before each step, allocate uniformly without replacement among requesters, debit tokens only on success and charge effort on every request. Record applicants, winners, unmet demand and allocation RNG. Reset supply on a declared schedule. Vary server size, supply per capita and type weights independently. Specify what players know about queues. Keep each server intact across data splits.

**Lesson 13 fixture.** For a hand calculation only, let price $p$ be continuous, demand $x_0=6$ at the old price 4 and $x_{k+1}=(1-\alpha)x_k+\alpha(10-p)$. Use token sink $W=px_K$ to isolate the incentive. Holding initial demand fixed gives

$$
\frac{dW}{dp}=x_K-p[1-(1-\alpha)^K].
$$

At $p=6$, frozen demand gives slope 6. With $\alpha=0.5$, one update gives slope 2 and full adjustment gives slope −2. Long-run revenue peaks at 5. Check the slopes by finite differences before returning to the discrete workshop. The toy objective illustrates a sign reversal. The final creator report optimizes cumulative developer receipts with progression and player safeguards.

In the full experiment use a longer horizon of repeated three-day cohorts with persistent rule learning across cohorts. Publish the pricing rule and its allowed range. Distinguish updating a simulated player's weights during training from a real player learning a rule during play. Compare a fixed schedule, a queue-responsive rule and a trained planner under identical observability. Test response delays, manipulation by withholding requests and changes in the mix of arrivals.
