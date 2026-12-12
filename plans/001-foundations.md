# Milestone 1 · Two decisions under uncertainty

**Status** Design ready for review. Implementation has not started. Begin only on a future implementation request. Use the [two-turn fixture](../docs/workshop.md) and [curriculum](../docs/curriculum.md). No expanded economy, neural training or real data in this milestone.

## Lesson 1 · Is the upgrade worth a turn? (25 min)

| Time | Learner action | What the lesson should show |
| --- | --- | --- |
| 0–3 | Choose craft or upgrade before seeing values. Explain what might change the choice. | Two legal moves, immediate utility, remaining turns, chance of interruption and discount. Keep the forecast until reset. |
| 3–8 | Follow one possible path and total its return. Switch to the interrupted branch. | A two-level tree linked to a ledger of immediate, discounted and probability-weighted amounts. Distinguish one realized path from the expectation. |
| 8–13 | Fill the last-turn cells. Inspect the prefilled 50% craft policy in basic states. | A table indexed by turns and tool. Highlight the exact successor cells used. Upgraded states allow craft only. |
| 13–21 | Replace the policy average with the legal maximum. Predict the interruption threshold. | Display both action values against interruption risk, a moving marker and the algebra for their difference. |
| 21–25 | Solve a changed cost without sliders, then reveal the answer. | Explain the sign of the margin in words and preview learning with unknown probabilities. |

**Optional follow-up** Move the completion requirement from six to seven parts, then add a bonus. Which extra state variable does the player need?

**Answer key.** The last-turn basic value is 1 under the mixed policy. Its two-turn craft value is 3.855 and upgrade value is 5.84, giving 4.8475 under the mixture. Optimal continuation raises craft to 5.565. The optimal risk threshold is $1-4/(5\gamma)\approx0.157895$. At a cost of 1.5 the default upgrade value falls to 5.34. Craft wins. For zero discount, craft wins directly. Do not divide by zero in the threshold display.

## Lesson 2 · Why did my bot learn the wrong move? (30 min)

| Time | Learner action | What the lesson should show |
| --- | --- | --- |
| 0–3 | Hide the transition probabilities. Predict a return from one successful upgrade path. | Replay upgrade then craft. Its return is 6.6. Contrast with an interrupted run and the known expectation on demand. |
| 3–8 | Estimate the value of a fixed policy. Compare waiting for the return with updating after one transition. | Show Monte Carlo target and TD(0) target $r+\gamma(1-D)V(s')$ with a visible current estimate. |
| 8–17 | Change to control. Step through Q-learning in chronological order. | Highlight current cell, legal successor row, target, error, step size and new cell. Reveal one numerical substitution and the corresponding short code excerpt. |
| 17–25 | Replay the same experiences, then compare saved runs with exploration off and on. | Side-by-side visit counts, errors and first-action choice. Separate behavior policy from greedy evaluation. Show the exact benchmark as an optional overlay. |
| 25–30 | Explain a bad greedy policy and choose one diagnostic to test the explanation. | Reveal sample scarcity, premature stopping and broken terminal masks as distinct possibilities. |

**Optional follow-up** Increase interruption risk and compare action gaps across seeds with the exact gap overlaid.

**Answer key.** Initialize all legal entries at zero and use $\alpha=0.5$ for a hand trace. The successful path first updates upgrade to $-0.5$, then last-turn upgraded craft to 4. Replaying the first transition gives target $-1+0.95(4)=2.8$ and new estimate 1.15. A terminal interruption instead gives target $-1$. An on-policy Monte Carlo sample of 6.6 can differ sharply from the first bootstrap. For the live exploration experiment use fresh draws, deterministic craft-first tie breaking, uniform exploration over legal moves and a separately labeled decreasing step schedule. Replaying a success repeatedly gives a biased sample of the environment.

## Future build order and checks

- [ ] Establish the local environment and a pure transition enumerator. Check probability mass, legal masks, terminal state, time indexing and reward timing.
- [ ] Implement fixed-policy evaluation and exact backward induction. Match the answer key, boundary risks 0 and 1, zero discount and an exact tie. Check the ledger against exhaustive path sums.
- [ ] Build lesson 1. Verify the prediction survives changes, linked figures stay synchronized, and reset restores all defaults.
- [ ] Implement seeded sampling and traceable updates. Check the hand trace, an interrupted path, a deliberately high illegal-action value, and that greedy craft-first never visits upgrade from zero initialization.
- [ ] Build lesson 2. Verify single-step and replay agree, reset is reproducible, and changing a plot cannot advance learning. Show run settings alongside saved results.
- [ ] Run numerical tests, notebook checks and both lessons independently. Inspect labels, equations, keyboard controls, narrow layouts and reveal states. Record actual commands and findings below.

**Handoff.** No environment, code or lesson checks yet. The first future task is the transition enumerator and its tests. After both lessons, ask the learner to reason through a third turn without the UI before expanding the state space.
