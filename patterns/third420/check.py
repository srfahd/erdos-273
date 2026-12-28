"""Exact quarter comparison for a separated 420 in the half opposite 28 in an assigned grid."""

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

from close150.confirm import geometry, retained

sys.path.insert(0, str(here.parent / "join210"))
from join210.check import files, grid

if grid == "555T":
    here = here / grid

if "--paired" in sys.argv:
    from digit210.speclib import shared_price as special
else:
    from join210.double import special
from nested import nested

if "--fast" in sys.argv:
    from all270.signed import task
else:
    from row270.sieve import task


def compute_price(job):
    req, flag = job
    if flag == 2:
        return nested(req)
    return special(req) if flag else task(req)


@cache
def bands(z, l, u, key, i, n=81):
    # Inner and outer ternary strips. Binary ranks 1, 2, 3 and >=4.
    if z > 1:
        return ((Q(),) * 4,) * 2
    s, h, p, j = map(int, key)
    widths = sorted(
        208
        + 240 * (z == 0)
        + 200 * (q == s)
        + 200 * (z == 0 and q % 2 == h)
        + 40 * (q % 2 == p)
        for q in range(4)
        if inside(q, l, u)
    )

    def band(extra):
        rows = [
            Q(max(0, min(w + extra, 600 if z == j == 1 else 800) - i), 1000 - i)
            for w in widths
        ]
        return (
            sum(rows[2:], Q()) / 2 if l == 1 else Q(),
            rows[1] if l < 3 else Q(),
            rows[0],
            rows[0],
        )

    lo = band(0)
    hi = band(200 if z == j else 0)
    return lo, tuple((45 * a + (n - 72) * b) / (n - 27) for a, b in zip(lo, hi))


def request(cut, k, key):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    shape = geometry(cut, z, l, u)[0]
    H = bands(z, l, u, key[:4], i, n=len(shape[0]))
    flag = int(z == 1 and j <= 714)
    if flag and l >= 2 and u % 2 == 1 and i <= 600:
        flag = 2
    return (shape, (i, j, d), tuple(order), H), flag


