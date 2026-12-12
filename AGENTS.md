# Working in rl-lesson

Read [README](README.md) first. The current deliverable is curriculum design. Wait for an implementation request before creating runnable lessons, installing a stack or deploying anything.

| Task | Read next |
| --- | --- |
| Scope, sequencing, equations | [Curriculum](docs/curriculum.md) |
| Game mechanics, synthetic logs, calibration or evaluation | [Workshop](docs/workshop.md) |
| Evidence and research extensions | [Reading guide](docs/literature.md) |
| Industry cases, generative models and intervention benchmarks | [Research agenda](docs/research.md) |
| Cohorts, revenue, interaction mechanisms and content calendars | [Live operations](docs/live-operations.md) |
| First implementation milestone | [Foundation plan](plans/001-foundations.md) |

## Teach through decisions

- Aim for about 30 minutes per lesson and keep every required session under an hour. Follow the curriculum pacing table. Time a walkthrough including the exercise, use saved results to avoid training waits and move excess material into optional follow-ups.
- Write for an economist and practical ML scientist. Use dynamic programming, discrete choice, likelihood and experimental design as bridges. Define RL-specific terms when first used.
- Begin with a concrete creator or player decision and a prediction. Link each control to one question. Make the exact numbers behind a selected mark inspectable. End with an exercise, a revealable worked answer and a transfer question.
- Pair central equations with numerical substitution and a short matching code excerpt. Name axes, units, time conventions, legal actions and conditioning information. Distinguish a sampled outcome from its expectation.
- Keep game rules, latent player utility, observable behavior and creator objectives separate. Label claims as assumptions, synthetic findings or empirical evidence. Include a plausible failure case and a simple baseline.
- Use synthetic examples by default. Keep privileged simulator fields out of fitted features. Never add private telemetry, identifiers, credentials or internal schema details to the repository.
- Preserve the two-turn opening. Add lifecycle complexity gradually. Treat completion as an intermediate measure. The final objective is cumulative developer receipts across existing and future cohorts. Keep player utility, currency transfers and revenue distinct.
- Distinguish population heterogeneity, indirect peer effects, direct strategic interaction and designer adaptation. Test these separately. Keep synthetic persona output separate from observed human evidence.
- Diagnose solver error with known primitives and behavioral error on held-out rule changes. Budget for both. A high-return agent can serve as an exploit tester even if its behavior is implausible.

## Future implementation conventions

Follow the local neural-nets-transformers teaching format. Prefer uv, marimo and NumPy for CPU-first lessons, adding PyTorch when approximation needs it. Keep narrative, controls and plots in lessons/ and reusable mechanics, solvers and estimators under src/rl_lesson/. Put focused tests in tests/. These are proposed paths.

- Each lesson should run independently with a fixed seed and local inputs. Provide reset, step and replay where meaningful. Separate explicit simulation or fitting actions from inexpensive display changes. Mark stale results when inputs change.
- Test against enumerated examples before scaling. Check probability mass, ledger conservation including sources and sinks, action masks, timing, censoring, leakage and seeded reproducibility. Check an intentionally broken case.
- Inspect the rendered lesson and exercise its controls. Mathematical tests alone cannot validate an explanation. Record what was actually checked.
- Preserve the exact baseline as methods grow. Report solver quality and human forecast quality separately. Never interpret a simulator optimum as a measured effect on people.

Keep stable decisions in docs/ and milestone status in plans/. Use the foundation plan first. Update checkboxes and handoff notes with actual results, remaining limitations and the next action. Write later implementation plans after reviewing the prior milestone. Keep work scoped to the requested milestone.
