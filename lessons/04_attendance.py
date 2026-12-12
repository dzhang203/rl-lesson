import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="04 · Who actually left the game?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import attendance as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(4, "Who actually left the game?", 30),
        r"""Four cohorts of ten start on calendar days 0 through 3. Each cohort has the same first-return days (1, 1, 1, 2, 2, 3, 5, 7, later, later). You observe through calendar day 7. A player from day 3 has had only four days to return.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Overstate", "Understate", "No difference"], inline=True)
    ui.stack(
        r"""**Predict first**　Does counting every missing return as a seven-day absence overstate or understate absence?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("cutoff", "Last calendar day observed", 4, 10, 1, 7),
            ("bonus", "Utility on return", 1, 10, 1, 5),
        ]
    )
    ui.stack(
        r"""### Three different endings
A player can choose to rest, be interrupted, or reach the end of our data. Only the last is administrative censoring. Let $q_k$ be the chance of first return on day $k$ among players still absent and observed at its start.

$$q_k=d_k/n_k,\qquad S(k)=\prod_{j=1}^k(1-q_j).$$

```python
at_risk = (first_return >= day) & (follow_up >= day)
survival *= 1 - returns / at_risk.sum()
```

Pooling here assumes independent censoring. A recent cohort encountering a different release could violate that assumption.""",
        r"""### Experiment
Move the cutoff from day 7 to 5 and then 10. Inspect who contributes to the seventh risk set. The horizontal line is the naive fraction with no observed return at the chosen cutoff.""",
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
At cutoff 7, how many players tell us about the seventh-day hazard? Does zero follow-up beyond that day imply zero future utility?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Only cohort zero can reach seven days. Three players were still absent at day 7 and one returns, so the hazard is 1/3. The survival estimate drops from 30% to 20%. The deadline ends a finite bonus contract, but does not end an ongoing game."""
                ),
                "Explore further": mo.md(
                    r"""At cutoff 5 no cohort has seven days of follow-up. Flat extrapolation from the last supported day would assume no further returns. Check the known synthetic curve for a counterexample."""
                ),
            }
        ),
        r"""**Take it further**　How could a player who expects little future play resemble an impatient player? Lesson 5 adds stochastic decisions.""",
        "*Synthetic workshop · No player data · 04 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
