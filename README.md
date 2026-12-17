# Reinforcement learning for game economy design

**Should a creator make the first workshop upgrade cheaper?** A better tool speeds up crafting. Saving for it can also leave a player stuck before their first delivery. A bot that knows the entire economy may buy immediately. Would a new player even notice the offer?

This is an interactive course for an economist and applied ML practitioner building Roblox creator tools. Two lessons establish RL mechanics. Twelve more develop a way to estimate player responses, test those estimates against design changes, and search for better rules. All examples are synthetic. All 14 lessons run independently with uv and marimo.

## Start locally

From the repository root, run

```sh
uv sync --locked
uv run marimo run lessons/ --port 2792
```

Open the [course gallery](http://localhost:2792/) and choose [01 Upgrade](http://localhost:2792/?file=01_upgrade.py). Commit to a prediction to reveal the experiment. Use the charts and inspect the highlighted values before opening the worked answer. Reset clears the prediction and restores defaults. Lessons use local data and require no accounts or GPU. The initial environment sync downloads the Python dependencies.

For a single notebook use `uv run marimo run lessons/01_upgrade.py`. To explore its code use `uv run marimo edit lessons/01_upgrade.py`. Notebook text and controls live in [lessons](lessons/). Model calculations and visualizations live in [src/rl_lesson](src/rl_lesson/).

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

| Lesson in local gallery | Time | Source |
| --- | ---: | --- |
| [01 · Is the upgrade worth a turn?](http://localhost:2792/?file=01_upgrade.py) | 25 min | [01_upgrade](lessons/01_upgrade.py) |
| [02 · Why did my bot learn the wrong move?](http://localhost:2792/?file=02_learning.py) | 30 min | [02_learning](lessons/02_learning.py) |
| [03 · What does a balance of four hide?](http://localhost:2792/?file=03_belief.py) | 25 min | [03_belief](lessons/03_belief.py) |
| [04 · Who actually left the game?](http://localhost:2792/?file=04_attendance.py) | 30 min | [04_attendance](lessons/04_attendance.py) |
| [05 · How far ahead do players plan?](http://localhost:2792/?file=05_choice.py) | 30 min | [05_choice](lessons/05_choice.py) |
| [06 · Can perfect fits disagree about a sale?](http://localhost:2792/?file=06_identify.py) | 30 min | [06_identify](lessons/06_identify.py) |
| [07 · How many player types do we need?](http://localhost:2792/?file=07_population.py) | 30 min | [07_population](lessons/07_population.py) |
| [08 · Can old logs price a new hint policy?](http://localhost:2792/?file=08_hints.py) | 30 min | [08_hints](lessons/08_hints.py) |
| [09 · Can a transformer forecast a patch?](http://localhost:2792/?file=09_sequences.py) | 35 min | [09_sequences](lessons/09_sequences.py) |
| [10 · When can more updates make values worse?](http://localhost:2792/?file=10_values.py) | 35 min | [10_values](lessons/10_values.py) |
| [11 · Did my policy update go too far?](http://localhost:2792/?file=11_policy.py) | 40 min | [11_policy](lessons/11_policy.py) |
| [12 · Can a boost hurt someone who never buys?](http://localhost:2792/?file=12_peers.py) | 40 min | [12_peers](lessons/12_peers.py) |
| [13 · Does the creator learn faster than players?](http://localhost:2792/?file=13_planner.py) | 40 min | [13_planner](lessons/13_planner.py) |
| [14 · Should the boost ship with the update?](http://localhost:2792/?file=14_lifecycle.py) | 50 min | [14_lifecycle](lessons/14_lifecycle.py) |

## The decision the course should teach

Keep three outputs side by side throughout the course.

1. **What is possible?** Solve the game for an informed optimizer. Find dominant strategies, dead ends and exploits.
2. **What is likely?** Estimate what different players know, want and do. Check predictions on a version they did not train on.
3. **What should change?** Compare creator choices against a stated goal, including the cost of being wrong for different players.

The capstone asks whether to launch a paid boost alongside a content update. Maximize cumulative developer revenue from incumbents and future entrants, subject to player experience and economy guardrails. Include a falsifiable forecast and a proposed test. A credible recommendation may be to collect evidence before changing the game. The most important comparison is whether modeling adaptation improves forecasts of *changes* over a simple behavioral baseline.

## Reproduce and verify

Lesson 9 loads [saved probabilities](src/rl_lesson/probabilities.json) instead of retraining during interaction. Run `uv run python scripts/train_sequences.py` to regenerate them on CPU. The script seeds the data and optimizer. Results may vary slightly by hardware. Other lessons compute their results directly from small simulations or formulas.

```sh
uv run pytest -q
uv run ruff check .
uv run ruff format --check lessons src tests scripts
uv run marimo check lessons/
```

With the gallery running on port 2792 and Chrome installed, run `uv run --with playwright python scripts/check_browser.py` for an automated interaction check.

The curriculum includes optional research projects beyond the runnable exercises. For example, lesson 9 compares trained synthetic choice models and describes an LLM experiment. Lesson 12 uses small strategic games and lesson 13 differentiates a specified response rule. They do not train a large population of neural agents. See the [build log](plans/002-course.md).

## Hosted course

Open the [hosted course](https://rl.dazhang.app/) with the shared password. The lessons run in the browser. Signs of model behavior in the lessons come from synthetic data.

Cloudflare Workers serves the WebAssembly build. Workers Builds publishes pushes to `main`. In Cloudflare, the build command is `npm ci && npm run build` and `SKIP_DEPENDENCY_INSTALL` is set to `true` so the build installs only the export dependencies. To build locally, run `npm ci` and `npm run build`, then deploy it with `npm run deploy`. The build uses uv and packages the shared Python code and saved transformer predictions as a browser-compatible wheel. The Worker reads `SITE_PASSWORD` and `SESSION_SECRET` from Cloudflare secrets and checks sessions before serving lesson pages or assets.
