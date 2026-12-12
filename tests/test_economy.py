import numpy as np
from rl_lesson.peers import kits, market, raid, retention
from rl_lesson.planner import counter, adapt
from rl_lesson.lifecycle import simulate, plans


def test_interaction():
    assert retention(0, 4, 0.55) == retention(0, 9, -0.15)
    assert [r[1:3] for r in kits(2, False)] == [(1, 1), (0, 0)]
    assert all(r[1:3] == (1, 0) for r in kits(4, True))
    for tokens, consent in [(0, True), (1, False), (1, True)]:
        a, b = market(tokens, consent)
        assert np.array_equal(a.sum(0) - b.sum(0), [0, 0, 2 * int(tokens and consent)])
        assert b.min() >= 0
    assert raid(1, 0)[2] == 0 and raid(0.3, 0)[2] > raid(0.3, 1)[2]


def test_response():
    for k, g in [(0, 6), (1, 2), (100, -2)]:

        def w(p):
            return counter(p, 0.5, k)[1]

        assert np.isclose((w(6.001) - w(5.999)) / 0.002, g)
    assert np.isclose(adapt(0.5, 2, 0.5, "Long run")[-1, 0], 5)


def test_cohorts():
    base = simulate("Baseline")
    for k in plans:
        for discovery in [True, False]:
            r = simulate(k, discovery=discovery)
            assert np.allclose(r["mass"], 21600)
            assert np.allclose(r["revenue"], r["first"] * 4 + r["repeat"] * 6)
            assert np.allclose(r["incumbent"] + r["entrant"], r["revenue"])
            assert np.allclose(r["revenue"][:3], base["revenue"][:3])
            assert np.allclose(np.triu(r["cohorts"][:, 1:], 1), 0)
    both = simulate("Both")["revenue"].cumsum()
    release = simulate("Release")["revenue"].cumsum()
    assert both[11] > release[11] and both[-1] < release[-1]
