import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="13 · Does the creator learn faster than players?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import planner as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(13, "Does the creator learn faster than players?", 40),
        r"""The creator posts a price. Players take time to respond. At the old price 4, demand was 6. Each learning step closes a fraction α of the distance to demand 10 − p. For this exercise maximize the virtual currency sink px. Next lesson replaces this proxy with developer receipts.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Yes", "No"], inline=True)
    ui.stack(
        r"""**Predict first**　At price 6, could a price increase help after one adjustment but hurt after ten?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("price", "One-off price", 1.0, 9.0, 0.25, 6.0),
            ("speed", "Player adjustment (%)", 5, 100, 5, 50),
            ("updates", "Player steps K", 0, 15, 1, 1),
            ("rate", "Creator learning rate", 0.05, 1.5, 0.05, 0.2),
            ("method", "Repeated creator rule", ["Finite", "Frozen", "Long run"]),
        ]
    )
    ui.stack(
        r"""### Differentiate through the response
The AI Economist studies a planner changing incentives while agents learn. Strip the problem down to a single response update repeated K times. For a fixed initial population,

$$x_K=6+[1-(1-\alpha)^K](4-p),\qquad \frac{d(px_K)}{dp}=x_K-p[1-(1-\alpha)^K].$$

```python
share = 1 - (1-alpha)**K
gradient = demand - price * share
```

The first term is the direct effect at current demand. The second carries the effect through players. A meta-gradient differentiates through specified learning steps. Those steps are a behavioral assumption when forecasting humans.""",
        r"""### Experiment
Keep price at 6. Move from one to ten player updates per creator round. Compare frozen, finite and long-run creator gradients in the second experiment. Raise the creator rate and look for oscillation.""",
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
Compute the slope after zero, one and infinitely many player updates at price 6 and 50% adjustment. Which price maximizes the long-run sink?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Frozen demand gives +6. After one update demand is 5, so slope = 5 − 6 × 0.5 = +2. Eventually demand is 4 and slope is −2. The settled sink is 10p − p², maximized at 5. A short-run optimizer can exploit temporary inertia and lose the gain as players catch up."""
                ),
                "Explore further": mo.md(
                    r"""A Stackelberg leader commits while anticipating a follower response. Alternating gradient updates need not find that solution. Compare training players first against simple rules with learning both sides immediately. For real people test the assumed response speeds on held-out changes."""
                ),
            }
        ),
        r"""**Take it further**　What if an update changes who enters, returns and spends? Lesson 14 asks which rollout to launch.""",
        "*Synthetic workshop · No player data · 13 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
