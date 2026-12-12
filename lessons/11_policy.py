import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", app_title="11 · Did my policy update go too far?")


@app.cell
def _():
    import marimo as mo
    from rl_lesson import ui
    from rl_lesson import policy as lab

    return lab, mo, ui


@app.cell
def _(mo, ui):
    reset = mo.ui.button(label="Reset lesson", on_click=lambda count: count + 1, value=0)
    ui.stack(
        ui.header(11, "Did my policy update go too far?", 40),
        r"""Keep optimal final play fixed. The actor chooses upgrade with probability $p=\sigma(z)$. Its true return is $5.565+0.275p$. The critic supplies a baseline. It still thinks the upgraded final craft pays 7. We get 64 trajectories from the old actor.""",
        reset,
    )
    return (reset,)


@app.cell
def _(mo, reset, ui):
    _ = reset.value
    prediction = mo.ui.radio(["Yes", "No"], inline=True)
    ui.stack(
        r"""**Predict first**　Can maximizing a sampled policy surrogate lower the true return?""",
        prediction,
    )
    return (prediction,)


@app.cell
def _(mo, prediction, reset, ui):
    _ = reset.value
    mo.stop(prediction.value is None, mo.md("*Choose a prediction to open the experiment.*"))
    settings = ui.controls(
        [
            ("start", "Initial upgrade (%)", 1, 99, 1, 50),
            ("rate", "Learning rate", 0.5, 20.0, 0.5, 3.0),
            ("epochs", "Epochs", 1, 40, 1, 10),
            ("eps", "Clip width", 0.05, 0.5, 0.05, 0.2),
            ("seed", "Batch seed", 1, 40, 1, 6),
            ("lam", "Trace weight", 0.0, 1.0, 0.1, 1.0),
            ("method", "Objective", ["PPO", "Unclipped"]),
        ]
    )
    ui.stack(
        r"""### Trace an actor update
For binary action $a$ (upgrade = 1), the gradient of log probability is $a-p$. Weight by an advantage, the estimated gain over the baseline. With two turns, generalized advantage estimation gives $A=\delta_0+0.95\lambda\delta_1$, where $\delta_t=r_t+0.95V_{t+1}-V_t$. After interruption continuation and the second residual vanish. At $\lambda=1$ the stale leaf cancels.

PPO reuses the batch with ratio $\rho=\pi(a)/\pi_{old}(a)$. Maximize the average of

$$\min(\rho A,\mathrm{clip}(\rho,1-\epsilon,1+\epsilon)A).$$

```python
gradient = mean(ratio * advantage * (action-p) * active)
z += rate * gradient
```

Positive advantages flatten above the upper limit. Negative advantages flatten below the lower limit. Other terms can still move the shared logit.""",
        r"""### Experiment
Compare one epoch with 20 and raise the learning rate. Switch off clipping. Try a 1% initial upgrade rate, then return to 50% and set the trace weight to zero. Separate missing evidence from biased credit assignment.""",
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
At p = 0.5 what is the true gradient? Why can the first update already overshoot the clipping interval?""",
        mo.accordion(
            {
                "Reveal worked answer": mo.md(
                    r"""The derivative is 0.275 × 0.5 × 0.5 = 0.06875. All initial ratios are one. A large first step can cross the limit before any term saturates. PPO clipping imposes no hard bound on KL divergence. If upgrades are missing, collect broader exploration. If KL spikes, reduce the step or stop earlier."""
                ),
                "Explore further": mo.md(
                    r"""With trace weight zero the critic's one-unit error reduces the expected upgrade advantage by 0.855. Even an infinite batch can point the wrong way. Sweep the seed to distinguish variance from this bias."""
                ),
            }
        ),
        r"""**Take it further**　What happens when other players update at the same time, changing even the true return function? Lesson 12 introduces interaction.""",
        "*Synthetic workshop · No player data · 11 / 14*",
    )
    return


if __name__ == "__main__":
    app.run()
