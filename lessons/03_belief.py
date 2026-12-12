import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="03 · What does a balance of four hide?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import belief as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(3, "What does a balance of four hide?", 25),
        r"""The same two turns remain. Now each craft can fail. Earlier, both players started with two tokens and earned one per attempt regardless of success. Both have four. One succeeded twice (WW), the other failed twice (LL). Each has persistent hidden skill. High skill succeeds 90% of the time, low skill 30%. Tools affect parts per success only.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Same", "More after WW", "More after LL"], inline=True)
    ui.stack(
        r"""**Predict first**　Would you predict the same output from their next basic craft?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("prior", "Prior high skill (%)", 5, 95, 5, 50),
            ("history", "History", ["WW", "WL", "LW", "LL"]),
            ("price", "Upgrade price in tokens", 2, 6, 1, 4),
        ]
    )
    ui.stack(
        r"""### State as a sufficient statistic
The Markov assumption asks whether history adds information about the next outcome given state and action. For someone who cannot see skill, carry a belief $b=P(High\mid H)$. Conditional on skill, attempts here are independent.

$$b'=\frac{bL_H}{bL_H+(1-b)L_L}.$$

```python
b = b * 0.9 / (b * 0.9 + (1-b)*0.3)  # after a win
```

The player in this exercise has the same evidence as the analyst. If players know their skill privately, the analyst must average their choices across types.""",
        r"""### Experiment
Compare WW and LL. Swap WL for LW. Raise price above four and distinguish a masked action from an unattractive one. Use lesson 1's 10% interruption and discount 0.95.""",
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
From a 50% prior, what is the chance of high skill after two wins? Is the order of wins informative here?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Odds multiply by 3 twice, giving 9 to 1 or 90%. Next success is 84%. WL and LW have identical likelihoods because skill is fixed and shocks independent. With fatigue or learning, order could matter."""
                ),
                "Explore further": mo.md(
                    r"""Mask the remaining clock instead of skill. With only one turn, even a high-skill player should craft. A state representation needs both the posterior and the remaining horizon here."""
                ),
            }
        ),
        r"""**Take it further**　If players disappear after a failure, can we label them permanent departures? Lesson 4 changes the observation window.""",
        "*Synthetic workshop · No player data · 03 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
