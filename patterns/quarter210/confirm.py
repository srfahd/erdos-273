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
second = "--next" in sys.argv
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "rederive339"))
from high389.confirm import revised
from rebuild import tables, forms, mass, high_total, high_profile, base, group, task
from kernel import cells, mixed, pure, P, Q, S, up, gcd, lcm, prod, tail

head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
rest = sorted(pure + [108])
assert len(rest) == 33 and len(mixed) == 517


def inside(q, l, u):
    return q % 2 ** (l - 1) == u


@cache
def geometry(z, l, u):
    assert z in (0, 1, 3, 5) and l in (1, 2, 3) and 0 <= u < 2 ** (l - 1)
    assert l == 1 or z < 2
    # Return to the untransformed grid. The binary translation is +1.
    U = [
        x
        for x in range(144)
        if (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z
        and inside((x + 1) // 2, l, u)
        and all(x % m != t for m, t in head.items())
    ]
    prices = {
        m: up(Q(max(Counter(x % gcd(m, 144) for x in U).values()), lcm(m, 144)))
        for m in rest
    }
    # Each row modulo 9 splits into three equivalent rows modulo 27.
    shape = tuple(
        sorted(
            [w for w in Counter(x % 9 for x in U).values() for _ in range(3)],
            reverse=True,
        )
    )
    assert shape == ({3: (3,) * 3 + (1,) * 3, 5: (3,) * 6}.get(z, (16 // 2**l,) * 9))
    return shape, prices


def request(k):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    return geometry(z, l, u)[0], (i, j, d), 5, 0, tuple(order)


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


def low(key, L, R):
    side, h, mode = key
    spec = {30: 0, 60: int(second), 42: 0, 66: 1, 210: 0}
    even = {10, 22, 28, 40, 88} | set(spec)

    def admitted(m, r):
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 == 2 * int(side)
        if m == 60:
            return (r // 2) % 2 == int(h)
        if m == 70:
            return r % 2 == 0
        if m == 88:
            if second and key[:3] == "110":
                return r % 8 == 0
            if mode == "-":
                return True
            return r % 4 == 2 * int(mode)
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
        return max(
            sum(L[pos, m] for pos in positions(t, r) if m != 70 or pos[0] == 0)
            for r in choices
        )

    def rate(j, g):
        t = 8 * 3**j
        return max(sum(R[pos, g] for pos in positions(t, r)) for r in range(t))

    return Q(sum(charge(m) for m in chain(mixed, rest)), S) + sum(
        cost * rate(j, g) for (j, g), cost in tail.items()
    )


def check(key, cert, prices, B):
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

            req = request(k)
            shape, fees = geometry(*pos)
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
    gap = demand - low(key, L, R) - sum(high_total(X, *B))
    assert weight > 0 and gap > 0, (key, gap)
    return gap * 10**15 // weight


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    folder = here / "next" if second else here
    data = {n.stem: json.load(gzip.open(n)) for n in sorted(folder.glob("*.gz"))}
    if second:
        assert sorted(data) == [f"{i:03b}" for i in range(8)]
    else:
        assert sorted(data) == ["00-", "010", "011", "10-", "110", "111"]
    jobs = sorted(
        {request(k) for cert in data.values() for k, v in cert if k[0] == "p"},
        key=lambda item: item[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    for s, cert in sorted(data.items()):
        print("leaf", s, "margin", check(s, cert, prices, B), flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
