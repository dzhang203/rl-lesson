import numpy as np
from .choice import sigmoid
from .ui import stack, lines, metrics, table


def demand(price, c):
    return sigmoid(1 + c * (4 - price))


def screen(price, slope, probe):
    x = np.linspace(2, 6, 81)
    rates = [demand(price, c) for c in (1, slope)]
    rows = []
    for c in (1, slope):
        q = demand(4, c)
        b = demand(3, c)
        rows.append(
            (
                f"{1 + 4 * c:g}",
                f"{c:g}",
                f"{q:.2%}",
                f"{b:.2%}" if probe == "Reveal" else "sealed",
                f"{100 * (demand(price, c) - q):+.2f}",
            )
        )
    items = [
        metrics(
            Reference=f"{rates[0]:.1%}",
            Alternative=f"{rates[1]:.1%}",
            Difference_pp=f"{100 * (rates[1] - rates[0]):+.2f}",
        ),
        lines(
            x,
            {"Reference": 100 * demand(x, 1), "Alternative": 100 * demand(x, slope)},
            "Posted price",
            "Purchase probability (%)",
            price,
        ),
        table(["Intercept", "Slope cost", "At 4", "At 3", "Change (pp)"], rows),
        f"**Same historical index**　{1 + 4 * slope:g} − {slope:g} × 4 = 1. At {price:g} this becomes {1 + slope * (4 - price):.3f}.",
    ]
    if probe == "Reveal":
        grid = np.linspace(0.1, 3, 80)
        actual = demand(3, 1)
        est = demand(3, grid)
        loss = actual * np.log(actual / est) + (1 - actual) * np.log((1 - actual) / (1 - est))
        items.extend(
            [
                "**New evidence**　Randomly posted price 3 yields 88.08% purchases in the synthetic population. The reference model generated these data.",
                lines(
                    grid,
                    {"Only price 4": grid * 0, "Additional price 3": loss},
                    "Slope cost · intercept refitted to match price 4",
                    "Excess expected negative log likelihood per decision (nats)",
                    slope,
                ),
            ]
        )
    return stack(*items)
