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
from itertools import product

sys.path.insert(0, str(here.parent))
from columns1100.confirm import (
    Q,
    S,
    P,
    pure,
    mixed,
    cells,
    tail,
    up,
    tables,
    forms,
    mass,
    high_total,
    group,
    high_profile,
    refined_profile,
    revised,
    gcd,
    lcm,
    prod,
)
from rebuild import base
from cases import select


def retained(cut):
    deleted = {96, 192, 162, 486}
    if cut[-1] == "T":
        deleted.add(256)
    rest = sorted(set(pure) - deleted)
    assert len(rest) == 32 - len(deleted) and len(mixed) == 517
    return rest


def inside(q, l, u):
    return q % 2 ** (l - 1) == u


@cache
def geometry(cut, z, l, u):
    assert z in (0, 1, 3, 5) and l in (1, 2, 3) and 0 <= u < 2 ** (l - 1)
    assert l == 1 or z < 2
    assert cut in ("333T", "555T", "333D", "555D")
    if z < 2:
        widths = [256 >> l] * 81
    else:
        widths = [48] * 27 + [16 if z == 3 else 48] * 27
        debit = int(cut[-1] == "T")
        if z == int(cut[0]):
            widths = widths[13:]
        else:
            debit += 12
        widths = [w - debit for w in widths]
    fees = {}
    for m in retained(cut):
        n = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 243 // gcd(243, m)])
        fees[m] = up(Q(n, lcm(m, 256 * 243)))
    return (tuple(widths), 5), fees


def request(cut, k, key):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    H = factors(z, l, u, key, i)
    return geometry(cut, z, l, u)[0], (i, j, d), tuple(order), (*H, H[-1])


def factors(z, l, u, key, d):

    if z > 1:
        return [Q()] * 3

    def trial(s, b, p):
        def price(q):
            n = (
                208
                + 240 * (z == 0)
                + 200 * (z == (1 if len(key) == 6 else 0) and q % 2 == b)
                + 200 * (q == s)
                + 40 * (q % 2 == p)
            )
            return Q(max(0, min(n, 800) - d), 1000 - d)

        return sorted(price(q) for q in range(4) if inside(q, l, u))

    candidates = [
        trial(s, b, p)
        for s, b, p in product((0, 1), repeat=3)
        if all(int(u) in (2, v) for u, v in zip(key, (s, b, p)))
    ]
    t = min(v[0] for v in candidates)
    r = min(v[1] for v in candidates) if l < 3 else Q()
    q = (
        min(Q(800 - d, 1000 - d), min((sum(v) - t - r) / 2 for v in candidates))
        if l == 1
        else Q()
    )
    for v in candidates:
        assert v[0] >= t and 0 <= q <= Q(800 - d, 1000 - d)
        if l < 3:
            assert sum(v[:2]) >= r + t
        if l == 1:
            assert sum(v) >= 2 * q + r + t
    return q, r, t


@cache
def arms(a):
    # At exact rank two only the two halves can be distinguished.
    # From rank three on, distinguish all four quarters.
    assert 2 <= a <= 4
    out = {0: {0, 2}, 1: {1, 3}}
    if a >= 3:
        out = {j: {j} for j in range(4)}
    return out


@cache
def positions(t, r):
    # Enumerate physical digits, not the grouped assignment variables.
    return {
        (3 * (x % 2) + x % 3, l, (x // 2) % 2 ** (l - 1))
        for x in range(24)
        if x % t == r
        for l in (1, 2, 3)
    }


def low(cut, key, L, R):
    side, h = key[:2]

    spec = {30: 0, 42: 1, 60: 0, 150: 0}
    if len(key) == 6:
        spec[60] = 1
        spec[198] = spec[270] = 0
    even = {10, 22, 28, 40, 70, 88, 100, 250, 256} | set(spec)

    def admitted(m, r):
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 in ((0, 2) if side == "2" else (2 * int(side),))
        if m == 60:
            return h == "2" or (r // 2) % 2 == int(h)
        if m == 100:
            return key[2] == "2" or r % 4 == 2 * int(key[2])
        if m == 66:
            return 3 * (r % 2) + r % 3 == int(key[3])
        if len(key) == 6:
            if m == 88:
                return (
                    r in {"J": (0, 2, 4, 6), "E": (0, 4), "1": (2,), "3": (6,)}[key[4]]
                )
            if m == 180 and key[5] != "J":
                return 3 * (r % 2) + r % 3 == int(key[5])
            return True
        if m == 198 and key[4] != "J":
            return (3 * (r % 2) + r % 3 == 1) == (key[4] == "I")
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
            demand += v * Q(sum(shape[0]), 256 * 243)

            H = req[-1]
            mean = dict(
                zip((1, 2, 3), ((2 * H[0] + H[1] + H[2]) / 4, (H[1] + H[2]) / 2, H[2]))
            )[l]
            for n, cost in fees.items():
                discount = mean if n % (2 ** (l + 1)) else H[2]
                L[pos, n] += v * cost * (1 - discount)
            for n, cost in prices[req].items():
                L[pos, n] += v * cost
            gamma = [Q(1000, 1000 - a) for a in req[1]]
            for g in {g for _, g in tail}:
                R[pos, g] += (
                    v
                    * (1 - H[2] if g % 5 else 1)
                    * prod(y for p, y in zip(P, gamma) if not g % p)
                )
            shape_bound = (high_profile if z < 2 else refined_profile)(shape)
            for i in cells:
                t = H[min(i[0] - 1, 2)]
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
    gap = demand - low(cut, key, L, R) - sum(high_total(X, *B))
    assert weight > 0 and gap > 0, (key, gap)
    return gap * 10**15 // weight


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)

    if "--fast" in sys.argv:
        sys.argv.remove("--fast")
        from loss0100.fast import task
    else:
        from loss0100.occupancy import task
    names = select(here, sys.argv[4:])
    data = {name: json.load(gzip.open(here / (name + ".gz"))) for name in names}
    jobs = sorted(
        {
            request(name[:4], k, name[5:10])
            for name, cert in data.items()
            for k, v in cert
            if k[0] == "p"
        },
        key=lambda item: item[1:],
    )
    print("jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for name in names:
        print(name, end=" ", flush=True)
        cut, key = name[:4], name[5:10]
        assert (
            cut in ("333T", "555T", "555D", "333D")
            and len(key) == 5
            and all(c in "012" for c in key[:3])
            and key[3] in "35"
            and key[4] in "JNI"
        )
        cert = data[name]
        margins.append(check(cut, key, cert, prices, B))
        print(margins[-1], flush=True)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
