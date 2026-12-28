"""Lower bounds for the price of each rational assignment, in every order."""

from multiprocessing import get_context
from pathlib import Path
from fractions import Fraction as Q
import sys, json

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier0100.menu import caps

sample = ("0100000", "0100100", "0100103", "0101000", "0101100", "0101103")
args = list(sys.argv)
workers = int(sys.argv.pop(3)) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 1
from loss0100.check import core, setup, install, live

sys.argv[:] = args


def verify(word):
    scale = 10**11
    R = setup("555T")

    def bounds(z, i):
        # Aligned half contains 40, 100 and, in its own region, 60.
        lo = 448 if z == 0 else 208
        mid = lo + 40 + 200 * (z == int(word[3]))

        def f(n):
            return Q(max(0, min(800, n) - i), 1000 - i)

        return (f(mid + 200) + f(mid)) / 2, f(lo)

    install(R, bounds=bounds)
    labels, X = json.loads((here / (word + ".json")).read_text())
    fix = {
        10: 0,
        28: 0,
        100: 0,
        150: 0,
        250: 0,
        40: 0,
        **dict(zip((30, 42, 22, 60, 66, 70, 88), map(int, word))),
    }
    loc = {}
    for m, pairs in labels:
        if isinstance(m, list):
            m = tuple(m)
        assert m not in loc
        allowed = live if R.m3[R.obs.index(m)] else (0, 3)
        assert all(
            type(z) == type(v) == int and z in allowed and v > 0 for z, v in pairs
        )
        d = loc[m] = dict(pairs)
        assert sum(d.values()) == scale and len(d) == len(pairs)
    assert all(len(d) == 1 for m, d in loc.items())
    assert set(loc) == set(R.obs)
    assert all(loc[m] == {z: scale} for m, z in fix.items())
    assert len(X) == 6 and X[2] == X[4] == []
    for z in live:
        assert len(X[z]) == 96 and all(type(v) == int and v >= 0 for v in X[z])
        for form in R.X.forms:
            assert sum(X[z][i] * s for i, s in form) >= 0
    for i, b in enumerate(core.basic):
        assert X[0][b] == X[1][b] and X[3][b] == X[5][b]
        load = X[0][b] + X[3][b] + sum(X[z][i] - X[z][b] for z in live)
        assert load * core.mass[i] * core.S <= scale * core.K[i]
    count = 0
    results = []
    for z, menu in caps().items():
        w = [
            loc[m].get(z if ternary else 3 * (z // 3), 0)
            for m, ternary in zip(R.obs, R.m3)
        ]
        order = tuple(sorted(range(len(R.l)), key=lambda i: -w[i]))
        for c in menu:
            count += 1
            _, prices, top = R.make(z, *c, 5, 0, order)
            # Ordinary mixed rounding costs <1 unit. Each of the two strip
            # deductions costs <2 units. Pure and tail costs use <2 units.
            low = Q(
                sum(max(0, x - 5) * y for x, y in zip(prices, w, strict=True)), core.S
            )
            high = (
                sum(
                    (t - 2) * v * mu
                    for t, v, mu in zip(top, X[z], core.mass, strict=True)
                )
                / core.B
            )
            gap = (low + high) / scale - Q(R.X.ms[z], R.X.mod)
            results.append((gap, z, c))
    gap, z, c = min(results)
    assert count == 919 and gap > 0
    return word, count, sum(len(v) > 1 for v in loc.values()), gap * 10**15 // 1, z, *c


if __name__ == "__main__":
    print("word tests split floor z d5 d7 d11")
    with get_context("spawn").Pool(workers) as pool:
        for record in pool.imap(verify, sample):
            print(*record, flush=True)
    print("PASS")
