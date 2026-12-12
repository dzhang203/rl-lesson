import numpy as np
from .ui import stack, table, lines, metrics
from .choice import sigmoid


def optimize(old, rate, epochs, eps, seed, lam, clip):
    rng = np.random.default_rng(seed)
    a = rng.random(64) < old
    survives = rng.random(64) < 0.9
    base = 5.565 + 0.275 * old
    # GAE with a deliberately stale upgraded-state critic (7 instead of 8).
    leaf = np.where(a, 7.0, 3.0)
    delta = np.where(a, -1.0, 3.0) + 0.95 * survives * leaf - base
    adv = delta + lam * 0.95 * survives * (np.where(a, 8.0, 3.0) - leaf)
    z = np.log(old / (1 - old))
    records = []
    for _ in range(epochs + 1):
        p = float(sigmoid(z))
        rho = np.where(a, p / old, (1 - p) / (1 - old))
        saturated = ((adv > 0) & (rho > 1 + eps)) | ((adv < 0) & (rho < 1 - eps))
        grad = np.mean(rho * adv * (a - p) * np.where(saturated & clip, 0.0, 1.0))
        kl = old * np.log(old / p) + (1 - old) * np.log((1 - old) / (1 - p))
        records.append((p, grad, kl, saturated.mean(), 5.565 + 0.275 * p))
        z = np.clip(z + rate * grad, -25, 25)
    return np.array(records), a, rho, adv


def screen(start, rate, epochs, eps, seed, lam, method):
    old = start / 100
    records, a, r, adv = optimize(old, rate, epochs, eps, seed, lam, method == "PPO")
    p, g, kl, sat, v = records[-1]
    return stack(
        metrics(
            Upgrades_in_64=a.sum(),
            Upgrade_rate=f"{p:.1%}",
            True_return=f"{v:.4f}",
            KL_nats=f"{kl:.3f}",
        ),
        lines(
            np.arange(epochs + 1),
            {
                "Upgrade probability": 100 * records[:, 0],
                "Beyond active clip side": 100 * records[:, 3],
            },
            "Epoch on the same batch",
            "Share (%)",
        ),
        table(
            ["Action", "Count", "Mean advantage", "Ratio", "First sample advantage"],
            [
                (
                    name,
                    mask.sum(),
                    f"{adv[mask].mean():+.3f}" if mask.any() else "—",
                    f"{ratio:.3f}",
                    f"{adv[mask][0]:+.3f}" if mask.any() else "—",
                )
                for name, mask, ratio in [
                    ("Upgrade", a, p / old),
                    ("Craft", ~a, (1 - p) / (1 - old)),
                ]
            ],
        ),
        f"**Batch gradient at start**　{records[0, 1]:+.4f} vs exact true gradient {old * (1 - old) * 0.275:+.4f}. After {epochs} updates, gradient {g:+.4f}. Last step in log odds = {rate:g} × {records[-2, 1]:+.4f}.",
        "The orange curve counts samples whose gradient PPO would suppress. The unclipped method ignores that flag. KL measures drift from the old policy. Evaluation integrates fresh outcomes exactly, assuming optimal final craft.",
    )
