import numpy as np
from .upgrade import solve
from .ui import stack, lines, metrics, table


def iterate(share, shared, bootstrap, steps):
    _, craft, truth, _ = solve(0.1, 0.95, 1, 1)
    q = np.zeros(2)
    trace = [q.copy()]
    for _ in range(steps):
        targets = np.array([-1 + 0.855 * q[1] if bootstrap else truth, 8])
        grad = np.array([share, 1 - share]) * (targets - q)
        if shared:
            f = np.array([1, 2])
            grad = (grad @ f) * f
        q = q + 0.2 * grad
        trace.append(q.copy())
    return np.array(trace), craft, truth


def screen(mix, steps, representation, target):
    s = mix / 100
    shared = representation == "Shared"
    boot = target == "Bootstrap"
    q, c, u = iterate(s, shared, boot, steps)
    a, b = q[-1]
    prev = q[-2]
    y = -1 + 0.855 * prev[1] if boot else u
    diff = a - c
    return stack(
        metrics(
            Choice="Upgrade" if diff > 0 else "Craft",
            Estimate=f"{a:.3g}",
            Regret=f"{0 if diff > 0 else u - c:.3f}",
        ),
        lines(
            np.arange(steps + 1),
            {
                "First upgrade": q[:, 0],
                "Last craft": q[:, 1],
                "First upgrade truth": np.full(steps + 1, u),
                "First craft benchmark": np.full(steps + 1, c),
            },
            "Expected gradient step",
            "Estimated utility",
        ),
        table(
            ["Replay row", "Weight", "Before", "Target", "After"],
            [
                ("First upgrade", f"{s:.0%}", f"{prev[0]:.3f}", f"{y:.3f}", f"{a:.3f}"),
                ("Last craft", f"{1 - s:.0%}", f"{prev[1]:.3f}", "8", f"{b:.3f}"),
            ],
        ),
        f"**Last update**　First residual {y - prev[0]:.3f}, terminal residual {8 - prev[1]:.3f}. "
        + (
            f"Shared weight change = 0.2 × ({s:g} × {y - prev[0]:.3f} + 2 × {1 - s:.2f} × {8 - prev[1]:.3f}) = {a - prev[0]:.3f}."
            if shared
            else "Each row uses its own weighted residual."
        ),
        f"**One-step search check**　If a leaf evaluator supplies {b:.3f} for the upgraded craft, looking ahead gives −1 + 0.855 × {b:.3f} = {-1 + 0.855 * b:.3f}. Replacing the leaf with the known payoff 8 recovers {u:.3f}.",
    )


def search(budget, prior, error, seed=37):
    """Two root edges, sampled interruptions, leaf evaluator with controlled bias."""
    rng = np.random.default_rng(seed)
    priors = np.array([1 - prior, prior])
    counts = np.zeros(2, int)
    means = np.zeros(2)
    trace = []
    for step in range(budget):
        bonus = 3 * priors * np.sqrt(step + 1) / (1 + counts)
        # Visit both edges once before comparing their utility estimates.
        i = (
            int(priors.argmax())
            if step == 0
            else int(counts.argmin())
            if step == 1
            else int((means + bonus).argmax())
        )
        result = (3, -1)[i] + 0.95 * (rng.random() >= 0.1) * (3, 8 + error)[i]
        counts[i] += 1
        means[i] += (result - means[i]) / counts[i]
        trace.append((*counts, *means, i, result))
    return np.array(trace)


def search_screen(budget, prior, error):
    t = search(budget, prior / 100, error)
    x = np.arange(1, budget + 1)
    return stack(
        "### Optional · search at the first decision\nWe sample a chance branch on each visit. Start with the preferred move, then try the other. Thereafter select the larger of mean return plus 3 × prior × √(total visits + 1) / (1 + action visits). Add a controlled error only to the upgraded leaf. This is a one-decision illustration of policy-guided search.",
        lines(
            x,
            {"Upgrade visits": 100 * t[:, 1] / x, "Prior": np.full(budget, prior)},
            "Simulator calls",
            "Share (%)",
        ),
        table(
            ["Call", "Move", "Sample G", "Craft Q", "Upgrade Q"],
            [
                (
                    i + 1,
                    ["Craft", "Upgrade"][int(row[4])],
                    f"{row[5]:.2f}",
                    f"{row[2]:.2f}" if row[0] else "—",
                    f"{row[3]:.2f}" if row[1] else "—",
                )
                for i, row in enumerate(t)
                if i < 3 or i >= max(3, budget - 3)
            ],
        ),
        "The table shows the first and last calls. More visits reduce sampling noise. They cannot correct a systematically wrong evaluator. Compare visit share with the exact 0.275 advantage.",
    )
