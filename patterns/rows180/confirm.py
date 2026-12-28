"""Price adaptive quarters on the original integer grid with the independent rank kernel."""

from pathlib import Path
from functools import cache
from concurrent.futures import ProcessPoolExecutor
from itertools import chain
from collections import Counter
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent

sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]
from quarter66.confirm import (
    Q,
    S,
    P,
    mixed,
    cells,
    tail,
    tables,
    forms,
    mass,
    high_total,
    group,
    high_profile,
    refined_profile,
    revised,
    gcd,
    prod,
    arms,
    base,
    geometry,
    inside,
    positions,
    retained,
)
from row270.sieve import task, ZERO


def request(cut, k, key):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    H = factors(z, l, u, key, i)[0]
    return geometry(cut, z, l, u)[0], (i, j, d), tuple(order), H


@cache
def factors(z, l, u, key, d):
    f, b, t, _ = key
    if z > 1:
        return (ZERO, ZERO), (ZERO, ZERO), Q()
    q = 1000 - d
    xs = [x for x in range(4) if inside(x, l, u)]

    def length(x, y):
        return (
            208
            + 240 * (z == 0)
            + 200 * (z == 1 and x % 2 == 1)
            + 40 * (x % 2 == 1)
            + 200 * (x == 1)
            + 200 * (z == 0 and y == 0)
            + 200 * (z == f and x % 2 == b and y % 3 == t)
        )

    rows = [sorted(length(x, y) for x in xs) for y in range(9)]
    excess = Q(sum(max(0, n - 1000) for row in rows for n in row), 9 * q * len(xs))
    cols = list(zip(*[[max(0, min(n, 800) - d) for n in row] for row in rows]))
    bands = []
    pure = []
    for line, scale in (([min(c) for c in cols], q), ([sum(c) for c in cols], 9 * q)):

        def mean(start, end):
            ys = line[start:end]
            return Q(sum(ys), scale * len(ys)) if ys else Q()

        bands.append((mean(2, 4), mean(1, 2), mean(0, 1), mean(0, 1)))
        pure.append(tuple(mean(0, 2 ** (3 - a)) for a in range(1, 4)))
    lo, avg = bands
    hi = tuple((3 * y - x) / 2 for x, y in zip(lo, avg))
    assert all(0 <= v <= Q(800 - d, q) for v in lo + hi)
    return (lo, hi), tuple(pure), excess


@cache
def combined(l, u, f, d, e):
    """Surviving proportions for high cells of 7-rank zero and pure labels in region 1."""
    xs = [x for x in range(4) if inside(x, l, u)]
    alpha = Q(800 - d, 1000 - d)
    beta = 1 - Q(1000, 7 * (1000 - e))
    rates, charges = Counter(), Counter()
    # Enumerate all ternary positions of 126. Use row 0 for 180 when it is present.
    for place in range(3):
        high = {0: [], 1: []}
        pure = []
        for y in range(3):
            mass = []
            scales = {0: [], 1: []}
            for x in xs:
                n = (
                    208
                    + 240 * (x % 2 == 1)
                    + 200 * (x == 1)
                    + 200 * (f == 1 and x % 2 == 1 and y == 0)
                )
                h = Q(max(0, min(n, 800) - d), 1000 - d)
                c = 1 + (x % 2 == 0) + (y == place)
                k = max(Q(0), Q(1000 * c - 7 * e, 7 * (1000 - e)))
                assert 0 <= h <= alpha and 0 <= k <= beta
                mass.append((1 - h) * (1 - k))
                scales[1].append(1 - k / beta)
                scales[0].append((1 - k / beta) * (1 - h / alpha if alpha else 1))
            pure.append(sorted(mass, reverse=True))
            for bit in (0, 1):
                high[bit].append(sorted(scales[bit], reverse=True))
        for a in range(l, 4):
            size = 2 ** (3 - a)
            pay = [sum(row[:size]) / size for row in pure]
            charges[0, a] = max(charges[0, a], max(pay))
            charges[1, a] = max(charges[1, a], sum(pay) / 3)
            for bit in (0, 1):
                # The outer two quarters have equal rank and equal conditional high cost.
                col = [
                    row[0] if a == 3 else row[1] if a == 2 else (row[2] + row[3]) / 2
                    for row in high[bit]
                ]
                x, y, z = sorted(col, reverse=True)
                rates[bit, 0, a] = max(rates[bit, 0, a], x)
                rates[bit, 1, a] = max(rates[bit, 1, a], (y + z) / 2)
    return rates, charges


def low(cut, key, L, R):
    f, b, t, s = key
    spec = {30: 0, 42: 1, 60: 1, 66: 0, 150: 0, 180: f, 198: 0, 270: 0}
    even = {10, 22, 28, 40, 70, 88, 100, 250} | set(spec)

    def admitted(m, r):
        if m in (28,):
            return r % 4 == 0
        if m == 88:
            return r % 8 == 0
        if m == 40:
            return r % 8 == 2
        if m in (100, 60):
            return r % 4 == 2
        if m == 180:
            return r % 4 == 2 * b
        if m == 126:
            z = 3 * (r % 2) + r % 3
            if s == "N126":
                return z != 1
            if s == "S1":
                return z == 1
        return True

    def charge(m):
        t = gcd(24, m)
        choices = [
            r
            for r in range(t)
            if (m not in even or r % 2 == 0)
            and (m not in spec or r % 3 == spec[m])
            and admitted(m, r)
        ]
        return max(sum(L[pos, m] for pos in positions(t, r)) for r in choices)

    def rate(j, g):
        t = 8 * 3**j
        return max(sum(R[pos, g] for pos in positions(t, r)) for r in range(t))

    return Q(sum(charge(m) for m in chain(mixed, retained(cut))), S) + sum(
        cost * rate(j, g) for (j, g), cost in tail.items()
    )


