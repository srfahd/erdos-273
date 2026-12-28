"""Exhaust physical assignments for 0100130 and the residues of every listed modulus."""

from collections import Counter
from itertools import product
from math import gcd
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter389.audit import labels, permutation, read, region
from routes389.audit import paths, geometry

if not __debug__:
    raise RuntimeError("Enable assertions")


def route(key, residue):
    """Test 88 after translating and normalizing the binary digits."""
    return (
        residue % 4 == 2 * int(key[2])
        if key[2] in "01"
        else residue == 2 * int(key[0]) + 4 * (key[2] == "e")
    )


def physical(data):
    counts = Counter()
    seen = set()
    for a, r, t, q, v in product(
        (3, 5), (1, 3), range(1, 8, 2), range(2), range(1, 8, 2)
    ):
        # a = a30 mod 6, r = a28 mod 4, t = a40 mod 8.
        # 60 shares the region of 30, and 42 and 66 share the opposite region.
        phi = permutation(a == 3, (r + 1) // 2 % 2, (t + 1) // 4 % 2)
        assert region(phi[a]) == region(phi[a + 6 * q]) == 0
        assert region(phi[8 - a]) == 1
        assert phi[r] % 4 == 0 and phi[t] % 8 in (0, 2)
        assert all(phi[i] % 2 == 1 - i % 2 for i in range(24))
        s, h, b = phi[t] // 2 % 4, phi[a + 6 * q] // 2 % 2, phi[v] % 8
        seen.add((s, h, b))
        (leaf,) = [k for k in data if k[:2] == f"{s}{h}" and route(k, b)]
        counts[leaf] += 1
    assert len(seen) == 16 and set(counts) == set(data) and sum(counts.values()) == 128
    print("Physical assignments per leaf", dict(sorted(counts.items())))
    print("Total", sum(counts.values()), "normalized", len(seen))


def check_layout(key, cert, pool):
    used = set()
    mixed = sorted(m for m in pool if gcd(m, 385) > 1)
    assert len(pool) == 550 and len(mixed) == 517
    for k, v in cert:
        if k[0] != "p":
            continue
        assert sorted(k[-1]) == mixed
        z, l, u = k[1:4]
        assert (
            z in (0, 1, 3, 5)
            and l in (1, 2, 3)
            and (l == 1 or z < 2)
            and 0 <= u < 2 ** (l - 1)
        )
        used.add((z, l, u))

    def actual(t, r):
        return frozenset(
            (z, l, u)
            for z, l, u in used
            if any(
                y % t == r and region(y) == z and y // 2 % 2 ** (l - 1) == u
                for y in range(24)
            )
        )

    s, h = map(int, key[:2])
    fixed = {
        10: [0],
        22: [0],
        28: [0],
        30: [0],
        40: [2 * s],
        42: [4],
        60: [6 * h],
        66: [4],
        70: [1],
        88: [b for b in (0, 2, 4, 6) if route(key, b)],
    }
    for t in (2, 4, 6, 8, 12, 24):
        assert all(
            gcd(24, m) != t or all(0 <= r < t for r in R) for m, R in fixed.items()
        )
    # Compare direct congruences to the factorization into region and binary address.
    for m in pool:
        t = gcd(24, m)
        physical = {actual(t, r) for r in fixed.get(m, range(t))}
        zones = {
            10: [0],
            22: [0],
            28: [0],
            30: [0],
            40: [0],
            42: [1],
            60: [0],
            66: [1],
            70: [3],
            88: [0],
        }.get(m, (0, 1, 2, 3, 5) if m % 3 == 0 else (0, 3))
        split = {
            frozenset(
                (z, l, u)
                for z, l, u in used
                if (z == j if m % 3 == 0 else z // 3 == j // 3)
                and (2 * u + z // 3 - b) % gcd(m, 2**l) == 0
            )
            for j in zones
            for b in range(j // 3, gcd(8, m), 2)
            if (m != 28 or b == 0)
            and (m != 40 or b == 2 * s)
            and (m != 60 or b == 2 * h)
            and (m != 88 or route(key, b))
        }
        assert physical | {frozenset()} == split | {frozenset()}
    for j in (0, 1):
        t = 8 * 3**j
        physical = {actual(t, r) for r in range(t)}
        groups = [(z,) for z in (0, 1, 3, 5)] if j else [(0, 1), (3, 5)]
        split = {
            frozenset((z, l, u) for z, l, u in used if z in G and u == r % 2 ** (l - 1))
            for G in groups
            for r in range(4)
        }
        assert physical | {frozenset()} == split | {frozenset()}


if __name__ == "__main__":
    geometry()
    paths()
    data = {name.stem[1:]: read(name) for name in sorted(here.glob("*.gz"))}
    physical(data)
    pool = list(labels())
    for key, cert in data.items():
        check_layout(key, cert, pool)
    counts = Counter(k[0] for cert in data.values() for k, v in cert)
    print("Records", dict(sorted(counts.items())), "total", sum(counts.values()))
    print("Listed per leaf", len(pool), "tail layouts", 2)
    print("PASS")
