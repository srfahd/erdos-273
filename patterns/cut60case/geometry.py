"""Enumerate all 24 permitted triples in original coordinates."""

from collections import Counter
from itertools import product
from math import gcd, lcm
from confirm import geometry, slots, rest, Q, up


def run():
    count = 0
    for a, b, r in product((6, 30), (10, 34, 58), (22, 46, 70, 94)):
        H = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
        W = [x for x in range(144) if all(x % m != v for m, v in H.items())]
        for z, h in slots:
            V = [
                x
                for x in W
                if (3, 5, 4, 1, 2, 0)[3 * (x % 2) + x % 3] == z
                and (h == 2 or (x + 1) // 2 % 2 == h)
            ]
            shape, fees = geometry(z, h)
            actual = {
                m: up(Q(max(Counter(x % gcd(m, 144) for x in V).values()), lcm(m, 144)))
                for m in rest
            }
            assert actual == fees, (a, b, r, z, h)
            A = Counter(
                y % 27 for x in V for j in range(48) if (y := x + 144 * j) % 96 != r
            )
            assert tuple(sorted(A.values(), reverse=True)) == tuple(
                16 * w for w in shape
            ), (a, b, r, z, h, A)
        count += 1
    assert count == 24
    print(count, "triples", len(slots), "domains", len(rest), "pure labels")
    print("PASS")


if __name__ == "__main__":
    run()
