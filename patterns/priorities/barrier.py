"""Rational check of a feasible projected assignment in a finite relaxation for S=339.
This is not a covering system. Run barrier.py NOTE25 2 [--fast].
"""

from itertools import permutations, product
import json, os, sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")
here = Path(__file__).resolve().parent
src = Path(sys.argv[1]).resolve()
os.chdir(src)
sys.path.insert(0, str(src))
import direct_support as ds, rows, savings

if "--fast" in sys.argv:
    from joint_fast import FastCheck as Check, FastPair as Pair
else:
    from joint_exact import JointCheck as Check, Pair
from rows import F, SCALE as S, CELLS as T, MASS as mass

W, G = savings.extension()
W = rows.BANK + W[:19]
G = list(map(int, Path("high/credits.txt").read_text().split())) + G[:19]
for name in ["fixed22", "more23", "more24", "more25", "more25b"]:
    W += rows.read_bank(name + ".txt")
    G += [10 * int(x) for x in Path(name + "-gains.txt").read_text().split()[1:]]
for name, n, q in [("jdirect71x", 1, 83), ("jdirect71z", 1, 83), ("set71even", 8, 73)]:
    W += list(map(ds.Direct, rows.read_bank(name + ".txt")))
    G += [v // 10**8 * 10**8 for v in savings.raw(name + ".log", n, q)]
for name in json.loads(Path("lines/jobs.json").read_text())["labels"]:
    w, x = ds.bound(Path("lines") / (name + ".row.txt"))
    W.append(w)
    G.append(x)
assert len(G) == len(W) == 160


def readK(fn):
    (s, _, _, _, E), *t = [
        list(map(int, l.split())) for l in Path(fn).read_text().splitlines()
    ]
    assert s == S and [tuple(l[:5]) for l in t] == T
    return [a - b for *_, a, b in t], E


K0, E0 = readK("early/early.txt")
assert E0 == 0
K1, E = readK("outerx/high.txt")
K = [a + b for a, b in zip(K0, K1)]
assert (
    sum(K0) == 829189206450314 and sum(K1) + E == 273177504861697 and E == 281437906704
)
g = rows.enumerate_labels()
D = 10**14
SLOTS = (0, 1, 2, 3, 5)
ordinary = [i for i, t in enumerate(T) if t[1] == 0]
specific = [i for i, t in enumerate(T) if t[1] > 0]
base = [i - 8 * t[1] for i, t in enumerate(T)]
freq = [int(55440 * m) for m in mass]
assert all(F(f, 55440) == m for f, m in zip(freq, mass))


def assign(m):
    if m % 3:
        return 0
    if m % 11 == 0:
        return 2
    if m % 7 == 0:
        return 1
    if m % 5 == 0:
        return 0
    if m in (162, 192):
        return 1
    if m == 432:
        return 5
    return 2


def active(z, m):
    return assign(m) == (z if m % 3 == 0 else 3 * (z // 3))


def check(mode):
    d = json.loads((here / f"integral339-{mode}.json").read_text(), parse_float=F)
    h = d["high"]
    assert len(h) == 480
    ms = {int(m): t for m, t in d["ms"].items()}
    for m, t in ms.items():
        assert m in g[0][0] and 0 <= t < m
        del g[0][0][m]
    I, J = (8, 5) if mode >= 2 else (6, 5) if mode == 1 else (4, 2)
    n = 2**I * 3**J
    assert all(n % m == 0 for m in ms)
    U = rows.Domain(
        [
            x
            for x in range(n)
            if all(
                (x - 1) % d != t for d, t in zip((4, 6, 12, 16, 18), (0, 0, 2, 1, 4))
            )
            and all(x % m != t for m, t in ms.items())
        ],
        I,
        J,
    )
    C = Check(U, g)
    beta = F(9999, 10000)
    x = [[0] * 96 for z in range(6)]
    for i in range(96):
        for z in SLOTS:
            v = h[320 + 32 * (z // 3) + ordinary.index(base[i])] / mass[base[i]] / 1000
            if T[i][1]:
                v += h[64 * SLOTS.index(z) + specific.index(i)] / mass[i] / 1000
            x[z][i] = round(beta * v * D) + 4 * (1 + sum(T[i])) ** 2
        x[4][i] = x[3][base[i]]
    e = [int(beta * v * S / 1000) for v in h[384:]]
    assert sum(e) <= E and min(e) >= 0
    for z in range(6):
        assert min(x[z]) >= 0
        assert min(sum(a * x[z][i] for i, a in form) for form in C.forms) >= 0
    for i in range(96):
        assert all(x[z][base[i]] == x[3 * (z // 3)][base[i]] for z in range(6))
        common = x[0][base[i]] + x[3][base[i]]
        extra = sum(x[z][i] - x[z][base[i]] for z in range(6))
        assert (common + extra) * freq[i] * S <= (K[i] + e[i]) * 55440 * D, (
            i,
            (K[i] + e[i]),
        )
    print("cell and shape inequalities OK", flush=True)
    perms = list(permutations(range(6)))
    restricted = [p for p in perms if max(p[:3]) < 3 or min(p[:3]) >= 3]
    for index, (w, gain) in enumerate(zip(W, G)):
        direct = isinstance(w, ds.Direct)
        absolute = isinstance(w, ds.Bound)
        B = 10**14
        mask = [[int(t * B) for t in line] for line in w]
        assert all(
            F(t, B) == v for line, row in zip(mask, w) for t, v in zip(line, row)
        )
        maxi = [max(t) for t in zip(*mask)]
        rhs = -6 * B * gain
        if not absolute:
            rhs += 6 * sum(maxi[i] * (K[i] + e[i]) for i in range(96))
            if direct:
                for i in specific:
                    N = max(
                        sum(mask[z][i] for z in triple)
                        for triple in ((0, 1, 2), (3, 4, 5))
                    )
                    rhs += (
                        (N - maxi[i])
                        * (2 if T[i][1] == 1 else 1)
                        * (K[base[i]] + e[base[i]])
                    )
        terms = [
            [
                sum(
                    line[i] * freq[i] * (x[z][i] if direct else x[z][i] - x[z][base[i]])
                    for i in specific
                )
                for z in range(6)
            ]
            for line in mask
        ]
        lhs = max(
            sum(terms[r][p[r]] for r in range(6))
            for p in (restricted if direct else perms)
        )
        if not direct:
            lhs += sum(
                maxi[i] * freq[i] * (x[0][base[i]] + x[3][base[i]]) for i in specific
            )
        assert lhs * 6 * S <= rhs * 55440 * D, (index, lhs * 6 * S - rhs * 55440 * D)
    print("all 160 support masks and permitted permutations OK", flush=True)
    return C, x, d


def check_grid(mode):
    C, x, d = check(mode)
    U = C.U
    pair = {p: Pair(U, g, p) for p in (5, 7, 11)}
    grid = set(
        product(
            (0, 200, 248, 400, 449, 600),
            (0, 143, 163, 286, 306, 429),
            (0, 91, 99, 182, 190, 273, 286, 364, 380),
        )
    )
    grid.update(tuple(line[1:4]) for line in d["caps"])
    total = 0
    worst = F(1)
    for z in (0, 1, 2, 5):
        labels = sorted(pair[5].labels, key=lambda m: (not active(z, m), m))
        live = [m for m in labels if active(z, m)]
        pure = sum(rows.third(U, m)[z] for m in g[0][0] if active(z, m))
        demand = F(C.ms[z], C.mod)
        for a, b, c in sorted(grid):
            w = rows.tailweights(C.f[z], a, b, c)
            charge = sum(mass[i] * w[i] * x[z][i] for i in range(96)) / D
            for p, t in product((5, 7, 11), (0, 1)):
                cost = pair[p].prices(z, {5: a, 7: b, 11: c}, t, labels)
                # Subtract one unit from each integer upper price to get a lower bound.
                low = F(sum(cost[m] - 1 for m in live), S)
                margin = pure + low + charge - demand
                assert margin > 0, (z, a, b, c, p, t, margin)
                worst = min(worst, margin)
                total += 1
        print(
            "region",
            z,
            "tested triples",
            len(grid),
            "running minimum at 10^15",
            int(worst * 10**15),
            flush=True,
        )
    print("PASS for the finite relaxation", total, "tests")


if __name__ == "__main__":
    check_grid(int(sys.argv[2]))
