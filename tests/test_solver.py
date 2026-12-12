import numpy as np
from rl_lesson.values import iterate
from rl_lesson.policy import optimize


def test_unstable():
    assert abs(iterate(0.95, True, True, 100)[0][-1, 0]) > 100
    assert abs(iterate(0.95, True, False, 100)[0][-1, 0]) < 10
    assert np.allclose(iterate(0.5, False, True, 300)[0][-1], [5.84, 8])


def test_actor():
    path, a, r, adv = optimize(0.5, 3, 10, 0.2, 6, 1.0, True)
    assert path[0, 2] == 0 and np.isclose(path[0, 1], np.mean(adv * (a - 0.5)))
    assert path[-1, 4] < path[0, 4]
    assert np.allclose(path[:, 4], 5.565 + 0.275 * path[:, 0])
    assert optimize(0.5, 3, 10, 0.2, 6, 0.0, True)[0][0, 1] < 0


def test_search():
    from rl_lesson.values import search

    trace = search(100, 0.4, 0)
    assert np.array_equal(trace[:, 0] + trace[:, 1], np.arange(1, 101))
    assert np.all(trace[1, :2] == 1)
    assert trace[-1, 1] > search(100, 0.4, -3)[-1, 1]
