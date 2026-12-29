"""Independent pricing by scaled physical lengths on quarter tests."""

from pathlib import Path
from functools import cache
from concurrent.futures import ProcessPoolExecutor
from itertools import chain, product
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
    base,
    inside,
    positions,
)

if "--fast" in sys.argv:
    from all270.signed import task
else:
    from row270.sieve import task


from close150.confirm import geometry, retained
from agree.confirm import cuts


def request(cut, k, key):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    if z > 1:
        row = (Q(),) * 4
    else:
        side, half, per = map(int, key[1:])
        losses = sorted(
            Q(
                max(
                    0,
                    min(
                        800,
                        200
                        + 200 * (z == 0)
                        + 40 * (z == 1)
                        + 8 * (key[0] == "F")
                        + 40 * (q % 2 == per)
                        + 200 * (q == side)
                        + 200 * (z == 1 and q % 2 == half),
                    )
                    - i,
                ),
                1000 - i,
            )
            for q in range(4)
            if inside(q, l, u)
        )
        row = (
            sum(losses[2:]) / 2 if l == 1 else Q(),
            losses[1] if l < 3 else Q(),
            losses[0],
            losses[0],
        )
    return geometry(cut, z, l, u)[0], (i, j, d), tuple(order), (row, row)


@cache
def raw(z, l, u, side, half, per, key):
    qs = [q for q in range(8) if inside(q, l, u)]

    def lengths(q, y, j):
        a = (
            200
            + 200 * (z == 0)
            + 40 * (z == 1)
            + 8 * (key[0] == "F")
            + 40 * (q % 2 == per)
            + 200 * (q % 4 == side)
            + 200 * (z == 1 and q % 2 == half)
        )
        b = (q % 2 == 0) + (z == 1) * (1 + (key[0] == "F" and y == 0))
        c = 1 + (z == 1)
        return 5 * a, 1000 * b, 1000 * c

    return {
        tuple(tuple(lengths(q, y, j) for q in qs) for y in range(3)) for j in range(3)
    }


