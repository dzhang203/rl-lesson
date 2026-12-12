import numpy as np
from rl_lesson.upgrade import solve
from rl_lesson.learning import replay, train, update


def test_values():
    np.testing.assert_allclose(solve(0.1, 0.95, 1, 0.5), [1, 3.855, 5.84, 4.8475])
    for h, g in [(0, 0), (1, 0.95), (0, 1), (0.1, 0.95), (0.2, 0.95), (1 - 4 / 4.75, 0.95)]:
        _, c, u, _ = solve(h, g, 1, 1)
        np.testing.assert_allclose(
            [c, u], [h * 3 + (1 - h) * (3 + g * 3), -h + (1 - h) * (-1 + g * 8)]
        )
    assert np.isclose(solve(0.2, 1, 1, 1)[1], solve(0.2, 1, 1, 1)[2])


def test_updates():
    assert np.allclose([x[-1] for x in replay(0.5, False)], [-0.5, 4, 1.15])
    assert replay(0.5, True)[2][2] == -1
    assert update([0, 100, 8], 0, -1, [2], 1)[1] == -1 + 0.95 * 8
    assert train(0, 0.1, 7)[1][1] == 0
    assert train(0.3, 0.1, 7)[1][1] > 0
    assert np.array_equal(train(0.3, 0.1, 7)[2], train(0.3, 0.1, 7)[2])
