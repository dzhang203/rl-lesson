import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="09 · Can a transformer forecast a patch?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import sequences as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(9, "Can a transformer forecast a patch?", 35),
        r"""A consumable boost can be bought daily. Each 1 is a purchase, each 0 a skip, oldest first. A 0101 player and a 0110 player bought twice. Yesterday's action differs. We trained on 200 synthetic decisions per four-bit history at each of prices 3, 4 and 5.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Count logit", "Transformer", "Hybrid", "Need a test"], inline=True)
    ui.stack(
        r"""**Predict first**　Which model would you trust most at a price never offered in training?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("price", "Daily price", 2, 6, 1, 4),
            ("history", "Inspect window", ["0101", "0110", "0000", "1111"]),
            ("days", "Days", 2, 20, 1, 10),
            ("mode", "Prefixes", ["Observed", "Rollout"]),
        ]
    )
    ui.stack(
        r"""### Imitation versus simulation
The count logit sees purchase count and price. A one-layer causal transformer with three heads sees position, actions and price. A hybrid uses the same attention architecture for history but imposes the **true** price coefficient externally. This deliberate information advantage tests what an accurate restriction buys us.

$$\mathcal L=-\mathbb E[\log p_\phi(a_t\mid H_t,p)],\quad m_{t+1}(h')=\sum_{h,a}m_t(h)\pi(a\mid h,p)1\{shift(h,a)=h'\}.$$

```python
next_buy_mass = mass * p_buy
# Drop the oldest bit and append the new action
```

Training uses observed prefixes. Simulation repeatedly shifts the four-bit window. Only the 16 possible windows need tracking. The saved predictions come from scripts/train_sequences.py.""",
        r"""### Experiment
At price 4 compare the two histories. Move to price 2 and toggle observed versus rollout. Look for a model that captures order but misses the size of a price effect. Read the log loss separately from aggregate lift.""",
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
Why can the count model get the average right at price 4 yet fail an individual forecast? What assumption makes the hybrid unusually strong?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""At price 4 both histories have count two. The true logits are +1.8 and −1.8, so probabilities are about 86% and 14%. Averaging can cancel errors. At price 2 the generator approaches 88% by day ten. The hybrid knows the correct −0.9 price effect. That advantage would have to be earned on independent data."""
                ),
                "Explore further": mo.md(
                    r"""If a tutorial changes, compare a text encoder, a prompted LLM and a supervised post-trained model on unseen paraphrase families. Restrict outputs to legal actions. Distinguish imitation from training for maximum reward. A return-conditioned generator can also select lucky outcomes of a risky craft that no player could control."""
                ),
            }
        ),
        r"""**Take it further**　If an optimizer sees biased predictions, what can go wrong when it selects the highest estimated value? Lesson 10 tests this with known payoffs.""",
        "*Synthetic workshop · No player data · 09 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
