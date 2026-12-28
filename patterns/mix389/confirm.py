"""Half tests in case 389. Independent replay on the original integer grid."""

from pathlib import Path
from functools import cache
from concurrent.futures import ProcessPoolExecutor
from itertools import product, chain
from collections import Counter
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import revised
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
    profile,
    ranks,
    experiment,
    tail,
)

head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 34}
reserved = {96: (5,), 108: (3,), 192: (5,), 256: (3, 5), 768: (5,)}
rest = sorted((set(pure) | {108}) - set(reserved))
assert len(rest) == 28
slots = [(z, h) for z in (0, 1, 3, 5) for h in range(3) if z < 2 or h == 2]


@cache
def geometry(z, h):
    assert (z, h) in slots

    # Label preimages on the original grid, before translation by one.
    def accepts(x):
        return (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z and (
            h == 2 or (x + 1) // 2 % 2 == h
        )

    old = [
        x for x in range(144) if accepts(x) and all(x % m != t for m, t in head.items())
    ]
    fees = {
        m: up(Q(max(Counter(x % gcd(m, 144) for x in old).values()), lcm(m, 144)))
        for m in rest
    }
    # Rebuild the rows at resolution 256 by 27. Subtract the largest
    # number of columns a reserved residue can hit, separately in each
    # row. At 108 all hits in this region are in a single row.
    available = Counter((u + 144 * i) % 27 for i in range(48) for u in old)
    if z == 3:
        assert len(available) == 6 and set(available.values()) == {48} and 108 % 27 == 0
        del available[next(iter(available))]
    if z == 5:
        assert sorted(available.values()) == [32] * 3 + [48] * 3
    loss = sum(256 // gcd(256, m) for m, r in reserved.items() if m != 108 and z in r)
    widths = tuple(sorted((n - loss for n in available.values()), reverse=True))
    assert widths == (
        {3: (47,) * 5, 5: (34,) * 3 + (18,) * 3}.get(z, (128 if h == 2 else 64,) * 9)
    )
    # The kernel's width unit is 1/16. Use rational multiples of it.
    return tuple(Q(w, 16) for w in widths), fees


@cache
def high(shape):
    hist = profile(shape, 8, 3)
    result = Counter()
    for a, b in product(range(1, 9), range(4)):
        n = (64, 32, 16, 8, 4, 2, 1, 1)[a - 1] * (18, 6, 2, 1)[b]
        v = hist[a, b]
        assert int(v) == v and 0 <= v <= n
        key = min(a, 4), min(b, 2)
        result[key] = max(result[key], Q(int(v), n))
    return result


def request(k):
    tag, z, h, i, j, l, p, t, o = k
    assert tag == "p" and p in P and t in (0, 1)
    assert all(
        type(u) == int and 0 <= u * q <= 1000 * (q - 1) for u, q in zip((i, j, l), P)
    )
    assert sorted(o) == sorted(mixed) and all(type(m) == int for m in o)
    return geometry(z, h)[0], (i, j, l), p, t, tuple(o)


@cache
def integral(shape, p, t):
    events = ranks(shape, p, t)
    assert all(int(v) == v for v, d in events)
    return [(int(v), d) for v, d in events]


def job(record):
    shape, caps, p, t, o = record
    return experiment(caps, p, t)(o, integral(shape, p, t))


@cache
def places(n, r):
    return [
        (z, h)
        for z, h in slots
        if any(
            x % n == r and 3 * (x % 2) + x % 3 == z and (h == 2 or x // 2 % 2 == h)
            for x in range(12)
        )
    ]


def low(L, R, branch):
    specific = {30: 0, 60: 0, 42: 1, 66: 1}
    even = {10, 22, 28, 40, 70, 88} | set(specific)
    half = {28: 0}
    odd = set()
    for m, code in zip((40, 60, 88, 100, 112), branch):
        if code == "3":
            assert m in (100, 112)
            odd.add(m)
        else:
            assert code in ("0", "1")
            even.add(m)
            half[m] = int(code)

    def charge(m):
        t = gcd(12, m)
        options = [
            r
            for r in range(t)
            if (m not in even or not r % 2)
            and (m not in odd or r % 2)
            and (m not in specific or r % 3 == specific[m])
            and (m not in half or r // 2 % 2 == half[m])
        ]
        return max(sum(L[z, h, m] for z, h in places(t, r)) for r in options)

    def rate(j, g):
        t = 4 * 3**j
        return max(sum(R[z, h, g] for z, h in places(t, r)) for r in range(t))

    return Q(sum(charge(m) for m in chain(mixed, rest)), S) + sum(
        cost * rate(j, g) for (j, g), cost in tail.items()
    )


def check(branch, cert, prices, B):
    X, D, L, R = Counter(), Counter(), Counter(), Counter()
    weight, demand = 0, Q()
    for k, v in cert:
        assert type(v) == int
        tag, z = k[:2]
        if tag == "H":
            _, z, j = k
            assert z in (0, 1, 2, 3, 5) and v >= 0 and 0 <= j < len(forms)
            for i, sign in forms[j]:
                X[group(z, i)] += sign * v
        elif tag in ("d0", "d1"):
            _, z, j, end = k
            s = int(tag[1])
            v *= (-1) ** s
            assert z in (0, 1) and v >= 0 and 24 <= end < 96
            D[s, group(z, cells[end])] += v * mass(cells[end])
            if j is not None:
                assert 24 <= j < 96 and all(
                    a <= b for a, b in zip(cells[j], cells[end])
                )
                D[s, group(z, cells[j])] -= v * mass(cells[end])
        else:
            assert tag == "p" and v > 0
            h = k[2]
            req = request(k)
            shape, fees = geometry(z, h)
            weight += v
            demand += v * sum(shape) / 432
            for n, cost in chain(fees.items(), prices[req].items()):
                L[z, h, n] += v * cost
            gamma = [Q(1000, 1000 - a) for a in req[1]]
            for g in {g for _, g in tail}:
                R[z, h, g] += v * prod(y for p, y in zip(P, gamma) if not g % p)
            for i in cells:
                r = prod(
                    y if bit else (p - y) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                a = v * mass(i) * r * high(shape)[i[:2]]
                if h == 2:
                    X[group(z, i)] += a
                elif a:
                    assert i[0] > 1
                    X[group(z, base(i, a=1))] += a
                    D[h, group(z, i)] += a
    # Eliminate D0 + D1 = X - X* jointly, using the larger coefficient.
    for z, i in {g for h, g in D}:
        slope = max(D[0, (z, i)], D[1, (z, i)])
        X[z, i] += slope
        X[z, base(i, a=1)] -= slope
    gap = demand - low(L, R, branch) - sum(high_total(X, *B))
    assert weight > 0 and gap > 0, (branch, gap)
    return gap * 10**15 // weight


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    data = json.load(gzip.open(here / "cert.json.gz"))
    assert set(data) == {"0", "1"}
    records = {s + t: v for s, tree in data.items() for t, v in tree.items()}
    # A branch is a prefix of the 40,60,88,100,112 assignment.
    # Digits 0 and 1 choose a half of transformed parity 0, and
    # digit 3 denotes the whole other parity.
    covered = set()
    for v in product("01", "01", "01", "013", "013"):
        full = "".join(v)
        hits = [path for path in records if full.startswith(path)]
        assert len(hits) == 1
        covered.update(hits)
    assert covered == set(records) and all(records.values())
    jobs = sorted(
        {request(k) for cert in records.values() for k, v in cert if k[0] == "p"},
        key=lambda t: t[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(job, jobs, chunksize=4)))
    margins = []
    for path in sorted(records):
        v = check(path, records[path], prices, B)
        print(path, v, flush=True)
        margins.append(v)
    print("leaves", len(margins), "minimum", min(margins))


if __name__ == "__main__":
    main()
