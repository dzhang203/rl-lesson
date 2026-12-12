import numpy as np
from rl_lesson.belief import posterior
from rl_lesson.attendance import risksets
from rl_lesson.choice import choice


def test_skill():
    assert np.isclose(posterior(0.5, [1, 1])[-1], 0.9)
    assert np.isclose(posterior(0.5, [0, 1])[-1], posterior(0.5, [1, 0])[-1])


def test_censor():
    rows, naive = risksets(7)
    assert rows[-1][1:3] == (3, 1)
    assert np.isclose(rows[-1][-1], 0.2) and naive > 0.2
    assert len(risksets(5)[0]) == 5
    assert risksets(10)[1] == 0.2


def test_menu():
    assert choice(2, 0.1, 5)[2][2] < choice(2, 0.1, 0)[2][2]
    assert choice(2, 0.1, 5)[2][1] == choice(2, 0.1, 0)[2][1]
