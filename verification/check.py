"""Finite checks for moving-target search. Python 3.10+, standard library."""
from math import isclose


def run(n, marks):
    # Marked labels each get a cell. All never-marked labels share the last cell.
    cells = sorted(set(marks))
    weights = [1] * len(cells) + [n - len(cells)]
    u = [1.0] * len(weights)
    for label in marks:
        u[cells.index(label)] *= -1.0
        mean = sum(w * v for w, v in zip(weights, u)) / n
        u = [2 * mean - v for v in u]
        assert isclose(sum(w * v * v for w, v in zip(weights, u)), n, rel_tol=1e-11)
    return u[cells.index(marks[-1])]


def age_fraction(p, period):
    moment = 4 * (2 - p) / p**2 + 4 / p + 1
    prob = p
    total = 0.0
    for a in range(1, period + 1):
        total += prob * (2 * a + 1)**2 * (1 - (a - 1) / period)
        prob *= 1 - p
    return total / moment


if __name__ == "__main__":
    history = [1]*20 + [2]*30 + [3]*25 + [4]*15
    v = run(10**7, history)
    assert abs(v - 31) < 0.02
    assert abs(v - (2*len(history)+1)) > 100
    print("Scaled amplitude after 15 current calls:", round(v, 8))
    assert isclose(run(4, [0]), 2.0)
    fractions = [age_fraction(0.01, t) for t in (100, 1000, 10000)]
    assert 0 < fractions[0] < fractions[1] < fractions[2] < 1
    assert fractions[-1] > 0.96
    print("Retained age moments:", [round(x, 6) for x in fractions])
