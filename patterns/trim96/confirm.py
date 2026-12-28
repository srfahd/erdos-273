"""Price four quarters, reserving 96, on the original integer grid with the independent rank kernel."""

from pathlib import Path
from functools import cache
from concurrent.futures import ProcessPoolExecutor
from itertools import chain
from collections import Counter
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "rederive339"))
from high389.confirm import revised
from rebuild import tables, forms, mass, high_total, base, group
from kernel import (
    cells,
    mixed,
    pure,
    P,
    Q,
    S,
    up,
    gcd,
    lcm,
    prod,
    tail,
    ranks,
    profile,
    experiment,
)

head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
rest = sorted(set(pure + [108]) - {96})
assert len(rest) == 32 and len(mixed) == 517


def inside(q, l, u):
    return q % 2 ** (l - 1) == u


def canonical(r):
    # Already normalized with 40 = 0 mod 8. Toggle digit 3 inside the
    # opposite half only, then send the digits 4 and 5 to the target.
    assert 0 <= r < 96 and not r % 2 and r % 3 < 2
    slot = r % 8
    if slot == 6:
        slot = 2
    return next(t for t in range(24) if t % 8 == slot and t % 3 == r % 3)


def normalize():
    # A binary change acts on all labels simultaneously. Check the
    # preservation of every binary congruence partition through level 5.
    cases = Counter()
    for r in range(96):
        if r % 2 or r % 3 == 2:
            continue
        t = canonical(r)
        cases[t] += 1
        mask = (r ^ t) & 24

        def perm(u):
            if u % 2:
                return u
            return u ^ (4 if r % 8 == 6 and u % 4 == 2 else 0) ^ mask

        assert perm(r) % 32 == t % 32 and r % 3 == t % 3
        assert perm(0) % 8 == 0
        assert sorted(map(perm, range(32))) == list(range(32))
        for d in (2, 4, 8, 16, 32):
            assert all(perm(x) % d == perm(x % d) % d for x in range(32))
    assert cases == {0: 4, 4: 4, 10: 8, 12: 4, 16: 4, 18: 8}
    return cases


@cache
def geometry(z, l, u, r):
    assert z in (0, 1, 3, 5) and l in (1, 2, 3) and 0 <= u < 2 ** (l - 1)
    assert l == 1 or z < 2
    # Preimages on the original integer grid with the +1 translation.
    old = [
        x
        for x in range(144)
        if (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z
        and inside((x + 1) // 2, l, u)
        and all(x % m != t for m, t in head.items())
    ]
    prices = {
        m: up(Q(max(Counter(x % gcd(m, 144) for x in old).values()), lcm(m, 144)))
        for m in rest
    }
    # Remove a congruence modulo 96 only from the demand and the mixed
    # and high profiles. Keep all other pure prices at pre-removal levels.
    live = [x for x in range(864) if x % 144 in old and (x + 1) % 96 != r]
    widths = tuple(sorted(Counter(x % 27 for x in live).values(), reverse=True))
    affected = int(z == r % 3 and inside(r // 2, l, u))
    assert widths == {3: (6,) * 3 + (2,) * 3, 5: (6,) * 6}.get(
        z, (32 // 2**l - affected,) * 9
    )
    # The independent kernel takes widths in sixteenths.
    return tuple(Q(w, 2) for w in widths), prices


@cache
def high_profile(shape):
    hist = profile(shape, 5, 3)
    result = {}
    for a in range(1, 6):
        for b in range(4):
            n = (8, 4, 2, 1, 1)[a - 1] * (18, 6, 2, 1)[b]
            k = min(a, 4), min(b, 2)
            v = Q(hist[a, b], n)
            assert 0 <= v <= 1
            if len(shape) == 9 and a >= 4:
                assert v == int(b >= 1)
            if k in result:
                assert result[k] == v
            result[k] = max(v, result.get(k, 0))
    return result


@cache
def integral(shape, p, t):
    events = ranks(shape, p, t)
    assert all(int(v) == v for v, d in events)
    return [(int(v), d) for v, d in events]


def task(record):
    shape, caps, p, t, o = record
    return experiment(caps, p, t)(o, integral(shape, p, t))


def request(k, r):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    return geometry(z, l, u, r)[0], (i, j, d), 5, 0, tuple(order)


@cache
def arms(a):
    assert 2 <= a <= 4
    if a == 2:
        return {0: {0, 2}, 1: {1, 3}}
    return {j: {j} for j in range(4)}


@cache
def positions(t, r):
    # Enumerate physical digits, not the grouped assignment variables.
    return {
        (3 * (x % 2) + x % 3, l, (x // 2) % 2 ** (l - 1))
        for x in range(24)
        if x % t == r
        for l in (1, 2, 3)
    }


def low(L, R):
    spec = {30: 0, 60: 0, 42: 1, 66: 1}
    even = {10, 22, 40} | set(spec)

    def charge(m):
        t = gcd(24, m)
        choices = [
            r
            for r in range(t)
            if (m not in even or r % 2 == 0)
            and (m not in spec or r % 3 == spec[m])
            and (m != 28 or r % 2 == 1)
            and (m != 40 or r % 8 == 0)
        ]
        return max(sum(L[pos, m] for pos in positions(t, r)) for r in choices)

    def rate(j, g):
        t = 8 * 3**j
        return max(sum(R[pos, g] for pos in positions(t, r)) for r in range(t))

    return Q(sum(charge(m) for m in chain(mixed, rest)), S) + sum(
        cost * rate(j, g) for (j, g), cost in tail.items()
    )


def check(residue, cert, prices, B):
    X, D, L, R = Counter(), Counter(), Counter(), Counter()
    slopes = {}
    weight, demand = 0, Q()
    for k, v in cert:
        assert type(v) == int and (k[0] == "eq" or v > 0)
        tag, z = k[:2]
        if tag == "eq":
            _, z, j = k
            assert type(j) == type(z) == int and 24 <= j < 96 and z in (0, 1)
            key = group(z, cells[j])
            assert key not in slopes
            slopes[key] = -v * mass(cells[j])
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
            req = request(k, residue)
            shape, fees = geometry(*pos, residue)
            weight += v
            demand += v * Q(sum(shape), 432)
            for n, cost in chain(fees.items(), prices[req].items()):
                L[pos, n] += v * cost
            gamma = [Q(1000, 1000 - a) for a in req[1]]
            for g in {g for _, g in tail}:
                R[pos, g] += v * prod(y for p, y in zip(P, gamma) if not g % p)
            for i in cells:
                r = prod(
                    y if bit else (p - y) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                a = v * mass(i) * r * high_profile(shape)[i[:2]]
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
    gap = demand - low(L, R) - sum(high_total(X, *B))
    assert isinstance(gap, Q) and weight > 0 and gap > 0, (residue, gap)
    return gap * 10**15 // weight


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    cases = normalize()
    data = json.load(gzip.open(here / "cert.json.gz"))
    assert set(data) == set(map(str, cases))
    jobs = sorted(
        {
            request(k, int(r))
            for r, cert in data.items()
            for k, v in cert
            if k[0] == "p"
        },
        key=lambda item: item[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for r in sorted(cases):
        cert = data[str(r)]
        margin = check(r, cert, prices, B)
        print(
            r,
            "residues",
            cases[r],
            "tests",
            sum(k[0] == "p" for k, v in cert),
            "margin",
            margin,
            flush=True,
        )
        margins.append(margin)
    print("leaves", len(margins), "minimum", min(margins), flush=True)


if __name__ == "__main__":
    main()
