import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="06 · Can perfect fits disagree about a sale?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import identify as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(6, "Can perfect fits disagree about a sale?", 30),
        r"""A creator wants to cut a final-turn offer from 4 to 3. Everyone can afford it and sees it. Today exactly 73.106% purchase, up to rounding. Is that enough evidence? Here price directly reduces utility. This is distinct from the earlier token eligibility rule.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Yes", "No"], inline=True)
    ui.stack(
        r"""**Predict first**　With arbitrarily many observations at price 4, can you pin down the response at 3?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("price", "Candidate price", 2.0, 6.0, 0.1, 4.0),
            ("slope", "Alternative slope cost", 0.1, 3.0, 0.1, 2.0),
            ("probe", "Second price experiment", ["Sealed", "Reveal"]),
        ]
    )
    ui.stack(
        r"""### Fit the identified combination
Use lesson 5's normalized logit. The outside option is zero, taste scale is one, and the utility difference is $u-cp$. The population log odds at 4 equal one.

$$u=1+4c,\qquad P(\text{buy}\mid p)=\sigma(1+c(4-p)).$$

```python
rate = sigmoid(1 + slope * (4-price))
```

Every point on this line achieves the same expected log likelihood at price 4. Compare reference slope 1 with an alternative whose intercept is automatically refitted.""",
        r"""### Experiment
Start at price 4 and move the slope. Then set price to 3. Before revealing the randomized probe, name the assumption that allows it to identify the slope.""",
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
For cost slopes 1 and 2, which predictions survive the ambiguity?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Both fit 73.11% at 4. At 3 the log odds are 2 and 3, giving 88.08% and 95.26%. Both predict a rise, but disagree on its size. A second randomized price identifies the slope under invariant tastes, scale and exposure."""
                ),
                "Explore further": mo.md(
                    r"""A price cut can change both visibility and willingness to pay. If assignment changes the UI too, the experiment identifies the package effect. Separate the components with another arm."""
                ),
            }
        ),
        r"""**Take it further**　Would a single estimated slope describe a population of repeat buyers? Lesson 7 uses within-player persistence.""",
        "*Synthetic workshop · No player data · 06 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
