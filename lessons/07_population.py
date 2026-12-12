import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="07 · How many player types do we need?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import population as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(7, "How many player types do we need?", 30),
        r"""Two kinds of players see the same offer each week. Low types buy with probability 0.2 and high types with 0.8. Half are high. Compare drawing a type once per player with redrawing every week. Both explain 50% aggregate purchases.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Persistent", "Redrawn", "Equal"], inline=True)
    ui.stack(
        r"""**Predict first**　After one purchase, which model predicts more repeat purchases?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("share", "High types (%)", 5, 95, 5, 50),
            ("history", "Observed history", ["B", "BB", "BS", "SS", "BBB"]),
            ("n", "Profile count", ["20", "5", "10", "50", "100"]),
            ("price", "Continuous example · price", 2.0, 6.0, 0.25, 4.0),
        ]
    )
    ui.stack(
        r"""### A mixture over trajectories
Conditional on persistent type, weekly choices are independent. Multiply probabilities **within** the player before summing across types. With $k$ buys out of $T$ offers,

$$P(z\mid H)\propto w_z p_z^k(1-p_z)^{T-k}.$$

```python
mass = weights * p**buys * (1-p)**skips
posterior = mass / mass.sum()
```

This is the hidden skill update from lesson 3 applied to tastes. B means buy and S means skip. Only observed opportunities belong in the denominator.""",
        r"""### Experiment
Compare B, BB and BS. Change the population mix. Then select how many profiles to use for a second, continuous example below. Keep the number of players distinct from the number of taste profiles.""",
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
Compute repeat purchase after one buy at the default mix. Why can an overall rate be a poor convergence check?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Posterior high share = 0.8 × 0.5 / 0.5 = 0.8. The next purchase probability is 0.8² + 0.2² = 0.68 versus 0.5 under redraw. In the symmetric continuous example, many resolutions give exactly 50% first purchase while repeat probabilities differ."""
                ),
                "Explore further": mo.md(
                    r"""A type is persistent here, while payer status is an evolving state. Reclassifying every first buyer as a permanent high type would confuse those concepts. Simulate dormancy separately from skipping a visible offer."""
                ),
            }
        ),
        r"""**Take it further**　Could a creator use purchase histories alone to estimate a hint's impact on these types? Lesson 8 introduces intervention logs.""",
        "*Synthetic workshop · No player data · 07 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
