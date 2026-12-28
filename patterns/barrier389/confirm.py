"""Recompute the two integral projections on the original integer grid."""

from pathlib import Path
from collections import Counter
from itertools import product
from concurrent.futures import ProcessPoolExecutor
from functools import cache
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "rederive339"))
from high389.confirm import revised
from rebuild import tables, forms, mass, base
from kernel import (
    Q,
    S,
    P,
    pure,
    mixed,
    cells,
    prod,
    gcd,
    lcm,
    profile,
    ranks,
    experiment,
    tail,
)

scale = 10**11
rest = sorted(set(pure) - {96, 192, 256, 768})
assert len(rest) == 28 and len(mixed) == 517 and len(tail) == 16

mesh = {
    (0, 0, 0),
    (248, 306, 286),
    (400, 163, 286),
    (200, 143, 182),
    (449, 306, 273),
    (600, 143, 91),
    (0, 143, 91),
    (248, 163, 286),
    (200, 163, 196),
    (200, 143, 286),
    (200, 286, 286),
    (200, 163, 182),
    (400, 143, 182),
    (200, 143, 273),
}
full = mesh | set(product((200, 248, 400, 449), (143, 163, 286, 306), (273, 286)))
small = mesh | set(
    product((0, 200, 248), (0, 143, 163, 286, 306), (91, 182, 196, 273, 286))
)
assert len(full) == 39 and len(small) == 80


def arms(a, q):
    if a == 2:
        return ({0, 2, 4, 6}, {1, 3, 5, 7})
    A = [{j, j + 4} for j in range(4)]
    if a == 4:
        A[q] = {q}
        A.append({q + 4})
    return A


