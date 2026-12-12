import numpy as np
from .choice import sigmoid
from .ui import stack, metrics, table, lines


def mixture(w, successes, trials):
    p = np.array([0.2, 0.8])
    weights = np.array([1 - w, w])
    mass = weights * p**successes * (1 - p) ** (trials - successes)
    return mass / mass.sum(), weights @ p


def quadrature(n, price):
    # Midpoint integration over uniformly distributed latent taste.
    u = (np.arange(n) + 0.5) / n
    p = sigmoid(12 * (u - 0.5) - (price - 4) * 2)
    return np.mean(p), p @ p / p.sum()


def screen(share, history, n, price):
    w = share / 100
    post, avg = mixture(w, history.count("B"), len(history))
    prob = post @ [0.2, 0.8]
    runs = np.arange(1, 7)
    ns = [5, 10, 20, 50, 100, 10000]
    return stack(
        metrics(
            Persistent_next=f"{prob:.1%}",
            Redrawn_next=f"{avg:.1%}",
            High_type_posterior=f"{post[1]:.1%}",
        ),
        lines(
            runs,
            {"Persistent": 100 * ((1 - w) * 0.2**runs + w * 0.8**runs), "Redrawn": 100 * avg**runs},
            "Consecutive purchases from the start",
            "Probability of buying every time (%)",
        ),
        f"**Update**　After {history}, P(next purchase) = {post[0]:.3f} × 0.2 + {post[1]:.3f} × 0.8. The redrawn model forgets all previous actions.",
        "### Replace two types with a continuum\nUse equally weighted midpoints of uniform taste u on [0,1]. Log odds = 12(u − 0.5) − 2(price − 4). Repeat probability weights each type by its first purchase chance. Increase resolution until the decision is stable.",
        table(
            ["Profiles", "First purchase", "Repeat given purchase"],
            [(k, *[f"{v:.5%}" for v in quadrature(k, price)]) for k in ns],
            ns.index(int(n)),
        ),
    )
