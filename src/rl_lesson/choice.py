import numpy as np
from .ui import stack, metrics, lines, table


def sigmoid(x):
    return np.exp(-np.logaddexp(0, -np.asarray(x)))


def choice(tau, h, extra):
    inclusive = tau * np.logaddexp(3 / tau, -1 / tau + np.log(1 + extra))
    d = 0.95 * (1 - h)
    gaps = np.array([-4.0, -4 + 5 * d, -4 + (8 - inclusive) * d])
    return inclusive, gaps, sigmoid(gaps / tau)


def screen(temp, risk, extra):
    inc, g, p = choice(temp, risk / 100, extra)
    xs = np.arange(0, 101)
    labels = ["One turn", "Hard then noise", "Soft throughout"]
    curves = np.array([choice(temp, x / 100, extra)[2] for x in xs])
    return stack(
        metrics(
            Inclusive_value=f"{inc:.3f}", Soft_log_odds=f"{g[2] / temp:.3f}", Upgrade=f"{p[2]:.1%}"
        ),
        lines(
            xs,
            {k: 100 * curves[:, i] for i, k in enumerate(labels)},
            "Perceived interruption (%)",
            "First upgrade probability (%)",
            risk,
        ),
        table(
            ["Model", "Upgrade − craft", "P(upgrade)"],
            [(k, f"{a:+.3f}", f"{b:.2%}") for k, a, b in zip(labels, g, p)],
        ),
        f"**Soft continuation**　−4 + 0.95 × {1 - risk / 100:.2f} × (8 − {inc:.3f}) = {g[2]:+.3f}. Only crafting preserves the basic menu.",
    )
