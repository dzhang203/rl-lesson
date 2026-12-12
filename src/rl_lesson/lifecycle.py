"""Expected weekly flows, indexed by acquisition vintage and prior purchase."""

import numpy as np
from .ui import stack, metrics, lines, table

plans = ["Baseline", "Boost", "Release", "Both"]


def simulate(plan, weeks=52, pressure=0.08, week=4, market=20000, discovery=False):
    boost = plan in ("Boost", "Both")
    release = plan in ("Release", "Both")
    active = np.zeros((weeks + 1, 2))
    active[0] = [800, 200]
    dormant = np.zeros_like(active)
    dormant[0] = [500, 100]
    departed = 0
    pool = market
    records = []
    for t in range(1, weeks + 1):
        pulse = np.exp(-(t - week) / 3) if release and t >= week else 0.0
        launch = boost and t >= week
        arrivals = pool * 0.012 * (1 + 0.6 * pulse * discovery)
        pool -= arrivals
        active[t, 0] = arrivals
        back = dormant * (0.025 + 0.14 * pulse)
        dormant -= back
        active += back
        # Purchase probabilities for new, other never-paid and prior buyers.
        buy = (
            active
            * np.array([0.035, 0.20])
            * (1 + 0.5 * pulse + (0.25 + 0.40 * np.exp(-max(0, t - week) / 4)) * launch)
        )
        buy[t, 0] *= 0.5
        receipts = buy @ np.array([4.0, 6.0])
        paid = active.copy()
        paid[:, 0] -= buy[:, 0]
        paid[:, 1] += buy[:, 0]
        keep = np.minimum(
            0.98, np.array([0.83, 0.89]) + 0.07 * pulse - launch * np.array([pressure, 0.035])
        )
        retained = paid * keep
        retained[t] *= 0.85
        departures = dormant * 0.015
        departed += departures.sum()
        dormant = dormant - departures + paid - retained
        records.append(
            dict(
                revenue=receipts.sum(),
                incumbent=receipts[0],
                entrant=receipts[1:].sum(),
                active=active.sum(),
                new=arrivals,
                back=back.sum(),
                first=buy[:, 0].sum(),
                repeat=buy[:, 1].sum(),
                free=keep[0],
                pool=pool,
                mass=retained.sum() + dormant.sum() + departed + pool,
                cohorts=receipts,
            )
        )
        active = retained
    return {k: np.array([r[k] for r in records]) for k in records[0]}


def screen(horizon, week, pressure, market, discovery, focus, view, guard):
    def run(plan, p):
        return simulate(plan, 52, p, week, market, discovery == "Release lift")

    cases = {k: run(k, pressure / 100) for k in plans}
    window = slice(0, horizon)

    def total(r):
        return r["revenue"][window].sum()

    base = cases["Baseline"]
    rows = []
    scores = {}
    for k, r in cases.items():
        delta = total(r) - total(base)
        low = run(k, max(0, pressure - 4) / 100)
        high = run(k, (pressure + 4) / 100)
        worst = min(total(rr) for rr in (low, r, high)) - total(base)
        loss = max((base["free"] - high["free"])[window]) * 100
        ok = loss <= guard + 1e-8
        if ok:
            scores[k] = worst
        rows.append(
            (
                k,
                f"{total(r):,.0f}",
                f"{delta:+,.0f}",
                f"{worst:+,.0f}",
                f"{loss:.1f}",
                "Pass" if ok else "Fail",
            )
        )
    r = cases[focus]
    x = np.arange(1, 53)
    curves = {k: np.cumsum(rr["revenue"]) for k, rr in cases.items()}
    if view == "Weekly":
        curves = {k: rr["revenue"] for k, rr in cases.items()}
    elif view == "Active":
        curves = {k: rr["active"] for k, rr in cases.items()}
    i = horizon - 1
    change = total(r) - total(base)
    winner = max(cases, key=lambda k: total(cases[k]))
    return stack(
        metrics(
            Highest_receipts=winner,
            Robust_choice=max(scores, key=scores.get),
            Selected_lift=f"{change:+,.0f}",
        ),
        lines(
            x,
            curves,
            "Calendar week · cursor marks decision horizon",
            {
                "Weekly": "Weekly receipts",
                "Cumulative": "Cumulative developer receipts",
                "Active": "Active players",
            }[view],
            horizon,
        ),
        table(
            ["Plan", "Receipts", "Lift", "Worst lift", "Loss (pp)", "Guard"],
            rows,
            plans.index(focus),
        ),
        "Worst lift uses three versions of nonpayer pressure (selected value and ±4 points, floored at zero). The guard caps the largest weekly drop in the **modeled retention probability** for continuing nonbuyers before the new-player multiplier. Robust choice maximizes worst lift among passing plans. Ties favor earlier rows.",
        f"### {focus} · follow week {horizon}\n**Receipts**　4 × {r['first'][i]:.2f} first purchases + 6 × {r['repeat'][i]:.2f} repeat purchases = **{r['revenue'][i]:.2f}** (rounded inputs).",
        table(
            ["Week", "Entrants", "Reactivated", "Active", "First buys", "Repeat buys"],
            [
                (j + 1, *[f"{r[k][j]:,.1f}" for k in ("new", "back", "active", "first", "repeat")])
                for j in sorted({0, week - 1, i, 51})
            ],
            sorted({0, week - 1, i, 51}).index(i),
        ),
        lines(
            x,
            {
                "Existing at start": r["incumbent"],
                "All arrival cohorts": r["entrant"],
                "Week 1 arrivals": r["cohorts"][:, 1],
            },
            "Calendar week",
            "Weekly receipts by vintage · last line is a subset",
            horizon,
        ),
        f"**Through week {horizon}**　Existing players contributed {r['incumbent'][window].sum():,.0f} and later arrivals {r['entrant'][window].sum():,.0f}. The remaining addressable pool is {r['pool'][i]:,.0f}. Returning players keep their original cohort.",
    )
