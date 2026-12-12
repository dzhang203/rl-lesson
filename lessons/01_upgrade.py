import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="01 · Is the upgrade worth a turn?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import upgrade as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(1, "Is the upgrade worth a turn?", 25),
        r"""Two turns left in the workshop. Crafting delivers **3 parts** now. Upgrading takes a whole turn, costs **1 utility** and raises future output to **8 parts** per craft. Each part is worth one utility. There is no salvage value. You cannot upgrade twice.

An interruption ends play after the first move with probability 10%. A future unit is worth 0.95 today.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Craft", "Upgrade", "Tie"], inline=True)
    ui.stack(
        r"""**Predict first**　Which move has higher expected utility, even if the run might end early?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("risk", "Interruption risk (%)", 0, 100, 1, 10),
            ("discount", "Discount per turn", 0.0, 1.0, 0.05, 0.95),
            ("cost", "Effort cost", 0.0, 4.0, 0.5, 1.0),
            ("chance", "Fixed policy · craft when basic (%)", 0, 100, 5, 100),
            ("path", "Trace", ["Upgrade", "Craft"]),
        ]
    )
    ui.stack(
        r"""### From a path to a policy
This is a finite Markov decision process. The state records remaining turns and tool quality. A policy specifies probabilities over legal actions. A realized return is $G=r_0+\gamma r_1$ with zero second reward if interrupted. The action value $Q$ averages returns conditional on the first move. The state value $V$ also averages over that move.

$$Q_n^\pi(s,a)=r(s,a)+\gamma(1-h)V_{n-1}^\pi(s'),\quad V_n^\pi(s)=\sum_a\pi(a\mid s)Q_n^\pi(s,a).$$

Here $s'$ is the surviving state and $V_0=0$. Replace the policy average with a legal maximum at each step for optimal control. This is Bellman backward induction.

```python
upgrade = -cost + discount * (1 - h) * 8
```""",
        r"""### Experiment
Move risk from 10% to 20%. Find the crossing. Trace a path and then lower the fixed policy's craft probability to 50%. Which first move loses value under a poor continuation policy?""",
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
At the defaults, solve for the risk threshold. Then increase cost to 1.5 without moving the slider. What should happen?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""Upgrade minus craft gives $-4+5(0.95)(1-h)$. The switch occurs at $h=1-4/4.75\approx15.79\%$. At 10% risk the two values are 5.84 and 5.565. Raising cost by 0.5 reduces upgrade to 5.34. Craft wins. With a 50% craft policy the final basic value is 1, so the fixed first craft value falls to 3.855."""
                ),
                "Explore further": mo.md(
                    r"""Track cumulative parts for the bonus. Without a bonus, changing a reporting threshold changes measured completion but leaves the player's payoffs unchanged. At zero discount, only immediate rewards matter."""
                ),
            }
        ),
        r"""**Take it further**　Both surviving paths complete six parts. Only one completes seven. What must enter the state if the creator awards a bonus at seven? In lesson 2 we hide the probabilities.""",
        "*Synthetic workshop · No player data · 01 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
