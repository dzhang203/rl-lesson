# Where the difficulty moves in applied RL

**Is TD learning or Q-learning the hard part?** For the first workshop study, the binding uncertainty is likely how people respond to a rule they have never seen. The exact two-turn solver can tell us the best action for any assumed preferences. It cannot tell us which preferences, information or beliefs will survive the patch. That is a reason to invest early in behavioral identification. It is a poor reason to assume policy optimization will be easy.

Distinguish three claims. Deriving a tabular update is a small part of this project. Estimating reliable continuation values from selective, shifting experience can be a research problem. Learning a strong policy can remain hard even with known rules and a perfectly specified payoff. TD is also used inside actor-critic methods. Dropping a standalone Q-learning unit would leave much of the underlying estimation problem intact.

## What industry and games actually show

These are selected published cases, subject to publication and survivorship bias. They cannot estimate the fraction of industry projects blocked by any particular issue. [Dulac-Arnold et al.](https://arxiv.org/abs/1904.12901) give a useful taxonomy including limited data, delays, constraints, partial observation and nonstationarity.

| Case | What required work | Workshop stress test |
| --- | --- | --- |
| [YouTube recommendations](https://research.google/pubs/top-k-off-policy-correction-for-a-reinforce-recommender-system/) | Millions of actions, feedback from several logging policies and serving a slate led to a top-K correction for REINFORCE. The statistical design changed the learning algorithm. | Display three offers at once. Ask whether marginal item propensities suffice when choices depend on the entire slate. |
| [DiDi dispatch](https://arxiv.org/abs/2202.05118) | Updating continuation values online with a tailored TD method and integrating them into matching was itself part of a deployed contribution. | Shift demand between servers. Track how stale values send scarce kits to the wrong queue. |
| [Stratospheric balloon navigation](https://www.nature.com/articles/s41586-020-2939-8) | Sparse measurements, forecast error and real-time decisions challenged transfer to physical operation. | Corrupt demand forecasts while keeping the policy fixed, then retrain with perturbations. |
| [AlphaZero](https://arxiv.org/abs/1712.01815) | Known chess and Go rules still leave enormous search trees. Self-play supplies experience, a network predicts move priors and values, and tree search improves the behavior that produces new targets. | Hold rules fixed and vary the expansion budget, prior quality and leaf accuracy independently. |
| [AlphaStar](https://deepmind.google/blog/alphastar-grandmaster-level-in-starcraft-ii-using-multi-agent-reinforcement-learning/) | Human demonstrations, league training and exploiters addressed exploration and strategically diverse opponents. Winning against yesterday's checkpoint can conceal vulnerabilities. | Cross-play checkpoints and train an opponent to find a weakness in the selected policy. |

The crucial distinction for a creator is the success criterion. AlphaZero can discover a move no human has considered and get full credit for winning. A player simulator predicting universal adoption of a hard-to-discover trick could be disastrous for demand forecasts. Keep that optimizer as an exploit tester. Evaluate the behavioral model separately.

## Diagnose before adding complexity

| Hold fixed | Change | Evidence to look for | Return to |
| --- | --- | --- | --- |
| True rules, utilities and observations | Replace learned policy with exact or stronger search | A large regret gap under identical information points to optimization. | 2, 10–11 |
| Solver and observed choices | Change plausible beliefs, exposure or costs | Equally good fits reverse the patch ranking. | 3–7 |
| Fitted policy | Feed observed histories, then sampled histories | Accurate one-step predictions drift in rollouts. Isolate attendance, action and transition modules in turn. | 4, 9 |
| Player parameters | Change opponents, coordination or update frequency | Cross-play failures and queue cycles reveal interaction effects. | 12 |
| Creator rule | Change the duration and model of adaptation | Gains vanish after new behavior emerges. | 13 |
| All candidate forecasts | Reveal an independent randomized contrast | The predicted effect misses the observed change or violates a guardrail. | 8, 14 |

An exact bounded planner solves its own specified problem. Its gap to an omniscient planner includes information and planning restrictions. Calling that entire gap optimization error would penalize the model for representing a novice.

## Where generative models earn their place

Treat the following as competing hypotheses. Prefer a CPU-sized event model for the core lab. Use cached, clearly labeled comparison traces for expensive models when available. A proposed comparison with no data remains a design exercise.

1. **Memory.** Use ordered event tokens for exposures, failures, gaps and prices. Predict the next legal choice and a separate return hazard. Compare aggregate logit, recency features, a recurrent model and a causal transformer. Keep the information cutoff identical. Shuffle order within comparable histories to measure its contribution.
2. **Hybrid choice.** Add a learned residual $f_\phi(H_t,a)$ to $Q_\theta(H_t,a)/\tau$ before masked softmax. Compare a frozen structural model, residual-only model and hybrid. A flexible residual can absorb a price coefficient. Hold out whole prices, constrain the residual inputs and report sensitivity before interpreting structural parameters.
3. **Generative dynamics.** Execute known balances, inventory, prices and eligibility exactly. Sample uncertain choices, skill outcomes, social events and absences. Compare one-step calibration with free-running trajectories. Force a rare but legal state and check both ledger invariants and forecast uncertainty. A model that generates impossible currency can create a reward exploit.
4. **Language.** Give players identical mechanics but different tutorial wording. Compare structured visibility flags, a frozen text encoder, a prompted LLM restricted to legal action IDs and supervised fine-tuning on choice traces. Hold out entire mechanics and paraphrase families. Test irrelevant wording and action-order permutations. Compare calibration, latency and cost with a distilled event model. Never treat generated explanations as observed motives. Keep creator-side generation of candidate patches separate from scoring them.
5. **Post-training objective.** Supervised learning on observed decisions targets imitation. Preference tuning needs labels for the actual judgment of interest. RL against simulated payoff trains an optimizer and can erase realistic mistakes. Evaluate each checkpoint on both exploit discovery and human forecast error. Include a return-conditioned policy as a control for selection on luck.

In the synthetic text lab, specify the response to wording independently of the model under test. A generated population matching its own generator proves little about players. The empirical claim requires independent behavioral outcomes.

## A research question for Roblox

**When can a model trained on past rules predict the sign and magnitude of player adaptation to a new rule, and does that improve the creator's choice?** This would extend the AI Economist agenda by testing the credibility of the follower response against interventions. Publication potential depends on novelty, data access, experimental variation and results.

- **Unit and estimand.** For each patch $j$, start with the intention-to-treat change in day-three order completion per eligible starter. For the [lifecycle benchmark](live-operations.md), define $\Delta_j$ as the change in cumulative developer revenue per randomized market over a prespecified observed horizon versus contemporaneous control. Standardize to a common initial market mix. Separate projected continuation from observed receipts. Measure first-session and later responses separately. Assign at the server level when shared inventory creates interference, with separate markets or explicit spillover analysis.
- **Comparators.** Pre-register no change, fixed heuristic, structural dynamic choice, sequence imitation, hybrid, full optimizer and a text model where language matters. Cross response family with frozen, finite and long-run adaptation wherever meaningful. Hold opportunity information and simulator budgets comparable.
- **Blind evaluation.** Fit on earlier versions, tune on separate development changes and freeze predictions before opening the test outcomes. Include a new price, a new yield, a visibility change and a content release. Reserve entire markets and updates for testing. Start with synthetic ground truth. Any later use of real experiments needs appropriate authorization. Historical product releases alone do not establish causal ground truth.
- **Score.** Report mean absolute effect error across patches, sign accuracy with an inconclusive region for noisy contrasts, interval coverage, subgroup guardrail failures and decision regret. In simulation, regret is the best feasible true outcome minus the chosen feasible outcome. Report infeasible selections separately. In field data, compare only identified alternatives and use independent evaluation to limit winner's bias. Carry assignment uncertainty through the comparison. Repeated seeds cannot substitute for independent patches.
- **Falsification.** A better next-action likelihood with worse patch predictions rejects likelihood as the selection criterion. If no adaptive model beats a fixed baseline on held-out effects, report that result and identify where predictions diverged. If methods agree within uncertainty, select the cheapest adequate model and design a more informative intervention.

A valuable first research artifact would be a blinded benchmark of policy changes, including negative results and cases where the strongest game-playing agent makes the worst forecast. See [readings G–I](literature.md) for the research lineage.
