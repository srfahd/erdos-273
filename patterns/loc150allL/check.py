"""Exact binary comparisons in 0101100 with 150 in region 1."""

from collections import Counter
from pathlib import Path
from functools import cache
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "trim162"))
from trim162.confirm import (
    Q,
    S,
    P,
    mixed,
    cells,
    prod,
    gcd,
    lcm,
    tail,
    up,
    refined_profile,
    high_profile,
    tables,
    revised,
    forms,
    mass,
    high_total,
    group,
    base,
)


from itertools import product
from columns1100.confirm import domain
from agree.confirm import cuts

domain = cache(domain)
from concurrent.futures import ProcessPoolExecutor

if "--fast" in sys.argv:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from row270.sieve import accelerate as task
else:
    from row270.sieve import task


@cache
def geometry(z, l, u, cut):
    assert z in (0, 1, 3, 5) and 1 <= l <= 3 and 0 <= u < 2 ** (l - 1)
    if l == 1:
        return domain(cut)[z]
    assert z < 2
    n = len(domain(cut)[z][0][0])
    width = 256 >> l
    fees = {}
    for m in domain(cut)[z][1]:
        count = min(n, 243 // gcd(243, m)) * min(width, 256 // gcd(256, m))
        fees[m] = up(Q(count, lcm(m, 256 * 243)))
    return ((width,) * n, 5), fees


@cache
def grid(z, l, u):
    return [
        x
        for x in range(144)
        if 3 * (x % 2) + x % 3 == z and x // 2 % (2 ** (l - 1)) == u
    ]


def band(row, a):
    n = 2 ** (4 - a)
    return sum(row[n // 2 : n], Q()) / (n - n // 2)


@cache
def factors(z, l, u, caps, code, n):
    gamma = [Q(1000, 1000 - d) for d in caps]
    alpha = [1 - g / p for g, p in zip(gamma, P)]
    branch, side, half, per = code
    qs = [q for q in range(8) if q % (2 ** (l - 1)) == u]

    def weights(q, y, j):
        if z < 2:
            f = (
                200
                + 200 * (z == 0)
                + 40 * (z == 1)
                + 8 * (branch == "F")
                + 40 * (q % 2 == per)
                + 200 * (q % 4 == side)
            )
            f += 200 * (z == 1 and q % 2 == half)
            s = (z == 1) + (q % 2 == 0) + (branch == "F" and z == 1 and y == 0)
            t = 1 + (z == 1)
        else:
            f, s, t = 0, 0, 0
        widths = Q(f, 1000), Q(s, 7), Q(t, 11)
        h = tuple(
            min(a, max(Q(), 1 - g * (1 - w))) for a, g, w in zip(alpha, gamma, widths)
        )
        extra = Q()
        if z < 2:
            boosted = min(alpha[1], max(Q(), 1 - gamma[1] * (1 - Q(s + 1, 7))))
            extra = (boosted - h[1]) * max(Q(), 1 - h[0] - (2 + z) * gamma[0] / 5)
        return h, extra

    def high(pair, bits):
        h, extra = pair
        a, b, c = [
            1 - d / g if g and not bit else 1 for d, g, bit in zip(h, alpha, bits)
        ]
        v = a * b
        if bits[:2] == (0, 0) and extra:
            v -= extra / (alpha[0] * alpha[1])
        assert 0 <= v <= 1
        return v * c

    def pure(pair):
        (a, b, c), extra = pair
        return ((1 - a) * (1 - b) - extra) * (1 - c)

    W, fees = Counter(), Counter()
    for j in (0,):
        rows = [[weights(q, y, j) for q in qs] for y in range(3 if z < 2 else 1)]
        row = sorted(h[0] for h, _ in rows[0])
        saving = tuple(band(row, a) if a >= l else Q() for a in range(1, 5))
        for bits in product(range(2), repeat=3):
            work = [sorted((high(p, bits) for p in r), reverse=True) for r in rows]
            for a in range(l, 5):
                seq = sorted((band(r, a) for r in work), reverse=True)
                outer = (
                    seq[0] if z >= 3 else (27 * seq[1] + (n - 54) * seq[2]) / (n - 27)
                )
                for flag, v in enumerate((seq[0], outer)):
                    key = bits, a, bool(flag)
                    W[key] = max(W[key], v)
        work = [sorted((pure(p) for p in r), reverse=True) for r in rows]
        for a in range(1, 5):
            k = 2 ** (4 - max(l, a))
            seq = sorted((sum(r[:k], Q()) / k for r in work), reverse=True)
            mean = seq[0] if z >= 3 else (27 * sum(seq, Q()) - (81 - n) * seq[-1]) / n
            for flag, v in enumerate((seq[0], mean)):
                key = a, bool(flag)
                fees[key] = max(fees[key], v)
    return (saving, saving), W, fees


def request(k, code, cut):
    _, z, l, u, a, b, c, order = k
    caps = a, b, c
    shape, _ = geometry(z, l, u, cut)
    return shape, caps, tuple(order), factors(z, l, u, caps, code, len(shape[0]))[0]


@cache
def residues(z, l, u, g):
    return {x % g for x in grid(z, l, u)}


def allowed(m, r, code, cut):
    branch, side, half, per = code
    q, z = r // 2, 3 * (r % 2) + r % 3
    if m in (10, 22, 28, 40, 70, 88, 100) and r % 2:
        return False
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == side
    if m == 100:
        return r % 4 == 2 * per
    if m == 30:
        return z == 0
    if m == 126:
        return branch == "X" or (z == 1) == (branch == "F")
    if m == 250:
        return r % 2 == (branch == "X")
    if m in (42, 66, 150, 210):
        return z == 1
    if m == 60:
        return z == 1 and q % 2 == half
    if cut == "LSX":
        if m == 108:
            return z in (0, 1)
        if m == 162:
            return z in (3, 5)
    if m == 96 and cut.endswith("B"):
        return z in (0, 1, int(cut[0]))
    if m == 486 and cut.endswith("S"):
        return z in (3, 5)
    if m == 192 and cut.endswith("O"):
        return z in (0, 1, int(cut[0]))
    if m == 256 and cut.endswith("D"):
        return r % 2 == 0
    return True


def parts(z, a):
    return range(2 ** (a - 1)) if z < 2 else (1, 3)


def check(code, cut, cert, B, jobs):
    X, D = Counter(), Counter()
    slopes = {}

    def assign(z, l, u, i, a):
        if not a:
            return
        if l == 1:
            X[group(z, i)] += a
            return
        assert i[0] >= l
        d0 = 1 if z < 2 else 2
        X[group(z, base(i, a=d0))] += a
        for depth in range(d0 + 1, i[0] + 1):
            cell = group(z, base(i, a=depth))
            for h in parts(z, depth):
                if (h - u) % 2 ** (min(depth, l) - 1) == 0:
                    D[cell, h] += a

    tests, demand, weight = 0, Q(), 0
    rates = Counter()
    all_prices = {m: Counter() for m in set(mixed) | set(domain(cut)[0][1])}
    for k, v in cert:
        assert type(v) == int and (k[0] == "eq" or v > 0)
        tag, z = k[:2]
        assert type(z) == int and z in (0, 1, 2, 3, 5)
        assert all(type(u) == int for u in (k[1:-1] if tag == "p" else k[1:]))
        if tag == "eq":
            _, z, j = k
            assert type(j) == int and (24 if z < 2 else 48) <= j < 96 and z != 2
            assert z % 3 == 0 or cells[j][1]
            key = group(z, cells[j])
            assert key not in slopes
            slopes[key] = -v * mass(cells[j])
        elif tag == "H":
            _, z, j = k
            assert type(j) == int and 0 <= j < len(forms)
            for i, sign in forms[j]:
                X[group(z, i)] += sign * v
        elif tag == "D":
            _, z, h, j, i = k
            assert all(type(u) == int for u in k[1:])
            assert z != 2 and (24 if z < 2 else 48) <= j < i < 96
            lo, hi = cells[j], cells[i]
            assert lo[0] == hi[0] and h in parts(z, hi[0])
            assert all(a <= b for a, b in zip(lo, hi))
            D[group(z, hi), h] += v * mass(hi)
            D[group(z, lo), h] -= v * mass(hi)
        else:
            assert tag == "p"
            _, z, l, u, a, b, c, order = k

            assert all(type(x) == int for x in k[1:-1])
            caps = a, b, c
            assert all(0 <= p * x <= 1000 * (p - 1) for p, x in zip(P, caps))
            assert all(type(m) == int for m in order) and sorted(order) == sorted(mixed)
            shape, fees = geometry(z, l, u, cut)
            actual = grid(z, l, u)
            H, W, discount = factors(z, l, u, caps, code, len(shape[0]))
            prices = jobs[request(k, code, cut)]
            for m, price in (fees | prices).items():

                if m in fees:
                    price *= discount[min(4, (m & -m).bit_length() - 1), m % 9 != 0]
                for residue in residues(z, l, u, gcd(144, m)):
                    all_prices[m][residue] += v * price
            tests += 1
            weight += v
            demand += v * Q(sum(shape[0]), 256 * 3 ** shape[1])
            gamma = [Q(1000, 1000 - x) for x in caps]
            for j, g in tail:
                rate = v * prod(y for p, y in zip(P, gamma) if not g % p)
                if g % 5:
                    rate *= 1 - H[0][-1]
                for r in {x % (16 * 9**j) for x in actual}:
                    rates[j, g, r] += rate
            for i in cells:
                r = prod(
                    y if bit else (p - y) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                F = (refined_profile if z >= 3 and cut[0] in "35" else high_profile)(
                    shape
                )
                a = v * mass(i) * r * F[i[:2]]
                if a:
                    a *= W[i[2:], i[0], i[1] == 1]
                assign(z, l, u, i, a)
    for z, i in {cell for cell, h in D} | set(slopes):
        slope = max(D[(z, i), h] for h in parts(z, i[0]))
        if (z, i) in slopes:
            slope = max(slope, slopes[z, i])
        X[z, i] += slope
        X[z, base(i, a=i[0] - 1)] -= slope
    high = sum(high_total(X, *B))
    max_tail = sum(
        t * max(rates[j, g, r] for r in range(16 * 9**j)) for (j, g), t in tail.items()
    )

    cost = sum(
        max(f[r] for r in range(gcd(m, 144)) if allowed(m, r, code, cut))
        for m, f in all_prices.items()
    ) / Q(S)
    gap = demand - high - max_tail - cost
    margin = gap * 10**15 // weight
    return tests, margin


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    records = []
    for path in sorted(here.glob("*.gz")):
        cut, orientation = path.stem.split("-")
        cert = json.load(gzip.open(path))
        orientations = set(product(range(2), repeat=3))
        assert cut in cuts()
        if orientation == "B":
            cases = product(("X", "Y"), sorted(orientations))
        elif orientation=="F":
            cases = product(("F",),sorted(orientations))
        else:
            assert orientation[0] == "F"
            cases = [("F", tuple(map(int, orientation[1:])))]
        for branch, bits in cases:
            assert bits in orientations
            code = (branch, *bits)
            name = cut + "-" + "".join(map(str, code))
            records.append((name, code, cut, cert))
    jobs = sorted(
        {
            request(k, code, cut)
            for _, code, cut, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print(len(jobs), "orders", flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    total = 0
    for name, code, cut, cert in records:
        tests, margin = check(code, cut, cert, B, prices)
        margins.append(margin)
        total += tests
        print(name, tests, margin, flush=True)
    assert min(margins) > 0
    print("PASS", len(records), total, min(margins))


if __name__ == "__main__":
    main()
