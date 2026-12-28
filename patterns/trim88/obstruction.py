"""Check a rational obstruction for the whole-region relaxation, with both labels small."""

from itertools import product
from pathlib import Path
import json, gzip, sys
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, core, update, rows, rem
from high389 import prices
from halves339.check import test, T, S, basic, mu

K, E = prices.table(update, core)
R = Replay(10, 6)
Z = (0, 1, 3, 5)
P = 10**11


def caps():
    menu = set(
        product(
            (0, 200, 248, 400, 449, 600),
            (0, 143, 163, 286, 306),
            (0, 91, 99, 182, 196, 273, 286),
        )
    )
    result = {z: set(menu) for z in Z}
    for path in sorted(here.rglob("*.gz")):
        for k, v in json.load(gzip.open(path)):
            if k[0] == "p":
                assert k[2] == 2 and k[6:8] == [5, 0]
                result[k[1]].add(tuple(k[3:6]))
    return result


def verify(point, word, menu):
    weights, X = point
    loc = {}
    for m, d in weights:
        if isinstance(m, list):
            m = tuple(m)
        assert m not in loc
        allowed = Z if (m % 3 == 0 if type(m) == int else m[0]) else (0, 3)
        assert all(z in allowed and type(v) == int and v > 0 for z, v in d)
        assert sum(v for z, v in d) == P and len(dict(d)) == len(d)
        loc[m] = dict(d)
    assert set(loc) == set(R.obs)
    fixed = {
        10: 0,
        28: 0,
        40: 0,
        **dict(zip((30, 42, 22, 60, 66, 70, 88), map(int, word))),
    }
    for m, z in fixed.items():
        assert loc[m] == {z: P}
    for m in (162, 486):
        assert loc[m] == {5: P}
    assert len(X) == 6
    for z in Z:
        assert len(X[z]) == 96 and all(type(v) == int and v >= 0 for v in X[z])
        for form in rows.forms():
            assert sum(X[z][i] * sign for i, sign in form) >= 0
    for i, j in enumerate(basic):
        assert X[0][j] == X[1][j] and X[3][j] == X[5][j]
        used = X[0][j] + X[3][j] + sum(X[z][i] - X[z][j] for z in Z)
        assert used * mu[i] * S <= K[i] * P, (i, float(used * mu[i] * S / (K[i] * P)))
    worst = F(1)
    cnt = 0
    for z in Z:
        w = {
            m: d.get(z if (m % 3 == 0 if type(m) == int else m[0]) else 3 * (z // 3), 0)
            for m, d in loc.items()
        }
        order = sorted(R.l, key=lambda m: (-w[m], m))
        for c in sorted(menu[z]):
            cnt += 1
            area, pr, highs, rates = test(z, 2, *c, 5, 0, order, data=[R.X])
            listed = F(sum(w[m] * max(0, f - 1) for m, f in pr.items()), S)
            tail = sum(w[j, g] * rates[g] * v for (j, g), v in rem.items())
            high = sum(v * X[z][i] * mu[i] for i, v in enumerate(highs))
            gap = (listed + tail + high) / P - area
            if gap < worst:
                worst = gap
                focus = (z, c)

    print(
        word,
        cnt,
        sum(len(d) > 1 for d in loc.values()),
        worst * 10**15 // 1,
        focus,
        flush=True,
    )
    assert cnt == 1585 and worst > 0


if __name__ == "__main__":
    menu = caps()
    print("counts", *(len(menu[z]) for z in Z))
    points = json.loads((here / "points.json").read_text())
    assert set(points) == {"0000100", "0001100"}
    print("word tests split_labels minimum location")
    for w in sorted(points):
        verify(points[w], w, menu)
    print("PASS")
