"""Independent rank check for 150 in region one."""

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
    lcm,
    up,
    inside,
    positions,
)
from row270.sieve import ZERO
from columns1100.confirm import domain as grid

domain = cache(grid)

if "--fast" in sys.argv:
    from all270.signed import task
else:
    from row270.sieve import task


@cache
def retained(cut):
    return sorted(domain(cut)[0][1])


@cache
def geometry(cut, z, l, u):
    assert z in (0, 1, 3, 5) and l in (1, 2, 3) and 0 <= u < 2 ** (l - 1)
    if l == 1:
        return domain(cut)[z]
    assert z in (0, 1)
    n = len(domain(cut)[z][0][0])
    widths = (256 >> l,) * n
    fees = {}
    for m in retained(cut):
        h = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 243 // gcd(243, m)])
        fees[m] = up(Q(h, lcm(m, 256 * 243)))
    return (widths, 5), fees


def request(cut, k, key, mode="P"):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    H = factors(cut, z, l, u, key, i, mode)[0]
    return geometry(cut, z, l, u)[0], (i, j, d), tuple(order), H


@cache
def factors(cut, z, l, u, key, d, mode="P"):
    if z > 1:
        return (ZERO, ZERO), (ZERO, ZERO)
    q = 1000 - d
    s, h, p, j = map(int, key)
    widths = sorted(
        (200 if mode == "C" else 208)
        + 40 * (z == int(mode == "P"))
        + 200 * (z == 0)
        + 40 * (x % 2 == p)
        + 200 * (z == 0 and x % 2 == h)
        + 200 * (x == s)
        for x in range(4)
        if inside(x, l, u)
    )
    n = len(domain(cut)[z][0][0])
    hits = n - 72 if z == j else 0

    def rates(extra):
        return [Q(max(0, min(w + extra, 800) - d), q) for w in widths]

    lo = rates(0)
    hi = rates(200 if hits else 0)

    def blended(size):
        return [x + (y - x) * hits / size for x, y in zip(lo, hi)]

    def band(row):
        return (
            sum(row[2:]) / 2 if l == 1 else Q(),
            row[1] if l < 3 else Q(),
            row[0],
            row[0],
        )

    def means(row):
        out = []
        for a in range(1, 4):
            t = row[: 2 ** (3 - a)]
            out.append(sum(t) / len(t))
        return out

    return (band(lo), band(blended(n - 27))), (means(lo), means(blended(n)))


def low(cut, key, L, R, mode="P"):
    s, h, p, j = map(int, key)
    even = {10, 22, 28, 40, 70, 100, 250}
    if mode == "C":
        even.remove(250)
        even.add(280)
    if cut.endswith("D"):
        even.add(256)

    def admitted(m, r):
        z = 3 * (r % 2) + r % 3
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 == 2 * s
        if m == 60:
            return z == 0 and r % 4 == 2 * h
        if m == 100:
            return r % 4 == 2 * p
        if m == 88:
            return r % 2 == 1
        if m == 30:
            return z == 0
        if m == 150:
            return z == int(mode == "P")
        if m == 210:
            return z == int(mode != "F0")
        if mode == "C" and m == 250:
            return r % 2 == 1
        if m in (42, 66, 126) or (mode != "F0" and m in (198, 330, 378, 396)):
            return z == 1
        if m == 270:
            if mode == "F0":
                return j == 2 or (z >= 3 if j == 3 else z == j)
            return z < 2 and (j == 2 or j == z)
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


def check(cut, key, cert, prices, B, mode="P"):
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

            req = request(cut, k, key, mode)
            shape, fees = geometry(cut, *pos)
            weight += v
            H, pure = factors(cut, z, l, u, key, req[1][0], mode)
            assert H == req[-1]
            demand += v * Q(sum(shape[0]), 256 * 243)
            # Five whole restrictions coincide on a marked cell only
            # if 40 and 60 align and 270 is charged in region zero.
            if (
                key[3] == "0"
                and key[0] == key[1]
                and z == 0
                and inside(int(key[0]), l, u)
            ):
                excess = (
                    8 * (mode != "C") + 40 * (key[0] == key[2]) + 40 * (mode != "P")
                )
                demand += v * Q(
                    excess * (len(shape[0]) - 72), 24 * 81 * (1000 - req[1][0])
                )
            for n, cost in fees.items():
                a = min(3, (n & -n).bit_length() - 1)
                j = int(n % 9 != 0)
                factor = 1 - pure[j][a - 1]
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
            shape_bound = (
                refined_profile if z >= 3 and cut[0] in "35" else high_profile
            )(shape)
            for i in cells:
                t = H[int(i[1] == 1)][i[0] - 1]
                r = prod(
                    y if bit else (p - y - (5 * t if p == 5 else 0)) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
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
    gap = demand - low(cut, key, L, R, mode) - sum(high_total(X, *B))
    assert weight > 0 and gap > 0, (key, gap)
    return gap * 10**15 // weight


def run(here, cuts, mode="P"):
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
            request(cut, k, key, mode)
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
        v = check(cut, key, cert, prices, B, mode)
        print(cut + "-" + key, v, flush=True)
        margins.append(v)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    from close150.manifest import names

    run(here, names(here))
