"""Audit the two words, including the conditional digit flip in next/110."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
points = {x for x in range(144) if all(x % m != a for m, a in head.items())}


def zone(y):
    return 3 * (y % 2) + y % 3


def translate(x, a, mask, swap):
    # The selectors 81 and 64 act on the binary and ternary coordinates.
    y = (x + 1) % 144
    u = y % 16
    if y % 2 == 0:
        u ^= mask
        if swap and u % 4 == 0:
            u ^= 4
    t = y % 3
    if (y % 2 == 1 or a == 3) and t < 2:
        t = 1 - t
    return (y + 81 * (u - y % 16) + 64 * (t - y % 3)) % 144


reference = {translate(x, 5, 0, False) for x in points}
assert [sum(zone(y) == z for y in reference) for z in range(6)] == [24, 24, 0, 4, 0, 6]


@cache
def permutation(a, mask, swap):
    phi = tuple(translate(x, a, mask, swap) for x in range(144))
    assert len(set(phi)) == 144
    assert {phi[x] for x in points} == reference
    for m in range(2, 145, 2):
        if 144 % m == 0:
            assert all(y % m == phi[x % m] % m for x, y in enumerate(phi))
    assert all((x + y) % 2 == 1 for x, y in enumerate(phi))
    return phi


def audit(second):
    folder = here / "next" if second else here
    leaves = {n.stem: json.load(gzip.open(n)) for n in folder.glob("*.gz")}
    assert (
        sorted(leaves)
        == (
            "000 001 010 011 100 101 110 111" if second else "00- 010 011 10- 110 111"
        ).split()
    )
    counts = Counter()
    physical = set()
    swaps = 0
    for a, r, t, q, v in product(
        (3, 5), (1, 3), range(1, 8, 2), range(2), range(1, 8, 2)
    ):
        # a is the original common residue modulo 6 at 30 and 42.
        # r, t and v are the residues of 28, 40 and 88 mod 4, 8, 8.
        b = (8 - a if second else a) + 6 * q
        mask = ((r + 1) & 2) | ((t + 1) & 4)
        phi = permutation(a, mask, False)
        s, h, c = phi[t] % 8 // 2, phi[b] % 4 // 2, phi[v] % 8
        physical.add((s, h, c))
        (key,) = [
            k for k in leaves if k[:2] == f"{s}{h}" and k[2] in ("-", str(c // 2 % 2))
        ]
        counts[key] += 1
        swap = second and key == "110" and c == 4
        swaps += int(swap)
        phi = permutation(a, mask, swap)
        assert zone(phi[a]) == 0 and zone(phi[8 - a]) == 1
        assert phi[r] % 4 == 0 and phi[t] % 8 == 2 * s
        assert phi[b] % 12 == 4 * int(second) + 6 * h
        assert phi[v] % 8 == (0 if second and key == "110" else c)
    assert len(physical) == 16 and set(counts) == set(leaves)
    assert sum(counts.values()) == 128 and swaps == (8 if second else 0)
    print(
        "word",
        "0001100" if second else "0000100",
        "raw",
        sum(counts.values()),
        "before final flip",
        len(physical),
        "flips",
        swaps,
    )
    for key, cert in sorted(leaves.items()):
        s, h = map(int, key[:2])
        tests = {(k[1], k[2], k[3]) for k, _ in cert if k[0] == "p"}
        assert tests and all(
            z in (0, 1, 3, 5)
            and l in (1, 2, 3)
            and 0 <= u < 2 ** (l - 1)
            and (l == 1 or z < 2)
            for z, l, u in tests
        )

        def compatible(m, r):
            return {
                (z, l, u)
                for z, l, u in tests
                if (m != 70 or z != 1)
                and any(
                    x % gcd(m, 24) == r and zone(x) == z and x // 2 % 2 ** (l - 1) == u
                    for x in range(24)
                )
            }

        region0 = {p for p in tests if p[0] == 0}
        assert compatible(70, 0) == compatible(210, 0) == region0
        assert compatible(30, 0) == compatible(42, 0) == region0
        assert compatible(66, 4) == {p for p in tests if p[0] == 1}
        assert compatible(60, 4 * int(second) + 6 * h) == {
            (z, l, u)
            for z, l, u in tests
            if z == int(second) and (l == 1 or u % 2 == h)
        }
        for m, r in [(10, 0), (22, 0), (28, 0), (40, 2 * s)] + [
            (88, c) for c in range(0, 8, 2)
        ]:
            assert compatible(m, r) == {
                (z, l, u)
                for z, l, u in tests
                if z in (0, 1) and (2 * u - r) % gcd(m, 2**l) == 0
            }
        print(key, counts[key])
    print(
        "records",
        dict(
            sorted(Counter(k[0] for cert in leaves.values() for k, v in cert).items())
        ),
    )


if __name__ == "__main__":
    audit(False)
    audit(True)
    print("PASS")
