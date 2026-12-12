"""Finite horizon, tool quality in {0,1}, and legal moves C and U."""

import numpy as np


def solve(h, gamma, cost, p):
    # p is probability of crafting when basic, under the fixed policy.
    d = gamma * (1 - h)
    last = p * 3 - (1 - p) * cost
    craft = 3 + d * last
    upgrade = -cost + d * 8
    return last, craft, upgrade, p * craft + (1 - p) * upgrade


def screen(risk, discount, cost, chance, path):
    from .ui import stack, metrics, table, lines

    h = risk / 100
    p = chance / 100
    last, c, u, v = solve(h, discount, cost, p)
    _, best, _, _ = solve(h, discount, cost, 1)
    gap = u - best
    x = np.arange(101)
    _, cs, us, _ = solve(x / 100, discount, cost, 1)
    r, y = (3, 3) if path == "Craft" else (-cost, 8)
    return stack(
        metrics(
            Optimal_move="Tie" if abs(gap) < 1e-9 else "Upgrade" if gap > 0 else "Craft",
            Upgrade_advantage=f"{gap:+.3f}",
            Fixed_policy_value=f"{v:.3f}",
        ),
        lines(
            x,
            {"Craft first": cs, "Upgrade first": us},
            "Interruption risk (%)",
            "Expected utility with optimal continuation",
            risk,
        ),
        f"**Follow {path.lower()} → craft.** Trace both possible paths. The first reward is paid even if play stops.",
        table(
            ["First move", "Branch", "Chance", "Return", "Weighted"],
            [
                (path, "Stop", f"{h:.0%}", f"{r:g}", f"{h * r:.3f}"),
                (
                    "↳",
                    "Continue",
                    f"{1 - h:.0%}",
                    f"{r + discount * y:.3f}",
                    f"{(1 - h) * (r + discount * y):.3f}",
                ),
            ],
        ),
        f"**One backup**　{r:g} + {discount:g} × {1 - h:.2f} × {y} = **{r + discount * (1 - h) * y:.3f}**",
        "### Work backward\nThe fixed policy randomizes in every basic state. Compare its weighted average with the optimal maximum. The upgraded tool has only one legal move.",
        table(
            ["Turns · tool", "Fixed Q(C)", "Fixed Q(U)", "Fixed V", "Optimal V"],
            [
                ("1 · basic", "3", f"{-cost:g}", f"{last:.3f}", "3"),
                ("1 · upgraded", "8", "—", "8", "8"),
                ("2 · basic", f"{c:.3f}", f"{u:.3f}", f"{v:.3f}", f"{max(best, u):.3f}"),
            ],
            2,
        ),
        "The chart assumes you act optimally **after** the first choice. Changing the fixed policy affects the table alone.",
    )