@cache
def weights(z, l, u, key, caps, n):
    assert 77 <= n <= 81
    s, h, p, j = map(int, key[:4])
    qs = [q for q in range(8) if inside(q, l, u)]
    den = tuple(1000 - y for y in caps)
    d, e, f = den

    def cell(q, y, X):
        a = (
            208
            + 240 * (z == 0)
            + 200 * (q % 4 == s)
            + 200 * (z == 0 and q % 2 == h)
            + 40 * (q % 2 == p)
            + 200 * (z == j and y == X)
        )
        b = (q % 2 == 0) + z * (1 + (y % 3 == 0))
        c = 1 + z
        # A, B and C scale 1-H by p*(1000-cap). G uses b+2/7.
        A = max(1000, min(d * 5, 5000 - 5 * a))
        B = max(1000, min(e * 7, 7000 - 1000 * b))
        C = max(1000, min(f * 11, 11000 - 1000 * c))
        G = max(1000, min(e * 7, 5000 - 1000 * b))
        mid = max(1000, min(e * 7, 6000 - 1000 * b))
        if z == 0:
            bonus = max(0, A - 2000) * (B - mid)
        elif q % 2:
            bonus = max(0, A - 2000) * (B - mid) + max(0, A - 3000) * (mid - G)
        else:
            bonus = max(0, A - 3000) * (B - G)
        return A, B, C, bonus

    ans, fees = Counter(), Counter()
    for X in range(1 + int(z == j == 1)):
        rows = [[cell(q, y, X) for q in qs] for y in range(9)]
        for bits in product(range(2), repeat=3):
            i, k, t = bits
            sc = prod(x * (1 if ind else p - 1) for x, ind, p in zip(den, bits, P))

            def value(A, B, C, b):
                return (
                    (1000 if i else A - 1000) * (1000 if k else B - 1000)
                    - (b if not i + k else 0)
                ) * (1000 if t else C - 1000)

            cols = [sorted((value(*c) for c in r), reverse=True) for r in rows]
            for a in range(l, 5):
                w = 2 ** (4 - a)
                vals = sorted(sum(r[w // 2 : w]) for r in cols)
                D = sc * max(1, w // 2)
                ans[a, bits, False] = max(ans[a, bits, False], Q(vals[-1], D))
                ans[a, bits, True] = max(
                    ans[a, bits, True],
                    Q(sum(vals[:6]) * 9 - vals[0] * (81 - n), (n - 27) * D),
                )
        cols = [
            sorted(((A * B - b) * C for A, B, C, b in r), reverse=True) for r in rows
        ]
        for a in range(1, 5):
            w = 2 ** (4 - max(a, l))
            D = 5 * 7 * 11 * d * e * f * w
            vals = sorted(sum(r[:w]) for r in cols)
            fees[a, False] = max(fees[a, False], Q(vals[-1], D))
            fees[a, True] = max(
                fees[a, True], Q(9 * sum(vals) - vals[0] * (81 - n), n * D)
            )
    return ans, fees


def low(cut, key, L, R):
    ss, h, pp, j = map(int, key[:4])
    even = {10, 22, 28, 40, 70, 100, 250}
    if cut.endswith("D"):
        even.add(256)

    def admitted(m, r):
        z = 3 * (r % 2) + r % 3
        if m == 198 and key[4:]:
            return (z == 1) == (key[4:] == "Y")
        if m == 420:
            return z == 1 and r % 4 == 2
        if m == 270:
            return j == 2 or (z >= 3 if j == 3 else z == j)
        if m == 486 and cut.endswith("S"):
            return z in (3, 5)
        if m == 96 and cut.endswith("B"):
            return z != 8 - int(cut[0])
        if m == 192 and cut.endswith("O"):
            return z != 8 - int(cut[0])
        if cut == "LSX" and m in (108, 162):
            return (z < 2) == (m == 108)
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 == 2 * ss
        if m == 60:
            return z == 0 and r % 4 == 2 * h
        if m == 100:
            return r % 4 == 2 * pp
        if m == 88:
            return r % 2 == 1
        if m in (30, 150):
            return z == 0
        if m in (42, 66, 126, 210):
            return z == 1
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

            req, flag = request(cut, k, key)
            shape, fees = geometry(cut, *pos)
            weight += v
            H = req[-1]
            demand += v * Q(sum(shape[0]), 256 * 243)
            if z < 2:
                w, pure = weights(z, l, u, key[:4], req[1], len(shape[0]))
            if (
                key[3] == "0"
                and key[0] == key[1]
                and z == 0
                and inside(int(key[0]), l, u)
            ):
                excess = 48 + 40 * (key[0] == key[2])
                demand += v * Q(
                    excess * (len(shape[0]) - 72), 24 * 81 * (1000 - req[1][0])
                )
            for m, cost in fees.items():
                a = min(4, (m & -m).bit_length() - 1)
                factor = pure[a, m % 9 != 0] if z < 2 else 1 - H[0][0]
                L[pos, m] += v * cost * factor
            for n, cost in prices[req, flag].items():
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


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    tables(note)
    B = revised(note, update)
    records = [(*f.stem.split("-"), json.load(gzip.open(f))) for f in files(here)]
    jobs = sorted(
        {
            request(cut, k, key)
            for cut, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print(
        "files",
        len(records),
        "jobs",
        len(jobs),
        "nested jobs",
        sum(flag == 2 for req, flag in jobs),
        flush=True,
    )
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(compute_price, jobs, chunksize=4)))
    margins = []
    for cut, key, cert in records:
        gap = check(cut, key, cert, prices, B)
        print(cut + "-" + key, gap, flush=True)
        margins.append(gap)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
