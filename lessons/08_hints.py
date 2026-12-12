import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="08 · Can old logs price a new hint policy?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import hints as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(8, "Can old logs price a new hint policy?", 30),
        r"""A creator randomizes a hint each round for 2,000 synthetic players. The action now belongs to the **creator**. A task succeeds with probability 0.6 with a hint and 0.2 without. A success is worth one point. No carryover or dropout here, so we can check the answer exactly.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Falls", "Stable", "Rises"], inline=True)
    ui.stack(
        r"""**Predict first**　If the new policy gives hints much more often, what happens to the effective sample size as rounds accumulate?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("logged", "Logged hint (%)", 0, 100, 5, 50),
            ("target", "Target hint (%)", 0, 100, 5, 50),
            ("steps", "Rounds", 2, 10, 1, 8),
            ("seed", "Seed", 1, 20, 1, 4),
        ]
    )
    ui.stack(
        r"""### Change the distribution of histories
Let $\mu$ be the known logging policy and $\nu$ the target. With no discount, per-decision importance sampling estimates cumulative success by weighting each reward with all choices through that round.

$$W_{it}=\prod_{k\le t}\frac{\nu(a_{ik}\mid H_{ik})}{\mu(a_{ik}\mid H_{ik})},\quad \widehat J=\sum_t\frac1N\sum_i W_{it}R_{it}.$$

```python
weights = np.cumprod(ratios, axis=1)
ess = weights.sum(axis=0)**2 / (weights**2).sum(axis=0)
```

The effective sample size (ESS) measures concentration. Validity requires consistent actions and outcomes, no hidden selection conditional on history, and support for all target choices.""",
        r"""### Experiment
Start with matching policies. Set the target to 80%, change the seed, then set the logger to zero. Compare the known simulator with the estimator and inspect the largest weight.""",
        *settings.values(),
    )
    return (settings,)


@app.cell
def _(lab, settings, ui):
    _v = settings.value
    lab.screen(**_v)
    return


@app.cell
def _(mo, prediction, ui):
    mo.stop(prediction.value is None)
    ui.stack(
        r"""### Check your reasoning
For a 50% logger and an 80% target, compute the weight for three hints in a row. Would the same weights evaluate a tool producing ten parts instead of eight?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""The weight is 1.6³ = 4.096. A changed yield alters the transition law. Reweighting hints assumes that conditional law stays fixed. A new mechanic needs an experiment or additional structural assumptions."""
                ),
                "Explore further": mo.md(
                    r"""Here the model correction is a doubly robust estimate for independent rounds. With known absence of carryover, a single-round ratio would suffice and reduce variance. With persistent effects, use sequential continuation values and their residuals. No estimator here repairs a zero-probability action."""
                ),
            }
        ),
        r"""**Take it further**　When are sampled histories useful for training a player simulator? Lesson 9 compares conditional fit with rolling the policy forward.""",
        "*Synthetic workshop · No player data · 08 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
