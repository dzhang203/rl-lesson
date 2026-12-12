import numpy as np
from .ui import stack, metrics, lines, table


def posterior(prior, history):
    trajectory = [prior]
    for success in history:
        a, b = (0.9, 0.3) if success else (0.1, 0.7)
        prior = prior * a / (prior * a + (1 - prior) * b)
        trajectory.append(prior)
    return np.array(trajectory)


def screen(prior, history, price):
    p = prior / 100
    histories = {"WW": [1, 1], "WL": [1, 0], "LW": [0, 1], "LL": [0, 0]}
    paths = {k: posterior(p, v) for k, v in histories.items()}
    b = paths[history][-1]
    prob = 0.3 + 0.6 * b
    advantage = -1 + 1.275 * prob
    return stack(
        metrics(
            High_skill=f"{b:.1%}",
            Next_success=f"{prob:.1%}",
            Decision="Ineligible" if price > 4 else "Upgrade" if advantage > 0 else "Craft",
        ),
        lines(
            [0, 1, 2],
            {k: paths[k] * 100 for k in ["WW", "WL", "LL"]},
            "Previous attempts observed",
            "Belief in high skill (%) · LW overlaps WL",
            2,
        ),
        table(
            ["History", "Tokens", "High skill", "Expected parts · basic"],
            [(k, 4, f"{v[-1]:.2%}", f"{3 * (0.3 + 0.6 * v[-1]):.3f}") for k, v in paths.items()],
            list(paths).index(history),
        ),
        f"**Last two turns**　The basic craft is risky too. Immediate upgrade forfeits 3 × {prob:.3f} expected parts and costs 1. Its future gain is 5 × 0.95 × 0.9 × {prob:.3f}. Net advantage = **{(-1 + 1.275 * prob):+.3f}** before eligibility. Tokens have no other use.",
    )