def check(cut, key, cert, prices, B):
    X, D, L, R = Counter(), Counter(), Counter(), Counter()
    slopes = {}
    weight, demand = 0, Q()
    for k, v in cert:
        assert type(v) == int and (k[0] == "eq" or v > 0)
        tag, z = k[:2]
        if tag == "eq":
            _, z, j = k
            assert type(j) == type(z) == int and 24 <= j < 96 and z in (0, 1)
            idx = group(z, cells[j])
            assert idx not in slopes
            slopes[idx] = -v * mass(cells[j])
        elif tag == "H":
            _, z, j = k
            assert z in (0, 1, 2, 3, 5) and 0 <= j < len(forms)
            for i, sign in forms[j]:
                X[group(z, i)] += sign * v
        elif tag == "D":
            _, z, h, j, i = k
            assert all(type(u) == int for u in k[1:])
            assert z in (0, 1) and 24 <= j < i < 96
            lo, hi = cells[j], cells[i]
            assert lo[0] == hi[0] and h in arms(hi[0])
            assert all(a <= b for a, b in zip(lo, hi))
            D[group(z, hi), h] += v * mass(hi)
            D[group(z, lo), h] -= v * mass(hi)
        else:
            assert tag == "p"
            pos = z, l, u = tuple(k[1:4])

            req = request(cut, k, key)
            shape, fees = geometry(cut, *pos)
            weight += v
            H, pure, excess = factors(z, l, u, key, req[1][0])
            assert H == req[-1]
            demand += v * Q(sum(shape[0]), 256 * 243) * (1 + excess)
            strong = z == 1 and key[-1] == "S1"
            if strong:
                rates, charges = combined(l, u, key[0], *req[1][:2])
            for n, cost in fees.items():
                a = min(3, (n & -n).bit_length() - 1)
                j = int(n % 9 != 0)
                factor = charges[j, max(l, a)] if strong else 1 - pure[j][a - 1]
                L[pos, n] += v * cost * factor
            for n, cost in prices[req].items():
                L[pos, n] += v * cost
            gamma = [Q(1000, 1000 - a) for a in req[1]]
            for g in {g for _, g in tail}:
                R[pos, g] += (
                    v
                    * (1 - H[0][3] if g % 5 else 1)
                    * prod(y for p, y in zip(P, gamma) if not g % p)
                )
            shape_bound = (high_profile if z < 2 else refined_profile)(shape)
            for i in cells:
                t = H[int(i[1] == 1)][i[0] - 1]
                r = prod(
                    y if bit else (p - y - (5 * t if p == 5 else 0)) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                if strong and not i[3]:
                    r = prod(
                        y if bit else (p - y) / (p - 1)
                        for p, y, bit in zip(P, gamma, i[2:])
                    )
                    r *= rates[i[2], int(i[1] == 1), min(i[0], 3)]
                assert r >= 0
                a = v * mass(i) * r * shape_bound[i[:2]]
                if l == 1:
                    X[group(z, i)] += a
                elif a:
                    assert i[0] >= l
                    X[group(z, base(i, a=1))] += a
                    for depth in range(2, i[0] + 1):
                        cell = group(z, base(i, a=depth))
                        for h, digits in arms(depth).items():
                            if any(inside(q, l, u) for q in digits):
                                D[cell, h] += a
    # For each cell the nonnegative increments sum to X_i-X_{i-24}.
    # For ternary rank zero group() has already identified both regions.
    for z, i in {cell for cell, h in D} | set(slopes):
        slope = max(D[(z, i), h] for h in arms(i[0]))
        # A larger coefficient is also valid because the sum is nonnegative.
        if (z, i) in slopes:
            slope = max(slope, slopes[z, i])
        X[z, i] += slope
        X[z, base(i, a=i[0] - 1)] -= slope
    gap = demand - low(cut, key, L, R) - sum(high_total(X, *B))
    assert weight > 0 and gap > 0, (key, gap)
    return gap * 10**15 // weight


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)

    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    names = {"000", "001", "010", "100", "011-N126", "011-S1", "110-N126", "110-S1"}
    assert names == {path.stem for path in here.glob("*.gz")}
    records = []
    for name in sorted(names):
        placement, _, suffix = name.partition("-")
        key = (*map(int, placement), suffix)
        records.append((name, key, json.load(gzip.open(here / (name + ".gz")))))
    jobs = sorted(
        {
            request("555T", k, key)
            for _, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print("files", len(records), "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for name, key, cert in records:
        v = check("555T", key, cert, prices, B)
        print(name, v, flush=True)
        margins.append(v)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
