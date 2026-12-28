"""Joint quarters and thirds with low prime discounts in 333T."""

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

addresses = ({0}, {1, 2}, {1}, {0, 2}, {2}, {0, 1})


from itertools import product
from columns1100.confirm import domain
from concurrent.futures import ProcessPoolExecutor

if "--fast" in sys.argv:
    from all270.signed import task
else:
    from row270.sieve import task


@cache
def geometry(z, l, u, h, widths):
    assert z in (0, 1, 3, 5) and 1 <= l <= 4 and 0 <= u < 2 ** (l - 1)
    if h is not None:
        assert (z == 0 and h == 6) or (z == 1 and l == 3 and h in range(6))
    if z >= 3 and widths:
        assert l == 1 or (l == 3 and u in (1, 3))
        a, b = widths
        na, nb, wa, wb = (41, 14, a, 47 - a) if z == 3 else (54, 54, b, 35 - b)
        if l == 1:
            line = (wa + wb,) * nb + (wa,) * (na - nb)
        else:
            line = (wa,) * na if u == 1 else (wb,) * nb
        fees = {}
        for m in domain("333T")[z][1]:
            count = sum(min(w, 256 // gcd(m, 256)) for w in line[: 243 // gcd(243, m)])
            fees[m] = up(Q(count, lcm(m, 256 * 243)))
        return (line, 5), fees
    if l == 1 and h is None:
        return domain("333T")[z]
    assert z < 2
    n = 81 if h is None else 72 if h == 6 else 27 * len(addresses[h])
    width = 256 >> l
    fees = {}
    for m in domain("333T")[z][1]:
        count = min(n, 243 // gcd(243, m)) * min(width, 256 // gcd(256, m))
        fees[m] = up(Q(count, lcm(m, 256 * 243)))
    return ((width,) * n, 5), fees


@cache
def grid(z, l, u, h):
    return [
        x
        for x in range(144)
        if 3 * (x % 2) + x % 3 == z
        and x // 2 % (2 ** (l - 1)) == u
        and (h in (None, 6) or x % 9 // 3 in addresses[h])
    ]


def widths(z, q, j, code):
    x, y, arm, pos, addr126, addr198 = code
    f = (
        208
        + 40 * (q % 2)
        + 200 * (q % 4 == 1)
        + (
            240 + 200 * (q % 2) + 200 * (j == 0) + 200 * (q == 3)
            if z == 0
            else 200 * (q % 2 and j % 3 == 0)
        )
    )
    s = 0 if z == 0 else 1 + (q % 2 == 0) + (j % 3 == addr126) + (x < 3 and j == x)
    if pos != 9:
        s += (z == 0 and q % 2 == 0) + (q == pos)
    t = 1 if z == 0 else 2 + (j % 3 == addr198) + (y < 6 and 3 * (q % 2) + j % 3 == y)
    return Q(f, 1000), Q(s, 7), Q(t, 11)


def band(row, a):
    n = 2 ** (4 - a)
    return sum(row[n // 2 : n], Q()) / (n - n // 2)


@cache
def factors(z, l, u, h, caps, code):
    # Larger weights occupy the inner ranks.
    if z >= 3:
        return ((Q(),) * 4,) * 2, {}, {}
    xx = [q for q in range(8) if q % (2 ** (l - 1)) == u]
    yy = [
        j
        for j in range(9)
        if (h != 6 or j) and (h in (None, 6) or j % 3 in addresses[h])
    ]
    gamma = [Q(1000, 1000 - d) for d in caps]
    alpha = [1 - g / p for g, p in zip(gamma, P)]

    def discounts(q, j):
        return tuple(
            min(a, max(Q(), 1 - g * (1 - w)))
            for a, g, w in zip(alpha, gamma, widths(z, q, j, code))
        )

    rows = [[discounts(q, j) for q in xx] for j in yy]

    def high(bits):
        def ratio(r):
            return prod(
                1 - v / a if a and not b else 1 for v, a, b in zip(r, alpha, bits)
            )

        return [sorted(map(ratio, row), reverse=True) for row in rows]

    W = {}
    for bits in product(range(2), repeat=3):
        work = high(bits)
        for a in range(l, 5):
            values = sorted(band(row, a) for row in work)
            W[bits, a, False] = values[-1]
            W[bits, a, True] = sum(values[:-3], Q()) / max(1, len(values) - 3)
    discount = []
    for a in range(1, 5):
        seq = sorted(band(sorted(v[0] for v in row), a) for row in rows)
        assert seq[0] == seq[2]
        discount.append((seq[0], sum(seq[3:], Q()) / max(1, len(seq) - 3)))
    pure = {}
    work = [sorted((prod(1 - t for t in v) for v in row), reverse=True) for row in rows]
    for a in range(1, 5):
        n = 2 ** (4 - max(l, a))
        values = [sum(row[:n]) / n for row in work]
        pure[a, False] = max(values)
        pure[a, True] = sum(values) / len(values)
    return tuple(zip(*discount)), W, pure


def request(k, code, widths):
    _, z, l, u, *part, a, b, c, order = k
    assert len(part) <= 1
    h = part[0] if part else None
    caps = a, b, c
    shape, _ = geometry(z, l, u, h, widths)
    return shape, caps, tuple(order), factors(z, l, u, h, caps, code)[0]


def allowed(m, r, code):
    x, y, arm, pos, addr126, addr198 = code
    q, d, z = r // 2, r % 9 // 3, 3 * (r % 2) + r % 3
    if m in (10, 22, 28, 40, 70, 100, 250):
        if r % 2:
            return False
    if m == 88:
        return r % 2 == 1 if arm == 8 else r % 8 == 2 * arm + 1
    if m == 112 and pos == 11:
        return r % 4 != 0
    if m == 112 and pos < 9:
        return r % 2 == 1 if pos == 8 else r % 16 == 2 * pos
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == 1
    if m == 100:
        return q % 2 == 1
    if m in (30, 150, 270):
        return z == 0
    if m in (42, 66):
        return z == 1
    if m == 60:
        return z == 0 and q % 2 == 1
    if m == 240:
        return z == 0 and q % 8 == 3
    if m == 180:
        return z == 1 and q % 2 == 1 and d == 0
    if m in (126, 198):
        return z == 1 and d == (addr126 if m == 126 else addr198)
    if m == 378 and x != 8:
        return z != 1 if x == 3 else z == 1 and d == x
    if m == 396 and y != 8:
        return z != 1 if y == 6 else z == 1 and 3 * (q % 2) + d == y
    return True


def parts(z, a):
    return range(2 ** (a - 1)) if z < 2 else (1, 3)


def check(code, widths, cert, B, jobs):
    X, D = Counter(), Counter()
    slopes = {}
    U = Counter()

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
    all_prices = {m: Counter() for m in set(mixed) | set(domain("333T")[0][1])}
    for k, v in cert:
        assert type(v) == int and (k[0] in ("eq", "t") or v > 0)
        tag, z = k[:2]
        assert type(z) == int and z in (0, 1, 2, 3, 5)
        assert all(type(u) == int for u in (k[1:-1] if tag == "p" else k[1:]))
        if tag == "t":
            _, z, l, u, j = k
            assert z < 2 and 0 <= j < 96 and cells[j][1] == 2 and cells[j][0] >= l
            assert z == 1 and l == 3 and 0 <= u < 4
            U[z, l, u, cells[j], 3] = -v * mass(cells[j])
        elif tag == "eq":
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
            _, z, l, u, *part, a, b, c, order = k
            assert len(part) <= 1
            h = part[0] if part else None
            assert all(type(x) == int for x in k[1:-1])
            caps = a, b, c
            assert all(0 <= p * x <= 1000 * (p - 1) for p, x in zip(P, caps))
            assert all(type(m) == int for m in order) and sorted(order) == sorted(mixed)
            shape, fees = geometry(z, l, u, h, widths)
            actual = grid(z, l, u, h)
            H, W, discount = factors(z, l, u, h, caps, code)
            prices = jobs[request(k, code, widths)]
            for m, price in (fees | prices).items():
                if h == 6 and m == 270:
                    continue
                if z < 2 and m in fees:
                    price *= discount[min(4, (m & -m).bit_length() - 1), m % 9 != 0]
                for residue in {x % gcd(144, m) for x in actual}:
                    all_prices[m][residue] += v * price
            if z == 0 and h != 6:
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
                F = (refined_profile if z >= 3 else high_profile)(shape)
                a = v * mass(i) * r * F[i[:2]]
                if z < 2 and a:
                    a *= W[i[2:], i[0], i[1] == 1]
                if h not in (6, None) and i[1] == 2 and a:
                    fraction = min(Q(len(shape[0]) * 9, 3 ** shape[1]), Q(1))
                    assign(z, l, u, base(i, b=1), fraction * a)
                    for digit in addresses[h]:
                        U[z, l, u, i, digit] += a
                else:
                    assign(z, l, u, i, a)
    for z, l, u, i in {k[:4] for k in U}:
        slope = max(U[z, l, u, i, b] for b in range(4))
        assign(z, l, u, i, slope)
        assign(z, l, u, base(i, b=1), -slope)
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
        max(f[r] for r in range(gcd(m, 144)) if allowed(m, r, code))
        for m, f in all_prices.items()
    ) / Q(S)
    demand += 88 * (penalty[1] + penalty[5] + penalty[3])
    demand += min(112 * (penalty[1] + penalty[5]), 88 * penalty[7])
    gap = demand - high - max_tail - cost
    margin = gap * 10**15 // weight
    print(tests, margin, flush=True)
    return margin


def manifest():
    data = {"outside378": ((3, 8, 8, 9), ()), "outside396": ((8, 6, 8, 9), ())}
    for a in (15, 16):
        for loss in (0, 4, 8, 12):
            b = a - loss
            if (a, b) != (15, 3):
                data[f"{a}-{b}"] = ((8, 8, 8, 9), (a, b))
    for pos in (1, 3, 7, 8):
        data[f"112-{pos}"] = ((8, 8, 8, pos), (15, 3))
    data["88-A"] = ((8, 8, 1, 9), (15, 3))
    for x, y in [(0, 8), (2, 8)] + [(1, i) for i in range(6)]:
        data[f"joint-{x}{y}"] = ((x, y, 3, 0), (15, 3))
    data["fast12"] = ((8, 8, 3, 0), (15, 3))
    data = {name: ((*key, 1, 2), shape) for name, (key, shape) in data.items()}
    data["same00"] = ((8, 8, 8, 10, 0, 0), ())
    for i, j in ((0, 1), (1, 0), (1, 1)):
        for t in (0, 1):
            data[f"pair{i}{j}-{t}"] = ((8, 8, 8, 11 * t, i, j), ())
    assert set(data) == {f.stem for f in here.glob("*.gz")}
    return data


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    data = manifest()
    records = [
        (code, widths, json.load(gzip.open(here / (name + ".gz"))))
        for name, (code, widths) in data.items()
    ]
    jobs = sorted(
        {
            request(k, code, widths)
            for code, widths, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print(len(jobs), "orders", flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for name, (code, widths, cert) in zip(data, records):
        print(name, end=" ", flush=True)
        margins.append(check(code, widths, cert, B, prices))
    assert min(margins) > 0
    print("PASS")


if __name__ == "__main__":
    main()
