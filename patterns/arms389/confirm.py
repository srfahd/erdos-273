"""Independent check of simultaneous column restrictions in the two smaller regions."""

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
    experiment,
    tail,
    up,
    rest,
    location,
    groups,
    refined_profile,
    high_profile,
    activities,
    required,
    tables,
    revised,
    forms,
    mass,
    high_total,
    group,
    base,
)


@cache
def geometry(case, z, l, u):
    s, at, alpha, beta, r, *extra = case
    assert (s, at) in [(0, 5), (1, 3), (1, 5)] and r in [-1, 0, 1, 2, 3, 5]
    assert 0 <= u < 2 ** (l - 1) and z in (0, 1, 3, 5)
    j = 5 if r in (0, 1) else 4
    if z < 2:
        assert 1 <= l <= 4 and (l < 4 or u % 4 == 2 * (1 - s))
        widths = [256 // 2**l] * (3 ** (j - 1) - (z == r))
    else:
        assert l == 1 or (l == 3 and u in (1, 3))
        arm = abs(alpha) if z == 3 else beta
        whole44 = s == 0 and z == 5 and arm == 44
        if whole44:
            assert l == 1
            arm = 0
        loss = 8 if z == (3, 5)[s] else 4
        assert arm in (16, 15, 16 - loss, 15 - loss) or (arm == 0 and l == 1)
        full = 47 - loss + whole44
        n = 18 - 3 * (loss == 4) - (at == z)
        thin = (8 if alpha == -11 else 9) * (z == 3)
        if l == 1:
            widths = [full] * (n - thin) + [arm] * thin
        elif u == 1:
            widths = [arm] * n
        else:
            widths = [full - arm] * (n - thin)
        widths = sorted(widths * 3 ** (j - 4), reverse=True)
    assert widths == sorted(widths, reverse=True)
    fees = {}
    for m in rest:
        if m == 162 or (m == 486 and j == 5):
            continue
        n = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 3**j // gcd(m, 3**j)])
        fees[m] = up(Q(n, lcm(m, 256 * 3**j)))
    return (tuple(widths), j), fees


def blocks(z, depth, q):
    if z < 2:
        return groups(depth, q)
    assert z in (3, 5) and depth in (3, 4)
    return {1: {1, 5}, 3: {3, 7}}


def check(case, cert, B):
    side, at, alpha, beta, r486, *extra = case
    assert len(extra) <= 1 and (not extra or extra[0] in (3, 7, 8, 12, -8, -12))
    cut = 1 + (r486 in (0, 1))

    held = required(side)
    assert len(held) == 11 and all(
        t == gcd(m, 48) and 0 <= r < t for m, (t, r) in held.items()
    )

    X, D = Counter(), Counter()
    slopes = {}
    tests, demand, weight = 0, Q(), 0
    q = 2 * (1 - side)
    rates = Counter()
    all_prices = {
        m: Counter() for m in (set(mixed) | set(rest)) - set((162, 486)[:cut])
    }
    assert set(held) <= set(all_prices)
    for k, v in cert:
        assert type(v) == int and (k[0] == "eq" or v > 0)
        tag, z = k[:2]
        assert type(z) == int and z in (0, 1, 2, 3, 5)
        if tag == "eq":
            _, z, j = k
            assert type(j) == int and (24 if z < 2 else 48) <= j < 96 and z != 2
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
            assert lo[0] == hi[0] and h in blocks(z, hi[0], q)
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
            shape, fees = geometry(case, z, l, u)
            digits = set(range(u, 8, 2 ** (l - 1)))
            grid = location(z, l, u)
            prices = experiment(caps, 5, 0)(order, activities(shape))
            # For each listed modulus compute the combined price for the
            # same reduced residue in every test where it is compatible.
            for m, price in (fees | prices).items():
                for residue in {x % gcd(48, m) for x in grid}:
                    all_prices[m][residue] += v * price
            tests += 1
            weight += v
            demand += v * Q(sum(shape[0]), 256 * 3 ** shape[1])
            gamma = [Q(1000, 1000 - x) for x in caps]
            for j, g in tail:
                rate = v * prod(y for p, y in zip(P, gamma) if not g % p)
                for r in {x % (16 * 3**j) for x in grid}:
                    rates[j, g, r] += rate
            for i in cells:
                r = prod(
                    y if bit else (p - y) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                F = (refined_profile if z >= 3 else high_profile)(shape)
                a = v * mass(i) * r * F[i[:2]]
                if l == 1:
                    X[group(z, i)] += a
                elif a:
                    assert i[0] >= l
                    d0 = 1 if z < 2 else 2
                    X[group(z, base(i, a=d0))] += a
                    for depth in range(d0 + 1, i[0] + 1):
                        cell = group(z, base(i, a=depth))
                        for h, group_digits in blocks(z, depth, q).items():
                            if digits & group_digits:
                                D[cell, h] += a
    for z, i in {cell for cell, h in D} | set(slopes):
        slope = max(D[(z, i), h] for h in blocks(z, i[0], q))
        if (z, i) in slopes:
            slope = max(slope, slopes[z, i])
        X[z, i] += slope
        X[z, base(i, a=i[0] - 1)] -= slope
    high = sum(high_total(X, *B))
    max_tail = sum(
        t * max(rates[j, g, r] for r in range(16 * 3**j)) for (j, g), t in tail.items()
    )

    def price(m, f):
        if m == 352 and extra:
            tag = extra[0]
            if tag in (3, 7):
                return max(f[tag], f[tag + 8])
            return f[tag] if tag > 0 else max(f[j] for j in range(16) if j != -tag)
        if m == 486 and r486 in (3, 5):
            return f[r486]
        if m == 486 and r486 == 2:
            assert gcd(m, 48) == 6
            return max(f[3], f[5])
        if m in held:
            return f[held[m][1]]
        return max(f[r] for r in range(gcd(m, 48)))

    pure_total = Q(sum(price(m, f) for m, f in all_prices.items() if m in rest), S)
    mix_total = Q(sum(price(m, f) for m, f in all_prices.items() if m in mixed), S)
    assert len(all_prices) == 546 - cut
    print(
        "case",
        case,
        "side",
        side,
        "tests",
        tests,
        "records",
        len(cert),
        "weight",
        weight,
    )
    for name, v in [
        ("demand", demand),
        ("pure", pure_total),
        ("mixed", mix_total),
        ("high", high),
        ("tail", max_tail),
    ]:
        print(name, v * 10**15 // weight)
    print(
        "small weights",
        sorted(
            Counter(
                {
                    (z, l, u): sum(v for k, v in cert if k[:4] == ["p", z, l, u])
                    for z in [3, 5]
                    for l, u in [(1, 0), (3, 1), (3, 3)]
                }
            ).items()
        ),
    )
    gap = demand - pure_total - mix_total - high - max_tail
    print("margin", gap * 10**15 // weight)
    assert isinstance(gap, Q) and gap > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    for line in (
        [" ".join(sys.argv[3:])]
        if len(sys.argv) > 3
        else (here / "manifest.txt").read_text().splitlines()
    ):
        f, *params = line.split()
        case = tuple(map(int, params))
        print(f, flush=True)
        check(case, json.load(gzip.open(here / f)), B)
    print("PASS")
