import numpy as np
from .ui import stack, table, metrics, lines


def risksets(cutoff):
    # Four equal cohorts, arrivals one day apart. 99 denotes beyond seven days.
    t = np.tile([1, 1, 1, 2, 2, 3, 5, 7, 99, 99], 4)
    follow = np.minimum(7, cutoff - np.repeat(np.arange(4), 10))
    rows = []
    s = 1.0
    for k in range(1, 8):
        at = (t >= k) & (follow >= k)
        n = at.sum()
        d = (at & (t == k)).sum()
        if n:
            s *= 1 - d / n
            rows.append((k, n, d, d / n, s))
    return rows, np.mean(t > follow)


def screen(cutoff, bonus):
    rows, naive = risksets(cutoff)
    last = rows[-1]
    v = (1 - last[-1]) * bonus * 0.95
    return stack(
        metrics(
            No_return_seen=f"{naive:.0%}",
            Day_7_absence=f"{last[-1]:.0%}" if last[0] == 7 else "Unknown",
            Observed_days=last[0],
        ),
        lines(
            range(8),
            {"True absence": [100, 70, 50, 40, 40, 30, 30, 20], "Naive label": [100 * naive] * 8},
            "Days since session",
            "No return yet (%) · truth vs one cutoff label",
            last[0],
        ),
        table(
            ["Day", "At risk", "First returns", "Hazard", "Still absent"],
            [(k, n, d, f"{q:.1%}", f"{s:.1%}") for k, n, d, q, s in rows],
            len(rows) - 1,
        ),
        f"**Last observable day**　Hazard = {last[2]}/{last[1]}. A single discounted benefit of {bonus} if back by day {last[0]} is worth 0.95 × {1 - last[-1]:.2f} × {bonus} = **{v:.2f}**. The horizon changes with follow-up.",
    )
