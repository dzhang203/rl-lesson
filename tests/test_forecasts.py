import json
import numpy as np
from rl_lesson.identify import demand
from rl_lesson.population import mixture, quadrature
from rl_lesson.hints import estimate
from rl_lesson.sequences import cache, advance, truth, rollout


def test_price():
    assert demand(4, 1) == demand(4, 2)
    assert demand(3, 1) < demand(3, 2)


def test_mixture():
    p, m = mixture(0.5, 1, 1)
    assert np.isclose(p @ [0.2, 0.8], 0.68) and m == 0.5
    assert np.allclose(quadrature(100, 4), quadrature(10000, 4), atol=1e-5)


def test_weights():
    ess, val, dr, w = estimate(0.5, 0.5, 8, 4)
    assert np.allclose(ess, 2000) and np.all(w == 1)
    assert np.isclose(val.mean(), 0.4, atol=0.02)
    assert np.all(estimate(0, 1, 8, 4)[0] == 0)


def test_rollout():
    data = json.loads(cache.read_text())
    for values in data.values():
        for p in values.values():
            q = np.array(p)
            assert q.shape == (16,) and np.all((q > 0) & (q < 1))
            assert np.isclose(advance(np.full(16, 1 / 16), q).sum(), 1)
    assert np.allclose(rollout(truth(4), 10), 0.5)
    assert data["Counts"]["4"][5] == data["Counts"]["4"][6]
    assert data["Transformer"]["4"][5] > data["Transformer"]["4"][6]
