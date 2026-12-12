import numpy as np
from .ui import stack, metrics, lines, table


def estimate(mu, nu, t, seed):
    rng = np.random.default_rng(seed)
    a = rng.random((2000, 10)) < mu
    y = (rng.random(a.shape) < (0.2 + 0.4 * a)).astype(float)
    weights = np.cumprod(np.where(a, nu / (mu or 1), (1 - nu) / (1 - mu or 1)), axis=1)
    w = weights[:, :t]
    mass = w.sum(axis=0)
    ess = mass**2 / np.maximum((w * w).sum(axis=0), 1e-20)
    value = (w * y[:, :t]).mean(axis=0)
    # Misspecified direct model. Conditional rewards here have no carryover.
    dr = 0.25 + 0.25 * nu + (w * (y[:, :t] - (0.25 + 0.25 * a[:, :t]))).mean(axis=0)
    return ess, value, dr, weights


def screen(logged, target, steps, seed):
    mu, nu = logged / 100, target / 100
    ess, y, dr, w = estimate(mu, nu, steps, seed)
    unsupported = (mu == 0 and nu > 0) or (mu == 1 and nu < 1)
    truth = 0.2 + 0.4 * nu
    return stack(
        metrics(
            Simulator_truth=f"{steps * truth:.2f}",
            Importance_sum="No support" if unsupported else f"{y.sum():.2f}",
            Corrected_sum="No support" if unsupported else f"{dr.sum():.2f}",
        ),
        "**Unsupported.** Target histories exist that the logger could never generate. The surviving weights below cannot repair that gap."
        if unsupported
        else f"**One hinted round**　Target/logged = {nu:.2f}/{mu:.2f} = {nu / mu:.3f}."
        if mu
        else "Both policies skip every hint.",
        lines(
            np.arange(1, steps + 1),
            {"Effective histories": ess, "Logged": np.full(steps, 2000)},
            "Round",
            "Effective sample size",
        ),
        table(
            ["Round", "Mean weight", "Largest", "Weighted reward", "Corrected"],
            [
                (
                    i + 1,
                    f"{w[:, i].mean():.3f}",
                    f"{w[:, i].max():.1f}",
                    *(["—", "—"] if unsupported else [f"{y[i]:.3f}", f"{dr[i]:.3f}"]),
                )
                for i in range(steps)
            ],
        ),
        f"**Model check**　The simulator gives 0.2 + 0.4 × {nu:g} = {truth:.3f} per round. A deliberately imperfect model predicts {(0.25 + 0.25 * nu):.3f}. The corrected column adds weighted observed residuals to that prediction.",
    )
