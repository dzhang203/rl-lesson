import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="02 · Why did my bot learn the wrong move?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import learning as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(2, "Why did my bot learn the wrong move?", 30),
        r"""Yesterday we knew the interruption probability. Today the bot sees only transitions. Its first experience is upgrade (−1), survive, craft (8). At discount 0.95 the realized return is 6.6. All initial estimates are zero.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["−0.5", "3.3", "6.6"], inline=True)
    ui.stack(
        r"""**Predict first**　After updating just the first transition, what does Q-learning estimate for upgrade with step size 0.5?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("step", "Replay step", 1, 3, 1, 1),
            ("rate", "Replay step size", 0.1, 1.0, 0.1, 0.5),
            ("ending", "Third transition", ["Survived", "Interrupted"]),
            ("eps", "Exploration (%)", 0, 100, 5, 0),
            ("risk", "Fresh interruption risk (%)", 0, 100, 5, 10),
            ("seed", "Random seed", 1, 30, 1, 7),
        ]
    )
    ui.stack(
        r"""### Three ways to use experience
For a fixed policy, Monte Carlo waits for the whole return. Temporal difference learning (TD) uses the current successor estimate immediately. In the successful run their first targets are 6.6 and −1 respectively. This reuse of an estimate is called bootstrapping.

For control, Q-learning uses the **best legal** continuation even if the behavior policy explores. That mismatch makes it off-policy. With terminal indicator $D$,

$$Y=r+0.95(1-D)\max_{a'} Q(s',a'),\qquad Q\leftarrow Q+\alpha(Y-Q).$$

```python
target = reward + 0.95 * max(legal_next_values, default=0)
q += rate * (target - q)
```

The sampled ending already accounts for interruption. Multiplying by survival again would count it twice.""",
        r"""### Experiment
Step from 1 through 3. The third transition repeats the first, now with a learned successor. Change its ending. Then compare 0% and 30% exploration in a separate 500-episode run.""",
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
At step 3 with survival, compute the target and update. Why can an apparently stable greedy policy still be wrong?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""The upgraded craft estimate moved to 4. The target becomes −1 + 0.95 × 4 = 2.8. Halfway from −0.5 is 1.15. An interruption gives target −1 instead. Greedy craft keeps earning positive rewards so upgrade remains unvisited at zero. More episodes alone cannot fix missing coverage."""
                ),
                "Explore further": mo.md(
                    r"""Set risk to 20%. The true advantage is −0.2. Check the signs across seeds. Replaying only successful paths overstates continuation. Even off-policy learning needs representative transitions conditional on state and action."""
                ),
            }
        ),
        r"""**Take it further**　What if players have hidden skills and the same state label pools different transition laws? Lesson 3 tests that assumption.""",
        "*Synthetic workshop · No player data · 02 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
