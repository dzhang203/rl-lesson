import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="14 · Should the boost ship with the update?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import lifecycle as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(14, "Should the boost ship with the update?", 50),
        r"""You run a workshop with 1,000 active and 600 dormant players. A boost and a content release are ready for week 4. You can ship either, both or neither. The boost converts buyers quickly but may drive other players away. Fresh content brings players back. Compare receipts across **all** cohorts, including people who have yet to arrive.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Baseline", "Boost", "Release", "Both"], inline=True)
    ui.stack(
        r"""**Predict first**　Which plan do you expect to earn the most by week 52?""", prediction
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("horizon", "Decision horizon · week", 1, 52, 1, 12),
            ("week", "Launch week", 1, 20, 1, 4),
            ("pressure", "Boost penalty · percentage points", 0, 24, 1, 8),
            ("guard", "Maximum tolerated loss · points", 0, 28, 1, 12),
            ("market", "Potential new accounts", 1000, 40000, 1000, 20000),
            ("discovery", "Acquisition", ["Fixed rate", "Release lift"]),
            ("focus", "Inspect plan", ["Both", "Baseline", "Boost", "Release"]),
            ("view", "Chart", ["Cumulative", "Weekly", "Active"]),
        ]
    )
    ui.stack(
        r"""### A stock and flow model
Each week 1.2% of the remaining market enters. Dormant accounts can return. Active nonbuyers can convert, buyers can buy again and anyone active can lapse. Reactivated accounts stay in their acquisition cohort. The model tracks expected counts, so fractional people represent probability mass.

$$J_H=\sum_{t=1}^H\sum_{c\le t}(4F_{ct}+6R_{ct}).$$

First purchases $F$ yield 4 receipt units and repeat purchases $R$ yield 6. We use no discount, no value beyond H and equal development capacity for all four plans. This is a horizon comparison, not an estimate of infinite lifetime value.

```python
receipts = first_buys * 4 + repeat_buys * 6
active_next = post_purchase_counts * retention
```

Pressure is lesson 12's peer channel expressed directly as a retention penalty. The boost's initial purchase lift fades, while retention losses persist. See **Explore further** for all rates.""",
        r"""### Experiment
Compare weeks 4, 12 and 52. Switch to weekly receipts and active population to explain any reversal. Inspect the winning plan's cohorts. Change pressure, the nonbuyer guard and the release date. Finally allow acquisition to respond to content.""",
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
Write a two-sentence recommendation at the default parameters for a 52-week decision. State which assumption could overturn it and propose a test that captures indirect effects.""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""By week 12 both earns about 10,322 versus 8,304 for release alone. By week 52 release alone reaches 40,464 versus 40,127 for both, and is more robust to pressure. Recommend testing the release alone against both. A smaller participation penalty can reverse the ranking. Randomize isolated markets, track all assigned cohorts, and predefine baseline nonpayer outcomes. If discovery crosses markets, separate measured effects from acquisition scenarios."""
                ),
                "Explore further": mo.md(
                    r"""Initial prior buyers number 200 active and 100 dormant. Let k be weeks since launch. Release intensity decays as exp(−k/3). It adds 14 points to 2.5% reactivation and 7 points to retention at launch, optionally lifting arrivals by 60% relatively. Unreturned dormant accounts depart at 1.5% weekly. Purchase rates are 3.5% for nonbuyers and 20% for prior buyers, halved for new arrivals. Multiply by one plus half the release intensity plus the boost effect 0.25 + 0.40 exp(−k/4). Effects start only when shipped. After purchases, retention starts at 83% for nonbuyers and 89% for buyers. Boost subtracts pressure and 3.5 points respectively. Multiply first-week retention by 0.85. No coefficients are measured Roblox effects."""
                ),
            }
        ),
        r"""**Take it further**　Would the same rule work in a mature game with fewer entrants? Shrink the market and test your recommendation. What would you need to observe before trusting the simulated response?""",
        "*Synthetic workshop · No player data · 14 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