@cache
def weights(z, l, u, side, half, per, key, caps, n):
    assert 77 <= n <= 81
    den = tuple(1000 - y for y in caps)
    pure_scale = prod(x * y for x, y in zip(P, den))
    means = Counter()
    pay = Counter()
    for rows in raw(z, l, u, side, half, per, key):

        def physical(widths):
            a, b, c = [
                max(1000, min(x * p, 1000 * p - w)) for x, p, w in zip(den, P, widths)
            ]
            smaller = max(1000, min(den[1] * 7, 6000 - widths[1]))
            loss = max(0, a - (2 + z) * 1000) * (b - smaller)
            return a, b, c, loss

        vals = [[physical(w) for w in row] for row in rows]

        def record(dest, k, vec):
            values = sorted(vec, reverse=True)
            dest[k, False] = max(dest[k, False], values[0])
            # Each physical third contributes 27 rows. Losing 81-n
            # rows removes at least their count times the minimum.
            total = 27 * sum(values) - (81 - n) * values[-1]
            if dest is means:
                total -= 27 * values[0]
            dest[k, True] = max(dest[k, True], total)

        pure = [
            sorted(((a * b - loss) * c for a, b, c, loss in row), reverse=True)
            for row in vals
        ]
        for a in range(1, 5):
            span = 2 ** (4 - max(l, a))
            record(pay, a, [sum(row[:span]) for row in pure])
        for bits in product(range(2), repeat=3):
            i, j, k = bits
            rows2 = [
                sorted(
                    (
                        (
                            (1000 if i else a - 1000) * (1000 if j else b - 1000)
                            - (loss if not (i or j) else 0)
                        )
                        * (1000 if k else c - 1000)
                        for a, b, c, loss in row
                    ),
                    reverse=True,
                )
                for row in vals
            ]
            for a in range(l, 5):
                lim = 2 ** (4 - a)
                record(means, (a, bits), [sum(row[lim // 2 : lim]) for row in rows2])

    def coeff(a, bits, outer):
        span = max(1, 2 ** (4 - a) // 2)
        d = prod(x * (1 if t else p - 1) for x, t, p in zip(den, bits, P))
        return Q(means[(a, bits), outer], d * span * (n - 27 if outer else 1))

    w = {
        (a, bits, outer): coeff(a, bits, outer)
        for a, bits, outer in product(
            range(1, 5), product(range(2), repeat=3), range(2)
        )
    }
    fees = {
        (a, avg): Q(pay[a, avg], pure_scale * 2 ** (4 - max(l, a)) * (n if avg else 1))
        for a, avg in product(range(1, 5), range(2))
    }
    return w, fees


def arms(a):
    assert 2 <= a <= 4
    return {r: set(range(r, 8, 2 ** (a - 1))) for r in range(2 ** (a - 1))}


def low(cut, key, L, R):
    side, half, per = map(int, key[1:])
    even = {10, 22, 28, 40, 70, 88, 100}
    if cut.endswith("D"):
        even.add(256)

    def admitted(m, r):
        z = 3 * (r % 2) + r % 3
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 == 2 * side
        if m == 60:
            return z == 1 and r % 4 == 2 * half
        if m == 100:
            return r % 4 == 2 * per
        if m == 30:
            return z == 0
        if m == 126:
            if key[0] == "F":
                return z == 1
            if key[0] == "Y":
                return z in (0, 3, 5)
            return True
        if m == 250:
            return (r % 2 == 0) == (key[0] != "X")
        if m in (42, 66, 150, 210):
            return z == 1
        if m == 96 and cut.endswith("B"):
            return z != 8 - int(cut[0])
        if cut == "LSX" and m in (108, 162):
            return (z < 2) == (m == 108)
        if cut.endswith("S") and m == 486:
            return z in (3, 5)
        if m == 192 and cut.endswith("O"):
            return z != 8 - int(cut[0])
        return True

    def charge(m):
        t = gcd(24, m)
        choices = [
            r for r in range(t) if (m not in even or r % 2 == 0) and admitted(m, r)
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
        assert all(type(u) == int for u in (k[1:-1] if k[0] == "p" else k[1:]))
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
            H = req[-1]
            demand += v * Q(sum(shape[0]), 256 * 243)
            if z < 2:
                w, pure = weights(
                    z,
                    l,
                    u,
                    int(key[1]),
                    int(key[2]),
                    int(key[3]),
                    key,
                    req[1],
                    len(shape[0]),
                )
            for m, cost in fees.items():
                a = min(4, (m & -m).bit_length() - 1)
                factor = pure[a, m % 9 != 0] if z < 2 else 1 - H[0][0]
                L[pos, m] += v * cost * factor
            for n, cost in prices[req].items():
                L[pos, n] += v * cost
            gamma = [Q(1000, 1000 - a) for a in req[1]]
            for g in {g for _, g in tail}:
                R[pos, g] += (
                    v
                    * (1 - H[0][3] if g % 5 else 1)
                    * prod(y for p, y in zip(P, gamma) if not g % p)
                )
            shape_bound = (
                refined_profile if z >= 3 and cut[0] in "35" else high_profile
            )(shape)
            for i in cells:
                t = H[int(i[1] == 1)][i[0] - 1]
                r = prod(
                    y if bit else (p - y - (5 * t if p == 5 else 0)) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                if z < 2:
                    r = w[i[0], i[2:], i[1] == 1]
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


def run(here, cuts):
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)

    workers = int(sys.argv[3])

    records = []
    for cut in cuts:
        for path in sorted(here.glob(cut + "-*.gz")):
            key = path.stem.split("-")[1]
            cert = json.load(gzip.open(path))
            for k in range(8):
                if key == "B":
                    records.append((cut, f"X{k:03b}", cert))
                    records.append((cut, f"Y{k:03b}", cert))
                elif key in ("F", f"F{k:03b}"):
                    records.append((cut, f"F{k:03b}", cert))
    jobs = sorted(
        {
            request(cut, k, key)
            for cut, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print("cases", len(records), "jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for cut, key, cert in records:
        v = check(cut, key, cert, prices, B)
        print(cut + "-" + key, v, flush=True)
        margins.append(v)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run(here, sorted(cuts()))
