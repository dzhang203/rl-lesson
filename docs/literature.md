# Reading guide and design rationale

This selective review asks how to turn a simulator into useful evidence for a creator. Start with B, C and G if dynamic programming is already familiar. Return to A while working through the update traces. Each section ends with a proposed comparison for this course.

## A · What does an RL algorithm estimate? Lessons 1–4 and 11

[Sutton and Barto, Reinforcement Learning, second edition](https://mitpress.ublish.com/book/reinforcement-learning-an-introduction-2) supplies the common notation. Read chapters 3–4 for the MDP and exact solution, 5–6 for sampling and bootstrapping, then 13 for policy gradients. The same value function can be computed by summing over known transitions or estimated using experience. A programmable economy often permits both. Exact solutions on small instances give a quantitative check on learning.

[Pardo et al., Time Limits in Reinforcement Learning](https://proceedings.mlr.press/v80/pardo18a.html) distinguish an actual task horizon from stopping an ongoing simulation for convenience. A deadline can make remaining time decision-relevant. At an artificial cutoff, zeroing continuation can bias values. A telemetry cutoff adds a further missing-data problem. A valid bootstrap requires an estimate of what follows.

**Compare** Solve a real two-turn deadline and truncate a longer game after two turns. The identical visible prefix can imply two different last targets.

## B · Which primitives must we recover? Lessons 5–7

[Rust, Optimal Replacement of GMC Bus Engines](https://editorialexpress.com/jrust/crest_lectures/zurcher.pdf) gives the structural analogy for a costly, durable action. At a trial parameter vector, solve the dynamic decision problem and score observed choices. The workshop version makes it easy to ask what the player knows about the next session. Misspecified beliefs can be misread as high effort cost.

[Kalouptsidi, Scott and Souza-Rodrigues, Identification of counterfactuals in dynamic discrete choice models](https://doi.org/10.3982/QE1253) separate identification of primitives from identification of a particular counterfactual. Their conditions concern specified classes of models and changes. A normalization harmless for fitting observed choices can matter under a new rule. This is especially relevant when a tool recommends a patch without needing a cardinal welfare estimate.

**Compare** Trace the set of equally good fits and project it onto both the predicted change in completion and the change in player utility. Report which conclusions depend on scale, outside option or beliefs.

## C · Does observing a policy reveal its reward? Lessons 5–6

[Cao, Cohen and Szpruch, Identifiability in inverse reinforcement learning](https://arxiv.org/abs/2106.03498) characterize reward ambiguity under entropy regularization and study additional information from different discount factors or environments. Identification depends on restrictions linking those environments. More observations of the same policy can reduce sampling error while leaving reward ambiguity intact.

[Haarnoja et al., Soft Actor-Critic](https://proceedings.mlr.press/v80/haarnoja18b) use a maximum-entropy objective for control. The soft value calculation resembles dynamic logit. Interpreting the entropy weight as a taste-shock scale requires a behavioral model. A useful regularizer for training a bot does not by itself measure human randomness.

**Compare** Hold the payoff specification fixed across price experiments, then allow one version to change offer visibility. Determine whether apparent parameter recovery survives the second regime.

## D · How should computation be shared? Lessons 7, 10 and 11

[Schaul et al., Universal Value Function Approximators](https://proceedings.mlr.press/v37/schaul15.html) condition a value function on both state and goal. Conditioning on taste parameters and game rules is our proposed extension. An altered production rule also changes dynamics, so generalization to it requires its own tests.

[Schulman et al., Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347) describe surrogate policy objectives supporting multiple optimization epochs per batch. Clipping provides a useful visual lesson on the incentive to move probability mass. It gives no assurance that recommendations remain accurate under a new economy.

[Deep Reinforcement Learning and the Deadly Triad](https://arxiv.org/abs/1812.02648) investigates instability when combining bootstrapping, function approximation and off-policy learning. [Generalized Advantage Estimation](https://arxiv.org/abs/1506.02438) connects TD residuals to policy gradients and makes the bias and variance tradeoff operational. These are the reasons to revisit TD after the tabular introduction.

**Compare** Time batched backward induction before training a shared network. At equal evaluation budgets report runtime, regret, tail error and rank reversals on held-out designs. Choose the actor only if its advantages justify sampling and tuning costs.

## E · What can historical actions support? Lesson 8

[Jiang and Li, Doubly Robust Off-policy Value Evaluation for Reinforcement Learning](https://proceedings.mlr.press/v48/jiang16.html) combine model predictions with importance-weighted corrections in sequential evaluation. Even when a logging probability is known, long histories can concentrate the weights on very few trajectories. Unmeasured selection into offers is a separate threat.

[Kumar et al., Conservative Q-Learning](https://proceedings.neurips.cc/paper/2020/hash/0d2b2061826a5df3221116a5085a6052-Abstract.html) address overestimated values in offline policy learning under distribution shift. This is useful when learning a controllable policy from a fixed dataset. Pessimism cannot supply missing evidence about how humans respond to a never-observed mechanic.

**Compare** Estimate a hint-policy value from randomized logs with known truth. Contrast a noisy but supported estimate with a design change that needs new structural assumptions or experimentation.

## F · How do we validate a simulated player? Lessons 8–9 and 14

[Automated Playtesting of Matching Tile Games](https://arxiv.org/abs/1907.06570) builds procedural personas by evolving utility functions for tree search. This provides a practical way to generate varied play styles. Their frequency in a real population remains an empirical question.

[Kristensen and Burelli, Difficulty Modelling in Mobile Puzzle Games](https://doi.org/10.1155/2024/5592373) examine combining simulation and player analytics for difficulty prediction. The most transferable idea is to treat bot outputs as features for predicting human outcomes. Linear, repeatable puzzle progression differs from open-ended economies with endogenous participation.

[Agarwal et al., Deep Reinforcement Learning at the Edge of the Statistical Precipice](https://arxiv.org/abs/2108.13264) show how uncertain benchmark conclusions can be with few runs. Their interval-based approach motivates repeated evaluation. Across-seed variation covers only one source of uncertainty here.

**Compare** On unseen versions test telemetry-only prediction, raw bot forecasts and telemetry augmented with bot statistics. Report paired change errors and uncertainty across independent versions where enough exist. A single withheld patch is a case study.

## G · How can a designer optimize against adaptive players? Lessons 12–14

[Metagame Autobalancing for Competitive Multiplayer Games](https://arxiv.org/abs/2006.04419) represents desired matchup relationships as a graph and searches for game parameters matching it. This suggests asking a creator for a target progression curve or distribution. The chosen distance function encodes how much each group matters.

[The AI Economist](https://arxiv.org/abs/2108.02755) models co-adaptation of a planner and agents in a simulated economy. It is a useful precedent for two levels of optimization. A creator choosing one static price faces a simpler search problem. Joint learning introduces training dynamics that themselves need validation.

**Compare** Evaluate a static grid under fixed, bounded and fully adaptive play. Escalate to a sequential planner only when the creator can act repeatedly and the response path matters. None of these studies establishes the correct behavioral model for a Roblox experience.

### A citation trail from the AI Economist

Read the [published taxation study](https://pubmed.ncbi.nlm.nih.gov/35507657/) alongside its [training details](https://arxiv.org/pdf/2108.02755). The planner changes incentives while workers are learning to gather, build and trade. Phased training and gradually introducing tax complexity matter because premature taxation can suppress exploration of productive activity. Try starting the workshop with high kit costs before players discover how to craft.

The four works below cite versions of the AI Economist research. They address different uncertainties and do not constitute independent replications.

| Work | What it adds | What to test here |
| --- | --- | --- |
| [Trott et al., data-driven policy design](https://arxiv.org/abs/2108.02904) | Fits a pandemic simulation to data and studies interpretable policies and robustness under perturbed parameters. Simulated improvements still depend on the response model. | Challenge a simple queue-based pricing rule with misspecified attendance and demand elasticities. |
| [Yang et al., Adaptive Incentive Design](https://ifaamas.org/Proceedings/aamas2022/pdfs/p1436.pdf) | Uses meta-gradients to account for how incentives affect agents' learning and future welfare. The designer's assumptions about learner updates matter. | Optimize against fast gradient learners, then evaluate slower imitators and bounded planners. |
| [EconAgent, ACL 2024](https://aclanthology.org/2024.acl-long.829/) | Uses LLM agents with memory and reflection in macroeconomic simulation. Plausible aggregates can arise from several micro-level mechanisms. | Match aggregate production, then test individual responses to the same price shock. |
| [LLM Economist, preprint](https://arxiv.org/abs/2507.15815) | Explores persona-conditioned workers and language-based planning. Calibrating population descriptors leaves behavioral elasticities open. | Hold the population mix fixed while varying descriptions, menus and paraphrases. |

## H · What makes RL hard in practice? Lessons 8 and 10–13

The [industry comparison](research.md#what-industry-and-games-actually-show) connects deployed recommendation, dispatch and navigation with AlphaZero and AlphaStar. Read the dispatch paper for a direct TD counterexample and AlphaZero for the distinction between learning an evaluation function and searching with it.

[Lowe et al., Multi-Agent Actor-Critic](https://arxiv.org/abs/1706.02275) use centralized critics to address learning with changing opponents. The workshop borrows the information structure for discrete actions. Scaling a critic to many players and deciding what information can be shared remain separate issues.

## I · What can behavior sequences teach us? Lessons 3, 6, 9 and 14

[Decision Transformer](https://arxiv.org/abs/2106.01345) sequences returns, states and actions for control. [You Can't Count on Luck](https://arxiv.org/abs/2205.15967) shows why realized success can select favorable noise in stochastic settings. Give the learner a reliable craft and a risky craft with a lower mean but higher maximum. Conditioning on the best outcomes can favor the worse action.

[Centaur](https://www.nature.com/articles/s41586-025-09215-4) fine-tunes a language model on human behavioral experiments. It motivates testing supervised post-training on choice histories. Transfer to a persistent game economy with strategic interaction remains an empirical question. Pair it with the two language-based economies in G and the [model comparisons](research.md#where-generative-models-earn-their-place).

## J · What changes when the game is a live service? Lessons 4, 7–8 and 12–14

[Personalized Game Design for Improved User Retention and Monetization in Freemium Games](https://business.columbia.edu/faculty/research/personalized-game-design-improved-user-retention-and-monetization-freemium-games) studies dynamic difficulty in a randomized mobile game experiment. It gives a precedent for studying design, retention and monetization together. For the workshop, separate the path through continued participation from spending conditional on playing. The latter conditions on an outcome affected by the design.

[Do Your Online Friends Make You Pay?](https://doi.org/10.1287/mnsc.2014.2081) examines peer influence through a randomized experiment. [Holtz et al.](https://doi.org/10.1287/mnsc.2020.01157) study cluster randomization and interference in marketplace pricing. Neither establishes that visible paid advantage hurts Roblox nonpayers. They motivate testing peer exposure and checking whether the randomization unit contains the relevant interactions.

**Compare** Keep a player's own earning opportunities unchanged while varying visible peer gains. Repeat with binding trade or inventory constraints. A design can have a direct purchase effect, a social spillover and a market-wide response with different signs. Report the total effect on all assigned players and separate the mechanisms only where the design allows.
