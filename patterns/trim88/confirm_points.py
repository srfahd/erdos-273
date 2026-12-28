"""Recompute the two whole-region obstructions on the original integer grid."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "rederive339"))
from barrier389.confirm import job, high_profile
from high389.confirm import revised
from rebuild import base, forms, mass, tables
from kernel import Q, S, P, pure, mixed, tail, cells, gcd, lcm, prod

Z = (0, 1, 3, 5)
scale = 10**11
rest = tuple(pure + [108])
assert (len(rest), len(mixed), len(tail)) == (33, 517, 16)


def menus():
    ordinary = set(
        product(
            (0, 200, 248, 400, 449, 600),
            (0, 143, 163, 286, 306),
            (0, 91, 99, 182, 196, 273, 286),
        )
    )
    out = {z: set(ordinary) for z in Z}
    for path in here.rglob("*.gz"):
        for k, v in json.load(gzip.open(path)):
            if k[0] == "p":
                assert k[2] == 2 and k[6:8] == [5, 0]
                out[k[1]].add(tuple(k[3:6]))
    assert [len(out[z]) for z in Z] == [349, 427, 409, 400]
    return out


def specific(m):
    return m % 3 == 0 if type(m) == int else bool(m[0])


def validate(w, point, K):
    raw, values = point
    loc = {}
    for m, pairs in raw:
        if isinstance(m, list):
            m = tuple(m)
        assert m not in loc
        allowed = Z if specific(m) else (0, 3)
        assert all(
            type(z) == type(v) == int and v > 0 and z in allowed for z, v in pairs
        )
        assert sum(v for z, v in pairs) == scale and len(dict(pairs)) == len(pairs)
        loc[m] = dict(pairs)
    assert set(loc) == set(mixed) | set(rest) | set(tail)
    for m in (162, 486):
        assert loc[m] == {5: scale}
    for m in (10, 22, 28, 30, 40, 42, 60, 66, 70, 88):
        z = {60: int(w[3]), 66: 1}.get(m, 0)
        assert loc[m] == {z: scale}
    assert len(values) == 6 and all(len(values[z]) == 96 for z in Z)
    X = {}
    for z in range(6):
        # Empty regions have zero excess over the common baseline.
        if z in Z:
            X[z] = dict(zip(cells, values[z]))
        else:
            X[z] = {i: X[3 * (z // 3)][base(i, b=0)] for i in cells}
        assert all(type(v) == int and v >= 0 for v in X[z].values())
        for f in forms:
            assert sum(X[z][i] * s for i, s in f) >= 0
    for i in cells:
        j = base(i, b=0)
        B = [X[z][j] for z in (0, 3)]
        assert all(X[z][j] == B[z // 3] for z in X)
        excess = [X[z][i] - B[z // 3] for z in X]
        assert min(excess) >= 0
        assert (sum(B) + sum(excess)) * S * mass(i) <= scale * K[i]
    return loc, X


def charges(z, choices, loc, X):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    # Use three copies of the original 144-grid to match the kernel resolution.
    U = [
        x
        for x in range(432)
        if all(x % m != r for m, r in head.items())
        and (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z
    ]
    assert len(U) == (72, 72, 0, 12, 0, 18)[z]
    shape = tuple(sorted(Counter(x % 27 for x in U).values(), reverse=True))
    W = {
        m: sum(
            v for dest, v in d.items() if z == (dest if specific(m) else dest + z % 3)
        )
        for m, d in loc.items()
    }
    # The pure maxima are unrounded. job() subtracts one unit from each
    # positive mixed fee in the sorted order and skips its zero-weight suffix.
    pure_cost = sum(
        W[m] * Q(max(Counter(x % gcd(m, 432) for x in U).values()), lcm(m, 432))
        for m in rest
    )
    packed = tuple(
        sorted(((m, W[m]) for m in mixed if W[m]), key=lambda item: (-item[1], item[0]))
    )
    H = Counter()
    for i in cells:
        H[i[2:]] += X[z][i] * mass(i) * high_profile(shape)[i[:2]]
    for c in sorted(choices):
        assert all(0 <= q * t <= 1000 * (q - 1) for t, q in zip(c, P))
        gamma = [Q(1000, 1000 - a) for a in c]
        high = sum(
            v
            * prod(y if bit else (p - y) / (p - 1) for bit, p, y in zip(bits, P, gamma))
            for bits, v in H.items()
        )
        rem = sum(
            W[j, n] * v * prod(y for p, y in zip(P, gamma) if n % p == 0)
            for (j, n), v in tail.items()
        )
        yield (shape, packed, c), pure_cost + high + rem - Q(scale * len(U), 432)


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    K, E = revised(note, update)
    assert E == 64
    menu = menus()
    points = json.loads((here / "points.json").read_text())
    assert set(points) == {"0000100", "0001100"}
    print("menus", [len(menu[z]) for z in Z])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for w in sorted(points):
            loc, X = validate(w, points[w], K)
            gaps = []
            for z in Z:
                jobs, initial = zip(*charges(z, menu[z], loc, X))
                results = pool.map(job, jobs, chunksize=4)
                for task, amount, low in zip(jobs, initial, results):
                    gaps.append(((amount + low) / scale, z, task[2]))
                best, zz, c = min(gaps)
                print(w, z, len(gaps), best * 10**15 // 1, zz, c, flush=True)
                assert best > 0
            assert len(gaps) == 1585
    print("PASS")


if __name__ == "__main__":
    main()
