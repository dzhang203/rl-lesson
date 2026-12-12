# Sequential build log

Use the core path in the [curriculum](../docs/curriculum.md). Each stage must reuse the prior decision or failure case, expose a numerical trace, test its boundary conditions and support independent launch. Use small deterministic examples or saved results for expensive comparisons.

- [x] 3–5 · After the exact and sampled comparison, isolate hidden skill, follow-up and planning assumptions.
- [x] 6–9 · Compare observationally equivalent tastes, mixtures, intervention support and sequence predictions.
- [x] 10–11 · Hold primitives fixed and diagnose value and policy errors.
- [x] 12–14 · Introduce peers, delayed response and calendar decisions. Reconcile receipts across cohorts.

Check the rendered lessons, links, answer keys and local start instructions. Record limits and handoff below.

## Handoff

All core lessons implemented in order. Started the local gallery with `uv run marimo run lessons/ --headless --port 2792`. The Chrome interaction suite in scripts/check_browser.py passed on all 14 lessons, including prediction, slider, answer reveal and reset. The automated interactions take roughly 2–3 seconds per lesson. They do not measure learner reading or exercise time. Inspected rendered screenshots including a narrow viewport, checked local document links and ran all primary screens at control extremes.

Ran `uv sync --locked`, `uv run pytest -q` (15 passed), Ruff lint and format checks, and `uv run marimo check lessons/`. Ran the seeded CPU training script for lesson 9. The saved probabilities are sufficient for using that lesson.

The detailed curriculum is a teaching and research roadmap. The interactive course uses reduced examples for the scheduled core, including exact expected updates, a one-layer transformer, restricted games and an analytic follower. LLM post-training, full multi-agent neural training and live experiments remain research extensions. Suggested next evaluation is a timed learner walkthrough, starting with whether the lesson 1 risk threshold transfers to the unknown-kernel experiment.
