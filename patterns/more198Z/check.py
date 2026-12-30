"""Exact binary comparisons in 0100000 with specified locations of 198, 270 and 330."""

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
from row270.sieve import histogram, A, J, experiment

domain = cache(domain)
from concurrent.futures import ProcessPoolExecutor

if "--fast" in sys.argv:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from row270.sieve import accelerate as task
elif "--signed" in sys.argv:
    from all270.signed import task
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


def widths(z, q, j, code):
    side, half, per, z198, z270, lost0, lost1 = code
    f = (
        208
        + 200 * (z == z270 and j == 0)
        + 240 * (z == 0)
        + 40 * (q % 2 == per)
        + 200 * (q % 4 == side)
        + 200 * (z == 0 and q % 2 == half)
    )
    s = (z == 1) + (q % 2 == 0) + (z == 1 and z270 == 0 and j % 3 == 0)
    t = 1 + (z == 0)
    return Q(f, 1000), Q(s, 7), Q(t, 11)


def band(row, a):
    n = 2 ** (4 - a)
    return sum(row[n // 2 : n], Q()) / (n - n // 2)


@cache
def factors(z, l, u, caps, code):
    # Larger weights occupy the inner ranks.
    if z >= 3:
        return ((Q(),) * 4,) * 2, {}, {}
    xx = [q for q in range(8) if q % (2 ** (l - 1)) == u]
    yy = range(9)
    k = code[5 + z]
    assert 0 <= k <= 4
    gamma = [Q(1000, 1000 - d) for d in caps]
    alpha = [1 - g / p for g, p in zip(gamma, P)]

    def discounts(q, j):
        return tuple(
            min(a, max(Q(), 1 - g * (1 - w)))
            for a, g, w in zip(alpha, gamma, widths(z, q, j, code))
        )

    rows = [[discounts(q, j) for q in xx] for j in yy]

    # In 000 and 010 account for the private classes on the common digit G.
    def gain(q, j, r):
        if code[3] != 0 or (z == 0 and code[4] == 1):
            return Q()
        w = widths(z, q, j, code)[1] + Q(1 + z, 7)
        delta = min(alpha[1], max(Q(), 1 - gamma[1] * (1 - w))) - r[1]
        outside = 2 + z - int(z == 1 and q % 4 == code[0])
        return delta * max(Q(), 1 - r[0] - outside * gamma[0] / 5)

    bonus = [[gain(q, j, r) for q, r in zip(xx, row)] for j, row in enumerate(rows)]

    def high(bits):
        def ratio(q, j, r, saving):
            mult = [1 - v / a if a and not b else 1 for v, a, b in zip(r, alpha, bits)]
            value = mult[0] * mult[1]
            if bits[:2] == (0, 0) and saving:
                assert alpha[0] > 0 and alpha[1] > 0
                value -= saving / (alpha[0] * alpha[1])
            if bits[0] == 2:
                value *= 1 - Q(max(0, 1000 * widths(z, q, j, code)[0] - 800), 160)
            assert 0 <= value <= 1
            return value * mult[2]

        return [
            sorted((ratio(q, j, r, x) for q, r, x in zip(xx, row, bonus[j])), reverse=True)
            for j, row in enumerate(rows)
        ]

    W = {}
    rank_one = z == 0 and code[4] == 1 and code[0] == code[1]
    for bits in product(range(2 + rank_one), range(2), range(2)):
        work = high(bits)
        for a in range(l, 5):
            values = [band(row, a) for row in work]
            assert values[0] == min(values)
            values.sort()
            W[bits, a, False] = values[-1]
            W[bits, a, True] = (9 * sum(values[:-3], Q()) - k * values[0]) / (54 - k)
    discount = []
    for a in range(1, 5):
        seq = sorted(band(sorted(v[0] for v in row), a) for row in rows)
        assert seq[0] == seq[2]
        discount.append((seq[0], (9 * sum(seq[3:], Q()) - k * seq[-1]) / (54 - k)))
    pure = {}
    work = [
        sorted((((1 - r[0]) * (1 - r[1]) - x) * (1 - r[2])
                for r, x in zip(row, bonus[j])), reverse=True)
        for j, row in enumerate(rows)
    ]
    for a in range(1, 5):
        n = 2 ** (4 - max(l, a))
        values = [sum(row[:n]) / n for row in work]
        pure[a, False] = max(values)
        assert values[0] == min(values)
        pure[a, True] = (9 * sum(values) - k * values[0]) / (81 - k)
    return tuple(zip(*discount)), W, pure


def request(k, code, cut):
    _, z, l, u, a, b, c, order = k

    caps = a, b, c
    shape, _ = geometry(z, l, u, cut)
    side, half, per = code[:3]
    strip = 0
    delta = Q()
    if (
        z == 0
        and (code[4] == 1 or code[3] == 0)
        and side == half
        and side % 2 ** (l - 1) == u
        and a <= 448
        and tuple(order[:4]) == (10, 30, 150, 250)
    ):
        # A negative strip indicates the extra saving only on ternary rank 1.
        strip = l if code[4] else -l
        credit = (48 + 40 * (side == per)) if code[4] else (29 + 45 * (side == per))
        delta = Q(credit, (1000 - a) * (2 if l == 1 else 1))
    return (shape, caps, tuple(order), factors(z, l, u, caps, code)[0]), strip, delta


def evaluate(req):
    original, strip, delta = req
    gross = task(original)
    if not strip:
        return gross
    shape, caps, order, bands = original
    eligible = {
        m: (a, b, 0, d, e) for m, (a, b, c, d, e) in mixed.items() if c <= 1 and d + e
    }
    if "--fast" in sys.argv:
        from row270.sieve import accelerated
        from copy import copy

        p = copy(accelerated(shape))
        p.labels = mixed | eligible
        perm = sorted(order, key=lambda m: m not in eligible)
        prices = {m: 0 for m in eligible}
        for row in ((1,) if strip < 0 else (0, 1)):
            partial = p.prices((row, abs(strip) - 1), dict(zip(P, caps)), 0, perm)
            for m in eligible:
                prices[m] += max(0, partial[m] - 1)
    else:
        events = [
            (
                n,
                {
                    m: (c, d, e)
                    for m, (a, b, c, d, e) in eligible.items()
                    if a <= x and b <= y
                },
            )
            for (x, y), (n, _) in histogram(shape, A, J).items()
            if min(x, 3) == abs(strip) and (strip > 0 or y == 1)
        ]
        raw = experiment(caps, 5, 0)(order, events)
        prices = {m: max(0, raw[m] - 1) for m in eligible}
    for m, cost in prices.items():
        gross[m] = max(0, gross[m] - cost * delta.numerator // delta.denominator)
    return gross


@cache
def residues(z, l, u, g):
    return {x % g for x in grid(z, l, u)}


def allowed(m, r, code, at330, cut):
    side, half, per, z198, z270, lost0, lost1 = code
    q, d, z = r // 2, r % 9 // 3, 3 * (r % 2) + r % 3
    if m in (10, 22, 28, 40, 70, 88, 100, 250) and r % 2:
        return False
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == side
    if m == 100:
        return q % 2 == per
    if m in (30, 150, 66):
        return z == 0
    if m == 270:
        return z == z270
    if m == 330:
        return z in at330
    if m in (42, 210):
        return z == 1
    if m == 60:
        return z == 0 and q % 2 == half
    if m == 126:
        return z == 1
    if m == 198:
        return z == z198
    if (z198, z270, at330) == (0, 1, (0,)) and m == 396:
        return z == 0
    if z198 == 0 and at330 == (0,) and m in (112, 196):
        return r % 2 == 0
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


def check(code, cut, at330, cert, B, jobs, *, report=None):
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
    penalty = Counter()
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
            H, W, discount = factors(z, l, u, caps, code)
            prices = jobs[request(k, code, cut)]
            for m, price in (fees | prices).items():

                if z < 2 and m in fees:
                    price *= discount[min(4, (m & -m).bit_length() - 1), m % 9 != 0]
                for residue in residues(z, l, u, gcd(144, m)):
                    all_prices[m][residue] += v * price
            if z == 0:
                for q in {x // 2 % 8 for x in actual}:
                    penalty[q] += Q(v, 432 * (1000 - a))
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
                if z < 2 and a:
                    a *= W[i[2:], i[0], i[1] == 1]
                if (
                    z == 0
                    and code[4] == 1
                    and code[0] == code[1]
                    and i[2] == 0
                    and F[i[:2]]
                ):
                    # Use monotonicity on the binary upper bound after compression.
                    b = i[0], i[1] == 1
                    diff = W[(1, *i[3:]), *b] - W[(2, *i[3:]), *b]
                    assert diff >= 0
                    tailratio = prod(
                        y if bit else (p - y) / (p - 1)
                        for p, y, bit in zip(P[1:], gamma[1:], i[3:])
                    )
                    a -= v * mass(i) * F[i[:2]] * tailratio * gamma[0] * diff / 5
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
        max(f[r] for r in range(gcd(m, 144)) if allowed(m, r, code, at330, cut))
        for m, f in all_prices.items()
    ) / Q(S)
    side, half, per = code[:3]
    if side == half and code[4] == 0:
        d = 48 + 40 * (side == per)
        c1 = penalty[side] + penalty[side + 4]
        c3 = penalty[side + 2] + penalty[side + 6]
        demand += Q(9 - code[5], 9) * (d * c1 + min((200 - d) * c1, d * c3))
    gap = demand - high - max_tail - cost
    margin = gap * 10**15 // weight
    if report is not None:
        report(all_prices, weight, gap)
    return tests, margin


def manifest(directory=here):
    for path in sorted(directory.glob("*.gz")):
        cut, triple, bits = path.stem.split("-")
        assert len(triple) == len(bits) == 3 and set(triple[:2] + bits) <= set("01")
        z198, z270 = map(int, triple[:2])
        assert triple in ("000", "010", "100", "101", "10J")
        at330 = (0, 1) if triple[-1] == "J" else (int(triple[-1]),)
        k0, k1 = (81 - len(domain(cut)[z][0][0]) for z in (0, 1))
        code = tuple(map(int, bits)) + (z198, z270, k0, k1)
        yield path.stem, code, cut, at330


def main(directory=here):
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    prefix = sys.argv[5] if len(sys.argv) > 5 else ""
    assert prefix in ("", "000", "010", "10")
    records = [
        (name, code, cut, at330, json.load(gzip.open(directory / (name + ".gz"))))
        for name, code, cut, at330 in manifest(directory)
        if name.split("-")[1].startswith(prefix)
    ]
    jobs = sorted(
        {
            request(k, code, cut)
            for _, code, cut, _, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print(len(jobs), "orders", flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(evaluate, jobs, chunksize=4)))
    margins = []
    total = 0
    for name, code, cut, at330, cert in records:
        tests, margin = check(code, cut, at330, cert, B, prices)
        margins.append(margin)
        total += tests
        print(name, tests, margin, flush=True)
    assert min(margins) > 0
    print("PASS", len(records), total, min(margins))


if __name__ == "__main__":
    main()
