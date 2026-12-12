# Reinforcement learning for game economy design

**Should a creator make the first workshop upgrade cheaper?** A better tool speeds up crafting. Saving for it can also leave a player stuck before their first delivery. A bot that knows the entire economy may buy immediately. Would a new player even notice the offer?

This is a course design for an economist and applied ML practitioner building Roblox creator tools. Two lessons establish RL mechanics. Twelve more develop a way to estimate player responses, test those estimates against design changes, and search for better rules. All examples are synthetic. There are no runnable lessons yet.

| Start here | What it contains |
| --- | --- |
| [Curriculum](docs/curriculum.md) | Fourteen sessions, experiments, equations, exit questions and research extensions |
| [Research agenda](docs/research.md) | Industry cases, AI Economist extensions, generative models and a proposed Roblox benchmark |
| [Live operations](docs/live-operations.md) | Long-run revenue, evolving cohorts, paid advantage, trading, raids and content updates |
| [Workshop economy](docs/workshop.md) | Worked example, simulator and telemetry specifications, evaluation protocol |
| [Literature review](docs/literature.md) | Reading path, evidence, limitations and implications for the tool |
| [First lesson plan](plans/001-foundations.md) | Storyboards, answer keys and acceptance tests for both introductory lessons |
| [Contributor instructions](AGENTS.md) | Teaching conventions, boundaries and implementation handoff |

## Course map

Most lessons target about 30 minutes. Later sessions run 35–50 minutes. Each has a [stopping question](docs/curriculum.md#pacing-and-stopping-points) and optional follow-ups.

| Lessons | Main decision |
| --- | --- |
| 1–2 | Solve an upgrade decision and learn its value from experience. |
| 3–5 | Determine what players observe, why they return and how they plan. |
| 6–9 | Identify tastes, fit a population and test structural, transformer and generative forecasts. |
| 10–11 | Diagnose value estimation, search, exploration and policy gradient failures. |
| 12–14 | Model social and strategic responses, learn creator policies and plan a game lifecycle. |

## The decision the course should teach

Keep three outputs side by side throughout the course.

1. **What is possible?** Solve the game for an informed optimizer. Find dominant strategies, dead ends and exploits.
2. **What is likely?** Estimate what different players know, want and do. Check predictions on a version they did not train on.
3. **What should change?** Compare creator choices against a stated goal, including the cost of being wrong for different players.

The capstone asks whether to launch a paid boost alongside a content update. Maximize cumulative developer revenue from incumbents and future entrants, subject to player experience and economy guardrails. Include a falsifiable forecast and a proposed test. A credible recommendation may be to collect evidence before changing the game. The most important comparison is whether modeling adaptation improves forecasts of *changes* over a simple behavioral baseline.
