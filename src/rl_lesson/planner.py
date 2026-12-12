import numpy as np
from .ui import stack, metrics, table, lines


def counter(p, alpha, k):
    share = 1 - (1 - alpha) ** k
    x = 6 + share * (4 - p)
    return x, p * x, x - p * share


def adapt(alpha, k, rate, method, rounds=15):
    p, x = 4.0, 6.0
    rows = []
    for t in range(rounds):
        share = 1 - (1 - alpha) ** k
        x += share * (10 - p - x)
        g = {"Frozen": x, "Finite": x - p * share, "Long run": 10 - 2 * p}[method]
        rows.append((p, x, p * x, p * (10 - p), g))
        p = np.clip(p + rate * g, 1, 9)
    return np.array(rows)


def screen(price, speed, updates, rate, method):
    a = speed / 100
    xs = np.linspace(1, 9, 81)
    x, w, g = counter(price, a, updates)
    r = adapt(a, updates, rate, method)
    return stack(
        metrics(
            Demand=f"{x:.2f}",
            Direct_term=f"{x:+.2f}",
            Response_term=f"{g - x:+.2f}",
            Total_slope=f"{g:+.2f}",
        ),
        lines(
            xs,
            {
                "Frozen": 6 * xs,
                "Finite response": counter(xs, a, updates)[1],
                "Fully adapted": xs * (10 - xs),
            },
            "Committed price",
            "Tokens sunk · single price change",
            price,
        ),
        f"**At price {price:g}**　{price:g} × {x:.3f} = {w:.3f} tokens. Slope = {x:.3f} − {price:g} × {1 - (1 - a) ** updates:.3f} = {g:+.3f}.",
        "### A creator who keeps updating\nRestart at price 4 and demand 6. Each round players adjust for K steps. The creator then adds learning rate × chosen slope to price, clipped to [1,9]. Finite differentiates only through this round, holding incoming demand fixed. Long run assumes full adjustment.",
        lines(
            np.arange(1, 16),
            {"Realized": r[:, 2], "If held forever per round": r[:, 3]},
            "Creator round",
            "Token sink by round",
        ),
        table(
            ["Round", "Price", "Demand", "Slope used", "After settlement"],
            [
                (i + 1, f"{r[i, 0]:.2f}", f"{r[i, 1]:.2f}", f"{r[i, 4]:+.2f}", f"{r[i, 3]:.2f}")
                for i in [0, 1, 2, 7, 14]
            ],
        ),
        "The last column evaluates the posted price after complete player adjustment. Compare it with the transient peak. No developer receipts are implied by these tokens.",
    )
