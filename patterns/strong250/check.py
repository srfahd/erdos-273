"""Quarter tests in C with three low discounts and 270 in the progression of 30."""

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
    arms,
    base,
    inside,
    positions,
)

if "--fast" in sys.argv:
    from all270.signed import task
else:
    from row270.sieve import task


from close150.confirm import geometry, retained, factors


def request(cut, k, key):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    H = factors(cut, z, l, u, key[:4], i, "C")[0]
    if z > 1:
        H = ((Q(max(0, 8 - i), 1000 - i),) * 4,) * 2
    return geometry(cut, z, l, u)[0], (i, j, d), tuple(order), H


@cache
def raw(z, l, u, half, loc):
    # Return p times each compulsory length in thousandths.
    # Place 126 on third 0. Put the ninth of 378 in third 0 or 1,
    # then admit all thirds of 198 and all half/third pairs of 396.
    def lengths(q, y, x, j, r):
        a = (
            200
            + 240 * (z == 0)
            + 200 * (z == 0 and q % 2 == half)
            + 40 * (q % 2)
            + 200 * (q % 4 == 1)
            + 200 * (z == 0 and y == 0)
        )
        b = (
            (q % 2 == 0)
            + (loc in (0, 1, 3) and q == loc)
            + (z == 1) * (1 + (y % 3 == 0) + (x == y))
        )
        c = 1 + (z == 1) * (1 + (y % 3 == j) + (3 * (q % 2) + y % 3 == r))
        return 5 * a, 1000 * b, 1000 * c

    qs = [q for q in range(8) if inside(q, l, u)]
    opt = product(range(2), range(3), range(6)) if z else [(0, 0, 0)]
    return {tuple(tuple(lengths(q, y, *v) for q in qs) for y in range(9)) for v in opt}


@cache
def weights(z, l, u, half, loc, caps, n):
    # For p and cap d, vals stores p*(1000-d)*(1-H_p).
    # Subtracting 1000 gives the numerator for indicator zero.
    assert 77 <= n <= 81
    den = tuple(1000 - y for y in caps)
    pure_scale = prod(x * y for x, y in zip(P, den))
    means = Counter()
    pay = Counter()
    for rows in raw(z, l, u, half, loc):
        vals = tuple(
            tuple(
                tuple(
                    max(1000, min(x * p, 1000 * p - w))
                    for x, p, w in zip(den, P, widths)
                )
                for widths in row
            )
            for row in rows
        )

        def record(dest, k, vec):
            values = sorted(vec, reverse=True)
            dest[k, False] = max(dest[k, False], values[0])
            # Each physical ninth contributes nine rows. Losing 81-n
            # rows removes at least their count times the minimum.
            total = 9 * sum(values) - (81 - n) * values[-1]
            if dest is means:
                total -= 9 * sum(values[:3])
            dest[k, True] = max(dest[k, True], total)

        pure = [sorted((a * b * c for a, b, c in row), reverse=True) for row in vals]
        for a in range(1, 5):
            span = 2 ** (4 - max(l, a))
            record(pay, a, [sum(row[:span]) for row in pure])
        for bits in product(range(2), repeat=3):
            i, j, k = bits
            rows2 = [
                sorted(
                    (
                        (1000 if i else a - 1000)
                        * (1000 if j else b - 1000)
                        * (1000 if k else c - 1000)
                        for a, b, c in row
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


def low(cut, key, L, R):
    h = int(key[1])
    even = {10, 22, 28, 40, 70, 100, 280}
    if cut.endswith("D"):
        even.add(256)

    def admitted(m, r):
        z = 3 * (r % 2) + r % 3
        if m == 112:
            target = int(key[4])
            if target in (0, 1, 3):
                return r == 2 * target
            if target == 7:
                return r % 4 != 0
            return target == 9 or r % 2 == 1
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 == 2
        if m == 60:
            return z == 0 and r % 4 == 2 * h
        if m == 100:
            return r % 4 == 2
        if m in (88, 250):
            return r % 2 == 1
        if m in (30, 150, 270):
            return z == 0
        if m in (42, 66, 126, 198, 210, 330, 378, 396):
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
                    int(key[1]) if z == 0 else 0,
                    int(key[4]),
                    req[1],
                    len(shape[0]),
                )
            if key[:4] == "1110" and z == 0:
                excess = 80 * inside(1, l, u)
                if key[5] in "13" and inside(int(key[5]), l, u):
                    excess += 120 if key[5] == "1" else 80
                demand += v * Q(
                    excess * (len(shape[0]) - 72), 24 * 81 * (1000 - req[1][0])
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

    records = [
        (cut, path.stem.split("-")[1], json.load(gzip.open(path)))
        for cut in cuts
        for path in sorted(here.glob(cut + "-*.gz"))
    ]
    jobs = sorted(
        {
            request(cut, k, key)
            for cut, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print("files", len(records), "jobs", len(jobs), flush=True)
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
    from strong250.manifest import names

    run(here, names(here))