def validate(side, data, K):
    raw, x, d = data
    assert set(x) == {"0", "1", "3", "5"} and set(d) == {"0", "1"}
    assert all(len(entry) == 96 for entry in x.values())
    assert all(len(entry) == 72 for entry in d.values())
    q = 2 * (1 - side)
    # Complete the empty regions by parity baselines, hence zero excess.
    X, D = {}, {}
    for z in range(6):
        X[z] = {}
        for j, i in enumerate(cells):
            if z in (2, 4):
                v = X[3 * (z // 3)][base(i, b=0)]
            else:
                v = x[str(z)][j]
            assert type(v) == int and v >= 0
            X[z][i] = v
            if z < 2 and i[0] > 1:
                A = d[str(z)][j - 24]
                assert len(A) == len(arms(i[0], q))
                assert all(type(u) == int and u >= 0 for u in A)
                assert sum(A) == v - X[z][base(i, a=i[0] - 1)]
                if z == 1 and not i[1]:
                    assert A == D[0, i]
                D[z, i] = A

    for z in range(6):
        for f in forms:
            assert sum(s * X[z][i] for i, s in f) >= 0
        if z < 2:
            for i in cells[24:]:
                for j in cells[24:]:
                    if i[0] == j[0] and all(a <= b for a, b in zip(i, j)):
                        assert all(a <= b for a, b in zip(D[z, i], D[z, j]))
    for i in cells:
        j = base(i, b=0)
        B = [X[z][j] for z in (0, 3)]
        assert all(X[z][j] == B[z // 3] for z in X)
        excess = [X[z][i] - B[z // 3] for z in X]
        assert min(excess) >= 0
        assert (sum(excess) + sum(B)) * S * mass(i) <= scale * K[i]
    required = {
        10: (2, 0),
        22: (2, 0),
        28: (4, 0),
        40: (8, 2 * side),
        70: (2, 0),
        88: (8, 2 * q),
        100: (4, 2 * side),
        112: (16, 2 * q),
        30: (6, 0),
        42: (6, 4),
        60: (12, 6 * (1 - side)),
        66: (6, 4),
    }
    masses = {}
    for m, entries in raw:
        if type(m) == list:
            m = tuple(m)
            assert m in tail
            t = 16 * 3 ** m[0]
        else:
            assert type(m) == int and (m in mixed or m in rest)
            t = gcd(48, m)
        assert m not in masses
        assert len(entries) == 1
        assert sum(v for r, v in entries) == scale
        fields = []
        for r, v in entries:
            assert type(r) == type(v) == int and v > 0 and 0 <= r < t
            if m in required:
                n, a = required[m]
                assert t % n == 0 and r % n == a
            fields.append((set(range(r, 48, t)), v))
        masses[m] = fields
    assert set(masses) == set(rest) | set(mixed) | set(tail)
    return X, D, masses


@cache
def original(side):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    # A transformed odd y with y mod 3 = 0,1 is the image of
    # y+64,y-64 respectively, before reverting the translation by one.
    extra = {
        96: (27, 11)[side],
        108: (23, 3)[side],
        192: (11, 27)[side],
        256: (43, 59)[side],
        768: 23,
    }
    for m, r in extra.items():
        assert r % 2 == 1
        shift = (64, -64, 0)[r % 3] if m % 3 == 0 else 0
        head[m] = (r + shift - 1) % m
    return [x for x in range(6912) if all(x % m != r for m, r in head.items())]


def geometry(side, z, l, u):
    U = [
        x
        for x in original(side)
        if (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z
        and (x + 1) // 2 % 2 ** (l - 1) == u
    ]
    widths = sorted(Counter(x % 27 for x in U).values(), reverse=True)
    target = [
        {3: [39] * 3 + [7] * 3, 5: [42] * 5},
        {3: [43] * 2 + [11] * 3, 5: [38] * 6},
    ][side]
    assert widths == target.get(z, [256 // 2**l] * 9)
    pure_fees = {
        m: Q(max(Counter(x % gcd(m, 6912) for x in U).values()), lcm(m, 6912))
        for m in rest
    }
    return tuple(Q(w, 16) for w in widths), pure_fees


@cache
def high_profile(shape):
    hist = profile(shape, 8, 3)
    F = Counter()
    for a, b in product(range(1, 9), range(4)):
        n = (64, 32, 16, 8, 4, 2, 1, 1)[a - 1] * (18, 6, 2, 1)[b]
        i = min(a, 4), min(b, 2)
        F[i] = max(F[i], Q(hist[a, b], n))
    return F


@cache
def events(shape, order):
    # Labels of weight zero are at the end and can be omitted. Merge
    # rank rectangles with identical positive-weight active sets.
    counts = Counter()
    for size, eligible in ranks(shape, 5, 0):
        assert int(size) == size
        counts[tuple(m for m in order if m in eligible)] += int(size)
    return [(v, {m: mixed[m][2:] for m in key}) for key, v in counts.items() if key]


def job(args):
    shape, packed, caps = args
    order = tuple(m for m, v in packed)
    fees = experiment(caps, 5, 0)(order, events(shape, order))
    return Q(sum(v * max(fees[m] - 1, 0) for m, v in packed), S)


def run(side, data, K, pool):
    X, D, A = validate(side, data, K)
    q = 2 * (1 - side)
    checks = []
    jobs = []
    for z in (0, 1, 3, 5):
        for l in range(1, 5 if z < 2 else 2):
            for u in (range(2 ** (l - 1)) if l < 4 else (q, q + 4)):
                pos = z, l, u
                shape, fees = geometry(side, *pos)
                digits = set(range(u, 8, 2 ** (l - 1)))
                grid = {
                    x
                    for x in range(48)
                    if 3 * (x % 2) + x % 3 == z and x // 2 % 8 in digits
                }
                w = {
                    m: sum(v for field, v in terms if field & grid)
                    for m, terms in A.items()
                }
                cost = sum(w[m] * fees[m] for m in rest)
                due = scale * sum(shape) / 432
                packed = tuple(
                    sorted(
                        ((m, w[m]) for m in mixed if w[m]), key=lambda k: (-k[1], k[0])
                    )
                )
                coeff = Counter()
                for i in cells:
                    f = high_profile(shape)[i[:2]]
                    if not f:
                        continue
                    assert i[0] >= l
                    value = X[z][i]
                    if l > 1:
                        value = X[z][base(i, a=1)]
                        for a in range(2, i[0] + 1):
                            value += sum(
                                c
                                for c, h in zip(D[z, base(i, a=a)], arms(a, q))
                                if digits & h
                            )
                    coeff[i[2:]] += value * mass(i) * f
                for caps in sorted(full if z < 2 else small):
                    g = [Q(1000, 1000 - a) for a in caps]
                    high = sum(
                        v
                        * prod(
                            y if bit else (p - y) / (p - 1)
                            for bit, p, y in zip(bits, P, g)
                        )
                        for bits, v in coeff.items()
                    )
                    rem = sum(
                        w[j, n] * v * prod(y for p, y in zip(P, g) if n % p == 0)
                        for (j, n), v in tail.items()
                    )
                    checks.append((pos + caps, cost + high + rem - due))
                    jobs.append((shape, packed, caps))
    assert len(checks) == 862
    best, where = min(
        ((value + low) / scale, key)
        for (key, value), low in zip(checks, pool.map(job, jobs, chunksize=8))
    )
    assert isinstance(best, Q) and best > Q(1, lcm(2916, 65536)), (best, where)
    print(
        "side",
        side,
        "tests",
        len(jobs),
        "minimum",
        best * 10**15 // 1,
        "at",
        where,
        flush=True,
    )


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    K, E = revised(note, update)
    data = json.load(gzip.open(here / "points.json.gz"))
    assert set(data) == {"0", "1"}
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for s in (0, 1):
            run(s, data[str(s)], K, pool)


if __name__ == "__main__":
    main()
