import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="12 · Can a boost hurt someone who never buys?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import peers as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(12, "Can a boost hurt someone who never buys?", 40),
        r"""Start with a free player's own earnings fixed. Paid peers visibly progress faster. Some people dislike the gap, others ignore it or feel inspired. Then switch to a world with direct competition or exchange. Each scenario isolates one mechanism.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Yes", "Only through scarcity"], inline=True)
    ui.stack(
        r"""**Predict first**　Could participation fall even if there is no scarcity, trading or theft?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("gap", "Paid progress advantage", 0, 10, 1, 4),
            ("visible", "Visibility (%)", 0, 100, 10, 80),
            ("case", "Scenario", ["Kits", "Trade", "Raid"]),
            ("mode", "Kits · responses", ["Simultaneous", "Staggered"]),
            ("tokens", "Trade · A tokens", 0, 3, 1, 1),
            ("consent", "Trade · B decision", ["Accept", "Decline"]),
            ("protect", "Raid · inventory secured (%)", 0, 100, 10, 50),
            ("defense", "Raid · defense", 0, 5, 1, 1),
        ]
    )
    ui.stack(
        r"""### Payoffs depend on other people
Exposure $v$ scales a gap $g$ above tolerance one. A type coefficient $\lambda$ changes the log odds of returning. This is an assumed reduced-form channel.

$$P(\text{return})=\sigma(1.4-\lambda v[g-1]_+).$$

Strategic agents also respond to each other's actions. In the kit example, against a request probability $q$ the gain from requesting is $1-1.5q$.

```python
request = (1 - 1.5 * opponent_probability) > 0
```

A Nash equilibrium requires that no player can improve by changing their own strategy alone. A fitted population need not be in equilibrium.""",
        r"""### Experiment
Hide the boost by setting visibility to zero. Then compare simultaneous and staggered kit decisions. Choose trade or raid for one direct exercise. Each lower control is labeled with the scenario it affects.""",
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
Why can a 50% request rate per player conceal wasted supply? Which comparison would isolate an indirect effect of paid progress?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Both requesting earns each −0.5 in expectation. Both waiting earns zero. Simultaneous responses alternate those outcomes. Alternating winners also request half the time but always allocate the kit. For spillovers, compare untreated players across randomly assigned peer exposure levels in isolated groups. Define payer status before treatment. Visibility alone cannot prove a fairness motive."""
                ),
                "Explore further": mo.md(
                    r"""The symmetric mixed equilibrium has q = 2/3. Check a learned population against earlier opponents as well as the latest one. With trade, changing token supply changes feasible actions. With raids, protecting one group can shift targeting to another. Test group-level outcomes and migration before aggregating."""
                ),
            }
        ),
        r"""**Take it further**　If the creator keeps adjusting prices as players respond, whose behavior settles first? Lesson 13 changes the relative speeds.""",
        "*Synthetic workshop · No player data · 12 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
