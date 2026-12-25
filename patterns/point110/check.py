"""Rational audit of a projected assignment for profile (11, 0)."""

from itertools import permutations
import sys, json, math
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from priorities.barrier import (
    g,
    Check,
    Pair,
    F,
    S,
    T,
    mass,
    W,
    G,
    K,
    E,
    ds,
    rows,
    freq,
    ordinary,
    specific,
    base,
    SLOTS,
)

from low import remainders

D = 10**14
N = 10**10


def high(C, x, e):
    assert len(W) == len(G) == 160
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


def read_point():
    data = json.loads((here / "point.json").read_text())
    if "--redistribute" in sys.argv:
        extra = json.loads((here / "charges.json").read_text())
        assert set(extra) == {"x", "dv", "e"}
        data.update(extra)
    return data


def run():
    data = read_point()
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: 11, 72: 0, 108: 35}
    for m in (36, 72, 108):
        del g[0][0][m]
    U = rows.Domain(
        [i for i in range(432) if all(i % m != a for m, a in head.items())], 4, 3
    )
    X = Check(U, g)
    B = [
        Check(rows.Domain([i for i in U if i // 2 % 2 == s], 4, 3), g) for s in (0, 1)
    ] + [X]
    x = data["x"]
    e = data["e"]
    dv = data["dv"]
    assert len(x) == 6 and len(dv) == 3 and all(len(q) == 96 for q in x + dv + [e])
    assert all(type(u) == int for q in x + dv + [e] for u in q)
    high(X, x, e)
    R = [[x[z][i] - x[z][i % 24] for i in range(96)] for z in range(3)]
    for z in range(3):
        for i in range(96):
            assert 0 <= dv[z][i] <= R[z][i], (z, i, dv[z][i], R[z][i])
            if not T[i][1]:
                assert dv[z][i] == dv[0][i]
            for j in range(96):
                if all(a <= b for a, b in zip(T[i], T[j])):
                    assert 0 <= dv[z][j] - dv[z][i] <= R[z][j] - R[z][i], (
                        z,
                        i,
                        j,
                        dv[z][j] - dv[z][i],
                        R[z][j] - R[z][i],
                    )
    print("increments OK")
    placements = {int(m): v for m, v in data["placements"].items()}
    assert set(placements) == X.labels
    for m, support in placements.items():
        assert sum(u for u, z, s in support) == N
        for u, z, s in support:
            assert type(u) == type(z) == type(s) == int and u > 0
            assert z in ([0, 1, 2, 5] if not m % 3 else [0, 3])
            assert s in ([0, 1] if m % 4 == 0 and z < 3 else [2])
    assert len(placements) == 549 and all(
        len(entry) == 1 for entry in placements.values()
    )
    fixed = {
        10: (0, 2),
        22: (0, 2),
        28: (0, 0),
        30: (1, 2),
        40: (0, 1),
        42: (2, 2),
        60: (1, 0),
        66: (2, 2),
        88: (0, 1),
        96: (0, 1),
        162: (0, 2),
        192: (0, 0),
        256: (0, 1),
        486: (0, 2),
        768: (0, 1),
    }
    for m, (z, s) in fixed.items():
        assert placements[m] == [[N, z, s]]
    menu = [
        [0, 0, 0, 5, 0],
        [0, 0, 99, 5, 1],
        [200, 143, 182, 5, 0],
        [200, 306, 286, 5, 0],
        [248, 163, 286, 5, 1],
        [248, 187, 274, 5, 0],
        [248, 306, 196, 5, 1],
        [248, 310, 300, 5, 0],
        [248, 310, 381, 5, 0],
        [400, 163, 286, 5, 0],
        [400, 306, 182, 5, 0],
        [449, 306, 273, 5, 0],
        [456, 187, 276, 5, 0],
    ]
    assert set(data["caps"]) == {"0", "1", "2", "5"}
    assert all(type(u) == int for q in data["caps"].values() for row in q for u in row)
    assert all(v == menu for v in data["caps"].values()) and len(menu) == 13
    print("integral listed assignments", len(placements))

    def weight(m, z, h):
        return sum(
            u
            for u, t, k in placements[m]
            if t == (z if m % 3 == 0 else 3 * (z // 3)) and (h == 2 or k == 2 or h == k)
        )

    total = 0
    worst = F(100)
    for h, C in enumerate(B):
        pair = {p: Pair(C.U, g, p) for p in (5, 7, 11)}
        for z in (0, 1, 2) if h < 2 else (0, 1, 2, 5):
            weights = {m: weight(m, z, h) for m in placements}
            order = sorted(pair[5].labels, key=lambda m: (-weights[m], m))
            pure = sum(rows.third(C.U, m)[z] * weights[m] / N for m in g[0][0])
            if z == 0:
                for m in (96, 192, 256, 768):
                    if h != 2 and h != fixed[m][1]:
                        continue
                    assert weights[m] == N
                    assert rows.third(C.U, m)[z] == F(1, 3 * m if m == 256 else m)
                    for n in (162, 486):
                        assert weights[n] == N
                        assert rows.third(C.U, n)[z] == F([4, 3, 7][h], 8 * n)
                        pure -= F(2 if m == 256 else 6, m * n)
            charges = (
                x[z]
                if h == 2
                else [
                    x[z][i] - dv[z][i] if h else x[z][i % 24] + dv[z][i]
                    for i in range(96)
                ]
            )
            demand = F(C.ms[z], 432)
            scores = []
            for a, b, c, p, t in data["caps"][str(z)]:
                assert 0 <= a <= 800 and 0 <= b <= 857 and 0 <= c <= 909
                v = pair[p].prices(z, {5: a, 7: b, 11: c}, t, order)
                price = F(sum((v[m] - 1) * weights[m] for m in order), S * N)
                tail = (
                    sum(
                        q * w * y
                        for q, w, y in zip(
                            mass, rows.tailweights(C.f[z], a, b, c), charges
                        )
                    )
                    / D
                )
                scores.append((pure + price + tail - demand, (a, b, c, p, t)))
            v, args = min(scores)
            print(z, h, len(scores), int(v * 10**15), args, flush=True)
            worst = min(worst, v)
            total += len(scores)
            if (z, h) == (1, 0):
                # Upper price for the original point and lower price after redistribution.
                v = pair[5].prices(z, {5: 600, 7: 163, 11: 182}, 0, order)
                subtract = int("--redistribute" in sys.argv)
                price = F(sum((v[m] - subtract) * weights[m] for m in order), S * N)
                tail = (
                    sum(
                        q * w * y
                        for q, w, y in zip(
                            mass, rows.tailweights(C.f[z], 600, 163, 182), charges
                        )
                    )
                    / D
                )
                extra = pure + price + tail - demand
    print("minimum", int(worst * 10**15), "tests", total)
    assert worst > 0 and total == 130
    if "--redistribute" in sys.argv:
        print(
            "extra test (1,0), lower slack times 10^15 rounded down",
            extra * 10**15 // 1,
        )
        assert extra > 0
        print("PASS")
        return
    print(
        "extra test (1,0) at (600,163,182,5,0), upper slack times 10^15 rounded up",
        -((-extra * 10**15) // 1),
    )
    remaining = sum(
        a
        * math.prod(
            F(1000, 1000 - h) for p, h in ((5, 600), (7, 163), (11, 182)) if b % p == 0
        )
        for (_, b), a in remainders().items()
    )
    print(
        "extra test with full remainder, upper slack times 10^15 rounded up",
        -((-(extra + remaining) * 10**15) // 1),
    )
    assert extra + remaining < 0
    print("PASS")


if __name__ == "__main__":
    run()
