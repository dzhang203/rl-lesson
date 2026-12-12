"""Exact forward distribution over 16 four-opportunity histories."""

import json
from pathlib import Path
from itertools import product
import numpy as np
from .choice import sigmoid
from .ui import stack, lines, table, metrics

states = np.array(list(product([0, 1], repeat=4)))
cache = Path(__file__).with_name("probabilities.json")


def truth(price):
    return sigmoid(
        -0.5 + 0.25 * states.sum(1) + 1.8 * (states[:, -1] - states[:, -2]) - 0.9 * (price - 4)
    )


def advance(mass, p):
    # Shift the history register, aggregate over the oldest action.
    stay = mass * (1 - p)
    buy = mass * p
    return np.stack([stay[:8] + stay[8:], buy[:8] + buy[8:]], axis=1).reshape(-1)


def rollout(p, t):
    mass = np.full(16, 1 / 16)
    curve = []
    for _ in range(t):
        curve.append(mass @ p)
        mass = advance(mass, p)
    return np.array(curve)


def screen(price, history, days, mode):
    data = json.loads(cache.read_text())
    i = int(history, 2)
    rows = []
    curves = {}
    for name in ["Generator", *data]:

        def get(p):
            return truth(p) if name == "Generator" else np.array(data[name][str(p)])

        q = get(price)
        r = truth(price)
        loss = -np.mean(r * np.log(q) + (1 - r) * np.log(1 - q))

        def forecast(p):
            mass = np.full(16, 1 / 16)
            result = []
            for _ in range(days):
                result.append(mass @ get(p))
                mass = advance(mass, truth(p) if mode == "Observed" else get(p))
            return np.array(result)

        y = forecast(price)
        curves[name] = 100 * y
        rows.append((name, f"{q[i]:.1%}", f"{loss:.4f}", f"{100 * (y - forecast(4)).mean():+.2f}"))
    return stack(
        metrics(
            History=history,
            Training_prices="3, 4, 5",
            Price_status="Held out" if price in [2, 6] else "In range",
        ),
        lines(
            np.arange(1, days + 1), curves, "Day", "Purchase rate (%) · population starting uniform"
        ),
        table(["Model", "P(buy | history)", "Log loss · nats", "Lift vs 4 (pp)"], rows),
        f"**Generator**　For {history}, log odds = −0.5 + 0.25 × {history.count('1')} + 1.8 × ({history[-1]} − {history[-2]}) − 0.9 × ({price} − 4).",
        "History selects the probability column only. Log loss averages over all 16 initial histories. Lift compares mean daily purchase rates over the chosen horizon. Observed mode feeds each model the generator’s distribution of prefixes. Rollout feeds back its own choices. Both integrate over paths exactly.",
    )
