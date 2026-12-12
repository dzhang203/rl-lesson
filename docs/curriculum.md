# From player decisions to creator decisions

Aim for 30 minutes. Allow up to 50 minutes for the capstone. Each session includes a prediction, one worked equation, one interactive experiment and a short explanation from the learner. A typical 30 minutes splits into 3, 7, 15 and 5 minutes respectively.

## Pacing and stopping points

The table defines the required path through the detailed lesson notes below. Stop when the learner can answer the question in the third column. Use saved runs for expensive comparisons. Further experiments, longer exit exercises, readings and milestone gates are optional, with no prerequisites carried into the next session.

| Lesson | Minutes | Core experiment and stopping question | Optional follow-up |
| --- | ---: | --- | --- |
| 1 | 25 | Move interruption risk. Where does the optimal move switch? | Add a completion bonus |
| 2 | 30 | Replay one trajectory. Why did greedy learning miss the upgrade? | Repeat across risks and seeds |
| 3 | 25 | Reveal two histories. When does balance hide relevant information? | Solve the full belief policy |
| 4 | 30 | Move an observation cutoff. Who was incorrectly counted as churned? | Overlay releases and acquisition cohorts |
| 5 | 30 | Change planning depth. Can noise alone explain the choices? | Derive the inclusive value |
| 6 | 30 | Move the price. Why do equally good fits disagree? | Refit the structural model |
| 7 | 30 | Compare persistent and redrawn types. Which reproduces repeat behavior? | Sweep 20–100 profiles and inspect payer paths |
| 8 | 30 | Remove support for a hint. Which estimate breaks and why? | Derive the doubly robust estimator |
| 9 | 35 | Switch from observed histories to rollouts. Does the best predictor still win? | Compare post-trained language models |
| 10 | 35 | Change replay composition. Where does value error change the decision? | Step through policy-guided tree search |
| 11 | 40 | Replay PPO updates. Did exploration fail or did the policy overshoot? | Sweep advantage trace weights |
| 12 | 40 | Compare visible paid advantage with one direct interaction of choice. What changes when players respond to each other? | Try the other scenario, cross-play and centralized critics |
| 13 | 40 | Vary follower adaptation speed. When does the revenue gradient reverse? | Reconstruct planner training schedules |
| 14 | 50 | Compare the four release plans. Which wins over time and what could reverse that choice? | Full creator report and stress tests across lifecycle phases |

## How to use the course

Start with [the workshop](workshop.md). The [live operations plan](live-operations.md) introduces cohorts in lesson 4 and expands the creator objective in lessons 12–14. Each numbered section is a proposed independent lesson with a prediction, an experiment and a deliverable. Reading labels point to the [literature review](literature.md).

The economics bridge is a finite-horizon dynamic discrete choice problem. The ML bridge is a sequence of regressions whose targets depend on a policy and whose training distribution changes with behavior. Skip introductory probability, neural network mechanics and generic RL history.

Use the [industry cases and research agenda](research.md) to revisit one diagnostic question throughout. **If we replaced the solver with an oracle, would the recommendation become credible?** Reverse the test too. Give the learner the true environment and preferences, then measure how much error remains. Keep those two interventions separate.

## I. Solve a known game and learn from experience

### 1 · When should I sacrifice a turn?

Start from the two-turn example. Predict the better action before revealing the second turn. Distinguish a realized return $G_t=\sum_{k=0}^{T-t-1}\gamma^k r_{t+k}$ from its conditional expectation. The first reward arrives immediately. For $n$ turns remaining,

