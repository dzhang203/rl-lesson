import numpy as np
from .upgrade import solve
from .ui import stack, table, lines, metrics


def update(q, i, r, next_legal, alpha):
    target = r + 0.95 * max((q[j] for j in next_legal), default=0.0)
    old = q[i]
    q[i] += alpha * (target - old)
    return old, target, q[i]


def replay(alpha, terminal):
    q = np.zeros(5)
    records = []
    for i, r, legal in [(1, -1, [4]), (4, 8, []), (1, -1, [] if terminal else [4])]:
        records.append(("Upgrade" if i == 1 else "Craft 8", *update(q, i, r, legal, alpha)))
    return records


def train(eps, h, seed, n=500):
    rng = np.random.default_rng(seed)
    q = np.zeros(5)
    count = np.zeros(5, int)
    gaps = []

    def move(legal):
        if rng.random() < eps:
            return rng.choice(legal)
        return max(legal, key=lambda i: q[i])

    def learn(i, r, legal):
        count[i] += 1
        update(q, i, r, legal, count[i] ** (-0.65))

    for _ in range(n):
        i = move([0, 1])
        nxt = [] if rng.random() < h else ([2, 3] if i == 0 else [4])
        learn(i, [3, -1][i], nxt)
        if nxt:
            j = move(nxt)
            learn(j, [0, 0, 3, -1, 8][j], [])
        gaps.append(q[1] - q[0])
    return q, count, np.array(gaps)


def screen(step, rate, ending, eps, risk, seed):
    trace = replay(rate, ending == "Interrupted")
    _, old, y, new = trace[step - 1]
    q, count, gaps = train(eps / 100, risk / 100, seed)
    _, c, u, _ = solve(risk / 100, 0.95, 1, 1)
    return stack(
        "### Hand replay · starts from zero",
        table(
            ["Update", "Before", "Target", "After"],
            [(a, *[f"{x:.3f}" for x in vals]) for a, *vals in trace[:step]],
            step - 1,
        ),
        f"**Update {step}**　{old:.3f} + {rate:g} × ({y:.3f} − {old:.3f}) = {new:.3f}",
        "### Fresh episodes · separate from the replay\nEach episode starts with two turns. Exploration samples uniformly from legal moves. Greedy ties prefer craft. For visit number N the step size is N raised to −0.65.",
        metrics(First_upgrades=count[1], Learned_gap=f"{gaps[-1]:+.3f}", True_gap=f"{u - c:+.3f}"),
        lines(
            np.arange(1, 501, 2),
            {"Learned": gaps[::2], "Exact": np.full(250, u - c)},
            "Episode · odd numbers shown",
            "Upgrade minus craft (utility)",
        ),
        table(
            ["Turns · action", "Visits", "Estimate", "Truth"],
            [
                (a, k, f"{v:.3f}" if k else "unvisited", f"{t:.3f}")
                for a, k, v, t in zip(
                    [
                        "2 · craft",
                        "2 · upgrade",
                        "1 · craft basic",
                        "1 · upgrade",
                        "1 · craft upgraded",
                    ],
                    count,
                    q,
                    [c, u, 3, -1, 8],
                )
            ],
        ),
        "Unvisited cells retain zero in the learner. A positive gap favors upgrade. Compare several seeds before concluding the policy recovered the correct sign.",
    )
