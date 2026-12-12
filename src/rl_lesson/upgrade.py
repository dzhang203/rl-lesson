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
        tree(h, discount, cost, path),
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


def tree(h, discount, cost, path):
    import marimo as mo

    svg = '<svg viewBox="0 0 660 228" role="img" aria-label="Decision tree showing both first moves and their chance of interruption" style="width:100%;font:14px system-ui">'
    svg += '<text x="10" y="110" fill="currentColor">Basic</text><text x="10" y="129" fill="currentColor">2 turns</text>'
    for action, center, r, y, color in [
        ("Craft", 58, 3, 3, "#079782"),
        ("Upgrade", 170, -cost, 8, "#db6934"),
    ]:
        weight = 4 if path == action else 1.3
        svg += f'<path d="M 70 114 L 132 {center} H 150" fill="none" stroke="{color}" stroke-width="{weight}"/>'
        svg += f'<rect x="150" y="{center - 30}" width="140" height="60" rx="10" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-width="{weight}"/>'
        svg += f'<text x="220" y="{center - 5}" text-anchor="middle" fill="currentColor">{action} ({r:+g})</text><text x="220" y="{center + 17}" text-anchor="middle" fill="currentColor">Q = {r + discount * (1 - h) * y:.3f}</text>'
        for j, prob, label, value in [
            (-1, h, "Stop", r),
            (1, 1 - h, f"Craft {y}", r + discount * y),
        ]:
            end = center + 22 * j
            svg += f'<path d="M290 {center} L350 {end} H380" fill="none" stroke="{color}" stroke-width="{1 + 4 * prob}"/>'
            svg += f'<text x="390" y="{end + 5}" fill="currentColor">{prob:.0%}　{label}</text><text x="645" y="{end + 5}" text-anchor="end" fill="currentColor">G = {value:.3f}</text>'
    return mo.Html(svg + "</svg>")
