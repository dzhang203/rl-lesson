import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="10 · When can more updates make values worse?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import values as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(10, "When can more updates make values worse?", 35),
        r"""Return to the first workshop at 10% risk. The exact first actions are craft 5.565 and upgrade 5.84. Freeze the craft benchmark. Learn only the upgrade value and its final craft successor (worth 8). Imagine an old log oversamples first moves relative to terminal outcomes.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Yes", "No"], inline=True)
    ui.stack(
        r"""**Predict first**　Can expected updates diverge even without any sampling noise?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("mix", "First move in replay (%)", 5, 100, 5, 50),
            ("steps", "Updates", 5, 120, 5, 60),
            ("representation", "Features", ["Shared", "Tabular"]),
            ("target", "First target", ["Bootstrap", "Full return"]),
        ]
    )
    ui.stack(
        r"""### A small model of shared network features
First use two separate table cells. Then tie both to a scalar weight $w$ with features 1 and 2. This misspecified approximator cannot fit both answers. It isolates a problem also faced by deep networks sharing parameters across states.

$$Q_U=w,\quad Q_F=2w,\quad Y_U=-1+0.855 Q_F,\qquad Y_F=8.$$

```python
grad = replay_weights * (targets - q)
w += 0.2 * (grad[0] + 2 * grad[1])
```

Compute targets before the update and hold them fixed while differentiating. This is a semi-gradient step. The full-return switch replaces the first target with its known expectation. Replay proportions are deliberately resampled, not a natural trajectory distribution.""",
        r"""### Experiment
Compare shared versus tabular at 50%. Set first-move replay to 95% and extend to 100 steps. Turn off bootstrapping. Which combination produces runaway values?""",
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
At first-move fraction m, what multiplies w inside the shared update direction? When does that amplify error?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""The first residual is −1 + 0.71w. Combining rows gives slope 0.71m − 4(1−m). Above 4/4.71 ≈ 84.9% this slope turns positive and the iteration multiplier exceeds one. This illustrates the deadly triad of approximation, distribution mismatch and bootstrapping. Zero decision regret can coexist with large value error."""
                ),
                "Explore further": mo.md(
                    r"""A deeper search spends simulator calls to replace uncertain leaf estimates. AlphaZero combines a policy prior and estimated values with a visit bonus proportional to prior × √(parent visits) / (1 + edge visits). Search visits then train the policy. A correct search target for an expert may predict beginners poorly."""
                ),
            }
        ),
        r"""**Take it further**　If a critic is unreliable, can we optimize action probabilities directly? Lesson 11 looks at how a critic still enters policy learning.""",
        "*Synthetic workshop · No player data · 10 / 14*",
    )
    return


@app.cell
def _(mo, prediction, ui):
    mo.stop(prediction.value is None)
    search_settings = ui.controls(
        [
            ("budget", "Simulator calls", 4, 200, 4, 40),
            ("prior", "Upgrade prior (%)", 5, 95, 5, 40),
            ("error", "Upgraded leaf bias", -3.0, 3.0, 0.5, 0.0),
        ]
    )
    ui.stack("### Try policy-guided search · optional", *search_settings.values())
    return (search_settings,)


@app.cell
def _(lab, search_settings):
    lab.search_screen(**search_settings.value)
    return


if __name__ == "__main__":
    app.run()
