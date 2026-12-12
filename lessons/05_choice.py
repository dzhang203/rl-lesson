import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="05 · How far ahead do players plan?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import choice as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(5, "How far ahead do players plan?", 30),
        r"""In lesson 1 a fully informed player always upgraded at 10% risk. Observed choices may be noisier. Suppose each legal action receives a private independent extreme-value taste shock, with location centered so the expected maximum has no additive constant. Return to deterministic yields and no token constraint.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Yes", "No"], inline=True)
    ui.stack(
        r"""**Predict first**　If tomorrow brings extra cosmetic upgrade choices only for basic tools, could today's upgrade rate fall?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("temp", "Taste shock scale", 0.1, 3.0, 0.1, 1.0),
            ("risk", "Perceived risk (%)", 0, 100, 5, 10),
            ("extra", "Extra final-turn variants", 0, 10, 1, 0),
        ]
    )
    ui.stack(
        r"""### Dynamic logit
For shock scale $\tau$, the inclusive value and choice odds are

$$V=\tau\log\sum_a e^{Q_a/\tau},\qquad \log(P_U/P_C)=(Q_U-Q_C)/\tau.$$

```python
V = tau * np.logaddexp(3/tau, -1/tau + np.log(1+extra))
```

Each extra choice has payoff −1 before shocks. Compare myopia, hard backward induction followed by a noisy first choice, and anticipation of shocks throughout. An upgraded player has only one final action.""",
        r"""### Experiment
Add five variants at scale 2. Compare which curves move. Reduce the scale toward zero and find the deterministic threshold again.""",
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
Why does the hard planner ignore the variants? What happens if every payoff and the scale double?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""The hard maximum of 3 and −1 remains 3 regardless of duplicates. With independent shocks, each new option raises expected maximum utility and makes keeping the basic menu more attractive. Doubling utilities and scale preserves normalized log odds."""
                ),
                "Explore further": mo.md(
                    r"""Repeated cosmetic variants may have highly correlated shocks. The apparent option value of independent duplicates illustrates a limitation of multinomial logit. A fitted temperature can also absorb variation in beliefs."""
                ),
            }
        ),
        r"""**Take it further**　Which payoff parameters can choice data identify? In lesson 6 we fit two models to the same purchase rate.""",
        "*Synthetic workshop · No player data · 05 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
