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