$$
Q_n^\pi(s,a)=\mathbb E[r+\gamma V_{n-1}^\pi(S')\mid s,a],\qquad
V_n^\pi(s)=\sum_a\pi_n(a\mid s)Q_n^\pi(s,a).
$$

Swap the weighted average for a maximum over legal actions and work backward to solve for optimal play. Toggle between a fixed policy and re-optimization. Select a branch to see its probability, utility and contribution. **Exit** Derive the switch point, then give a case where creator success and player value disagree. Reading A.

### 2 · What can one transition teach?

Hide the kernel. Predict the direction of the next update. Compare a full Monte Carlo return, a sampled TD target for a fixed policy and a Q-learning control target. For terminal flag $D$,

$$
Y=r+\gamma(1-D)\max_{a'\in A(s')}Q(s',a'),\quad
Q(s,a)\gets Q(s,a)+\alpha[Y-Q(s,a)].
$$

Replay a fixed trajectory one update at a time, then vary exploration across runs. Inspect visit counts next to errors against the exact solution. **Exit** Explain why greedy play can fail to discover upgrade, and which samples remain useful when the target policy changes. Reading A. [Both storyboards](../plans/001-foundations.md) include numerical checks.

**Gate** Reproduce the action switch by hand and diagnose a wrong learned policy from its trace.

## II. Specify what players can know and do

### 3 · Is the event log a state?

Introduce tokens, daily sessions and a clock. Show two histories ending at the same balance. Ask whether the same action should have the same distribution of outcomes. The Markov claim is $P(x'\mid H_t,a)=P(x'\mid x_t,a)$ for a sufficient representation of history. With hidden skill track a belief

$$
b_{t+1}(z)\propto P(o_{t+1}\mid H_t,a_t,z)b_t(z).
$$

Mask skill, reveal two craft outcomes and update the posterior. Compare an oracle, a balance-only rule and a belief policy. Add a deadline to expose time aliasing. **Exit** Draw the information available to each actor at choice time and propose a held-out test for missing history. Reading A.

### 4 · Did the player quit, pause or disappear from observation?

Separate voluntary rest, random interruption, absence, permanent exit and administrative cutoff. For first return after a session let $q_k$ be its day-$k$ hazard conditional on no earlier return. Then $P(T>k)=\prod_{j=1}^k(1-q_j)$. An observed return on day $k$ contributes $P(T>k-1)q_k$ and censoring after day $k$ contributes $P(T>k)$ under independent censoring.

Move the data cutoff across a fixed calendar of events. Contrast naive churn labels with risk sets and show how the resulting continuation estimate shifts the upgrade decision. Toggle action-dependent interruptions. Switch from session time to calendar weeks and overlay a content release on two acquisition cohorts. Separate new arrivals from reactivation. **Exit** State which transitions have zero continuation, which require modeling, and why discounting and survival can be confounded. Reading A.

### 5 · How far ahead do players plan?

Compare a deterministic optimizer, one-step lookahead and a stochastic dynamic logit. With independent extreme-value shocks centered to remove the common location term, scale $\tau>0$ and deterministic choice-specific values $Q$ including expected future inclusive value,

$$
V(s)=\tau\log\sum_{a\in A(s)}e^{Q(s,a)/\tau},\qquad
\pi(a\mid s)=e^{(Q(s,a)-V(s))/\tau}.
$$

Change planning depth, perceived success and noise separately. Compare soft backward induction with adding noise only to an already solved hard policy. Reveal how a future menu changes current choices. **Exit** Derive log odds, identify a scale normalization and explain why a fitted temperature may absorb omitted information. Readings B and C.

**Gate** Submit a timing diagram, observation map, utility specification and an explicit alternative explanation for apparent impatience.

## III. Learn a population and evaluate counterfactuals

### 6 · Can two explanations fit perfectly and recommend different prices?

Fit a masked multinomial logit baseline and a structural model with a nested Bellman solve. With transition law estimated separately, maximize $\ell(\theta)=\sum_{i,t}\log\pi_\theta(a_{it}\mid H_{it},d_i)$. Profile one parameter while refitting another. Compare the resulting ridge with the precision of the design prediction.

Use a final-turn offer with normalized utility difference $\Delta=u-cp$. At $p=4$, $(u,c)=(5,1)$ and $(9,2)$ both imply $\Delta=1$. At $p=3$ they imply 2 and 3. Reveal the two demand curves only after fitting. This isolated example assumes a direct price cost. Return to the workshop and compare a liquidity constraint with an effort cost. **Exit** Propose variation that separates the models and one prediction that survives ambiguity. Readings B and C.

### 7 · How many player types do we need?

Contrast persistent tastes with initial wealth, transitory shocks and learning. For type weights $w_z$ and a full trajectory likelihood $L_i(z)$ including type-dependent transitions and attendance,

$$
\ell=\sum_i\log\sum_z w_z L_i(z),\qquad
P(z\mid H_{it})\propto w_z L_{i,\text{prefix }t}(z).
$$

Switch between drawing a type once per player and once per action. Match aggregate purchase rates and compare repeat behavior. Fit a small mixture, then approximate a continuous distribution with 20–100 weighted draws. Plot error and runtime against draw count across seeds. Cross engagement with payer status. Compare a new → casual → spender path with direct conversion, nonpaying regulars and lapsed payers. **Exit** Choose a resolution based on stability of the design ranking and subgroup tails. Explain why a persistent latent type cannot be inferred from one aggregate share. Readings B and D.

### 8 · Which questions can logs answer?

Give the creator a randomized hint policy $\mu$ and evaluate another hint policy $\nu$ under unchanged game rules. Here $a$ denotes the creator's hint, and $R$ the creator outcome. For per-decision importance sampling use

$$
\widehat J(\nu)=\frac1N\sum_i\sum_t\gamma^t R_{it}
\prod_{k=0}^t\frac{\nu(a_{ik}\mid H_{ik})}{\mu(a_{ik}\mid H_{ik})}.
$$

Compare with direct simulation and a doubly robust estimator. Plot weight concentration by horizon and $ESS=(\sum_i W_i)^2/\sum_i W_i^2$ at each step. Remove support for one hint. Then ask for a new production yield. **Exit** Explain the need for consistency, sequential exchangeability and support. Identify why hint weights alone cannot evaluate an unseen transition rule. Readings E, F and H. Preview reading J by asking what changes when an untreated friend sees the hint.

### 9 · Can a sequence model simulate a player after a patch?

Show two players with identical counts and opposite sequences of failures and successes. Predict who upgrades. Encode each opportunity using only its visible menu, rules, timing and past events. Fit a masked choice model with aggregates, a small causal transformer and a hybrid that adds a history-dependent residual to structural choice logits. For observed decisions the imitation loss is

$$
\mathcal L_{\rm BC}=-\sum_{i,t}\log p_\phi(a_{it}\mid H_{it},d_i).
$$

**Main experiment** Toggle order, shuffle history and switch from observed prefixes to free-running rollouts. Keep the same attendance model and execute sampled legal actions through the actual rules. Plot log loss, calibration, the distribution of time to upgrade and error in the completion change by day. Include a regime where counts suffice. Can a better next-action model make a worse design recommendation?

**Extension** Replay the [generative model comparison](research.md#where-generative-models-earn-their-place). Mask future purchases and release dates unknown to the player. Compare a text-conditioned policy before and after supervised post-training with the event model. Then condition on high realized returns in a stochastic craft task. Identify which apparent successes were just lucky. **Exit** Name a case where text adds information, a case where order adds information and a case where neither identifies a new rule's effect. Reading I.

**Gate** Freeze a forecast on a development patch, uncertainty decomposition and list of unsupported contrasts. Keep a separate final patch sealed through lesson 13. If a simple model wins, carry it forward.

## IV. Diagnose optimization with the behavioral model held fixed

### 10 · When does a learned value need search?

First batch exact dynamic programs over type and design. Then expand inventory until enumeration becomes costly. Compare separate tables with a shared $Q_\phi(s,a,z,d)$ trained on Bellman targets from a frozen parameter snapshot $\bar\phi$,

$$
\mathcal L(\phi)=\mathbb E[(Q_\phi(s,a,z,d)-\operatorname{stopgrad}(Y_{\bar\phi}))^2].
$$

Use simulated transitions, legal masks and disjoint held-out types and rules. Show replay composition, target lag and a heatmap of exact regret $V^*-V^{\pi_\phi}$ on the small game. Test a rare type where pooling hurts. A type input is permissible for a conditional simulator solve. An analyst predicting a real player must integrate over plausible types.
**Main experiment** Increase the fraction of replay collected by an obsolete policy. Cross it with bootstrapping on/off and tabular/shared representation. Inspect value magnitudes, held-out Bellman errors, start-state regret and the first patch ranking that flips. Explain the risk of combining off-policy samples, approximation and bootstrapping even if this run stays stable.

**Search extension** Follow one policy-guided tree search. Display prior $P$, action visits $N$, mean backed-up value $Q$ and the selected edge under

$$
\arg\max_a\left[Q(s,a)+cP(a\mid s)\frac{\sqrt{\sum_b N(s,b)}}{1+N(s,a)}\right].
$$

Initialize with a prior-guided visit. Sample chance events from the kernel. Back up discounted utility and compare the root visit distribution with the original prior. Vary search budget and corrupt a leaf value. Contrast AlphaZero's use of visits as policy targets and game outcomes as value targets with a Q-learning target. **Exit** Plot regret against simulator calls for greedy, search and exact planning. Explain why a human forecast may deteriorate with more search. Readings D, F and H.

### 11 · When is direct policy optimization worth it?

Compare a masked categorical actor with the value-based solver. For finite discounted return a trajectory gradient estimate uses

$$
\widehat g=\sum_t\gamma^t\nabla_\psi\log\pi_\psi(a_t\mid s_t)
\left[G_t-V_\omega(s_t)\right].
$$

Freeze the baseline during the actor step. Trace one logit update, compare variance with and without a baseline, then substitute a bootstrapped advantage and inspect bias. Compare exact and sampled gradients in the small game. Use a delayed completion bonus to make credit assignment visible. Sweep the generalized advantage estimator's trace weight $\lambda$ on the same rollouts,

$$
\delta_t=r_t+\gamma(1-D_t)V(s_{t+1})-V(s_t),\qquad
\widehat A_t=\sum_{l=0}^{T-t-1}(\gamma\lambda)^l\delta_{t+l}.
$$

**Main experiment** Optimize the PPO surrogate on a saved on-policy batch. For action probability ratio $\rho=\pi_\psi(a\mid s)/\pi_{\rm old}(a\mid s)$ compare both signs of advantage in

$$
\min\{\rho\widehat A,\operatorname{clip}(\rho,1-\epsilon,1+\epsilon)\widehat A\}.
$$

Move the learning rate and number of epochs. Link clipping fraction, policy KL divergence, entropy, critic error and fresh evaluation return. Contrast an agent that never explores a delayed payoff with one that finds it and forgets it after an oversized update. **Exit** Pick the next diagnostic and intervention for each trace. Show why clipping does not impose a hard KL bound. Readings A and D.

**Gate** With the true simulator and payoffs supplied, distinguish sparse exploration, unstable updates and value error. Repeat at equal environment budgets over independent seeds. Report inference cost separately.

## V. Interacting players and adaptive creators

### 12 · When do other players change the answer?

Start with a paid boost that changes visible relative progress while leaving everyone else’s inventory untouched. Predict the direction of spillovers for a fairness-sensitive type and an aspirational type. Then introduce a limited shared supply of upgrade kits. First hold other players fixed. Next let everyone respond to scarcity. Under a declared payoff and information structure measure unilateral gain

$$
\epsilon_i=\max_{\pi'_i}J_i(\pi'_i,\pi_{-i})-J_i(\pi_i,\pi_{-i}).
$$

Use an enumerated strategy set and label the result restricted. Plot best responses, queues and price sensitivity under simultaneous and staggered updates. Vary market size independently of the number of types.
**Optional strategy lab** Use the [two-player kit game](workshop.md#shared-kits-and-adaptive-prices) to induce cycling. Save opponents at different checkpoints and cross-play the policies in a payoff matrix. Compare latest-only training with sampling from an archive. Evaluate against a held-out best response. Distinguish a stable mixture from a single robust policy.

**Main experiment** Pair the visibility example with either trading or raids from the [three interaction experiments](live-operations.md#three-interaction-experiments). Save the other for later. In a trade, track both inventories and trade tokens through settlement. In a raid, trace the defensive best response and losses displaced onto other players. Compare those direct effects with a visibility-only spillover. For each, name the exposure, strategic response and appropriate randomization unit.

**Scaling extension** Compare independent learners with centralized training and decentralized execution. Give the critic joint context and each actor only its local history. Audit a deliberately leaked opponent action. Replace individual opponents by an aggregate demand signal, then add a dominant trader to challenge that approximation. Track per-type gains and congestion as population size grows. **Exit** Explain why a central critic cannot guarantee equilibrium or realistic adaptation. Readings G, H and J.

### 13 · What if the creator learns while players adapt?

Start with a precommitted price schedule. Change to a creator who observes yesterday's aggregate queues and posts today's price before choices. Separate commitment to a rule from repeated re-optimization. Let $\eta$ parameterize the creator rule, $\theta$ collect player policies and $U$ denote one joint learning update. For a differentiable approximation,

$$
\theta_{k+1}=U(\theta_k,\eta),\qquad
\frac{dW(\eta,\theta_K)}{d\eta}
=\partial_\eta W+(\nabla_\theta W)^\top\frac{d\theta_K}{d\eta}.
$$

**Main experiment** Reveal the direct and response terms on the [worked example](workshop.md#shared-kits-and-adaptive-prices). Then vary the ratio of player to creator updates and compare frozen, partially adapted and re-solved followers. Plot the path of prices, demand and welfare. Reset from different priors and test a slower learning population. A finite update path need not select a Stackelberg equilibrium. Transfer the calculation to a creator choosing a content calendar. Contrast a post-update spike in purchases with delayed exhaustion, reactivation and new arrivals.

**Extension** Reconstruct the AI Economist training curriculum using saved comparisons of player pretraining, alternating updates and simultaneous learning. Compare a black-box search with differentiating through a specified player update. For discrete menus use enumeration or simulation, and mark any smooth relaxation. **Exit** Diagnose an apparent win that disappears after the followers catch up. Identify whose learning rule must be known for a meta-gradient to have a behavioral interpretation. Reading G.

### 14 · Which live operations plan maximizes lifetime game revenue?

Use the [two-week revenue reversal and full capstone](live-operations.md#the-creator-objective). Predict whether a paid boost should ship with new content. Trace one cohort from acquisition through casual play, first payment, repeat spending, dormancy and possible return. Include players who never pay. Then add incumbents and future entrants. Toggle the forecast horizon and remaining market size.

**Main experiment** Compare no change, boost only, update only and both. Link the release calendar to revenues by cohort, active population, payer transitions and player experience. Separate a pulling-forward of purchases from incremental revenue. Compare expected revenue with a robust decision across plausible response models $m$, feasible policies $\eta$ and baseline $\eta_0$,

$$
\max_\eta\min_m[J_m(\eta)-J_m(\eta_0)]
\quad\text{subject to}\quad g_{jm}(\eta)\le 0\quad\forall j,m.
$$

Predeclare content capacity, early exit, newcomer access, nonpayer experience and economy stability constraints. Finish with a two-sentence recommendation and one uncertainty.

**Optional research exercise** Compare fixed and adaptive schedules at launch, maturity and decline. Separate short-run measured effects from tail projections. Test visibility, trade and raid scenarios individually. Use the [research protocol](research.md#a-research-question-for-roblox), fresh seeds and a sealed final intervention.

**Exit** Deliver the [creator report](live-operations.md#final-decision-exercise) and propose an experiment that distinguishes direct conversion gains from losses among untreated peers. Readings F, G and J.

**Gate** Diagnose a bad recommendation by varying the solver, behavioral assumptions, interaction model, evidence support and lifecycle horizon separately. Identify the smallest comparison that could change the decision.

## Research path after the core

- **Poor transfer across patches** Compare choice models, history encoders and inverse RL under the same held-out interventions. Test whether several environments narrow the range of predicted changes.
- **Expensive design search** Benchmark constrained Bayesian optimization against grid and random search at equal simulator budgets. Keep independent final evaluation. Test whether the adaptive policy still earns its complexity after accounting for response lags.
- **Strategic economies** Compare fixed populations, empirical games and learning dynamics against market-level observations. Model trade and interference before attempting large-scale multi-agent training.
- **Sparse historical interventions** Design a small information-gathering experiment where plausible models disagree most, subject to player safeguards. Refit and repeat.

Defer a standalone RLHF course, large benchmark suites and algorithm surveys. Include an advanced method when it addresses an observed failure and can beat a clearly stated comparator.
