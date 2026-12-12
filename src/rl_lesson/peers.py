import numpy as np
from .choice import sigmoid
from .ui import stack, metrics, lines, table


def retention(exposure, gap, sensitivity):
    return sigmoid(1.4 - sensitivity * exposure * np.maximum(gap - 1, 0))


def kits(rounds, staggered):
    a = b = 0
    rows = []
    for t in range(rounds):
        a, b = 1 - b, b if staggered else 1 - a
        if staggered:
            b = 1 - a
        rows.append((t + 1, a, b, a * (1 - 1.5 * b), b * (1 - 1.5 * a)))
    return rows


def market(tokens, consent):
    # Columns are wood, ore, earned tokens. Both post one unit.
    before = np.array([[2, 0, tokens], [0, 2, 1]])
    change = np.array([[-1, 1, -1], [1, -1, -1]])
    return before, before + change if tokens and consent else before.copy()


def raid(protect, defense):
    p = sigmoid(1 - defense)
    amount = min(5, 10 * (1 - protect))
    return p, amount, p * amount


def screen(gap, visible, case, mode, tokens, consent, protect, defense):
    x = np.arange(11)
    e = visible / 100
    rates = {"Dislike": 0.55, "Indifferent": 0, "Aspiration": -0.15}
    items = [
        metrics(**{k: f"{retention(e, gap, v):.1%}" for k, v in rates.items()}),
        lines(
            x,
            {k: 100 * retention(e, x, v) for k, v in rates.items()},
            "Peer advantage · extra parts per hour",
            "Next-week participation (%)",
            gap,
        ),
        f"**Dislike type**　Return log odds = 1.4 − 0.55 × {e:.2f} × {max(0, gap - 1)}. These are hypotheses about social comparison. No inventory changes hands.",
        "### Direct interaction · independent scenario",
    ]
    if case == "Kits":
        r = kits(6, mode == "Staggered")
        items.extend(
            [
                "Each request costs 2 and winning the only kit yields 3. Both players start by waiting. A tie splits the chance of winning. Each player best responds to the last observed choice.",
                table(
                    ["Round", "A requests", "B requests", "A expected gain", "B expected gain"], r
                ),
                "Simultaneous updates can alternate collisions and idle supply. Letting A move first lets B respond to the new request. Reverse priority to change who benefits.",
            ]
        )
    elif case == "Trade":
        a, b = market(tokens, consent == "Accept")
        items.extend(
            [
                "A values wood at 1 and ore at 3. B has reversed valuations. Swap one for one if both consent and can burn one token each. A always consents.",
                table(
                    ["Account", "Wood", "Ore", "Tokens", "Item utility"],
                    [
                        (name, *v, v @ weights)
                        for name, v, weights in [
                            ("A before", a[0], [1, 3, 0]),
                            ("B before", a[1], [3, 1, 0]),
                            ("A after", b[0], [1, 3, 0]),
                            ("B after", b[1], [3, 1, 0]),
                        ]
                    ],
                ),
                f"**Settlement**　{a[:, 2].sum() - b[:, 2].sum()} tokens burned. Total wood and ore remain two each. No cash purchase occurs. If tokens have future opportunity cost above 2, either party could prefer to decline.",
            ]
        )
    else:
        p, amount, loss = raid(protect / 100, defense)
        levels = np.arange(6)
        costs = np.array([raid(protect / 100, d)[2] + 0.45 * d for d in levels])
        items.extend(
            [
                "A raid costs one unit of production. The target holds ten items. Success probability is sigmoid(1 − defense). The transfer is capped at five exposed items. Protection costs 0.45 per defense level.",
                metrics(
                    Success=f"{p:.1%}",
                    If_success=f"{amount:g}",
                    Expected_transfer=f"{loss:.2f}",
                    Raid_gain=f"{loss - 1:+.2f}",
                ),
                lines(
                    levels,
                    {
                        "Target loss + defense cost": costs,
                        "Raid net gain": costs - 0.45 * levels - 1,
                    },
                    "Defense level",
                    "Expected cost or gain in item units",
                    defense,
                ),
                f"Against a committed raid the cheapest defense is level {costs.argmin()}. At the selected level, a rational opponent would {'raid' if loss > 1 else 'abstain or be indifferent'}. If the opponent abstains the transfer disappears, but defense still costs resources.",
            ]
        )
    return stack(*items)
