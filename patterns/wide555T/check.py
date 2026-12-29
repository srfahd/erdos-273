"""One additional rectangle for each of the two published points."""
from fractions import Fraction as Q
from math import gcd, lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier0100 import confirm as c
from barrier66.confirm import read

N = 256 * 243


def test(word, cap, reserved, budgets):
    path = here.parent / "barrier66/real" / (word + ".json")
    loc, X = read(word, path, budgets)
    old = c.D[3]
    assert old[0] == ((35,) * 27 + (3,) * 27, 5)
    assert set(reserved) <= old[1].keys()
    width = 35 - sum(256 // gcd(256, m) for m in reserved)
    shape = ((width,) * 27, 5)
    pure = {}
    for m in old[1].keys() - set(reserved):
        count = min(width, 256 // gcd(m, 256)) * min(27, 243 // gcd(m, 243))
        pure[m] = -(-count * c.S // lcm(m, N))
    try:
        c.D[3] = shape, pure
        gap, z, k = c.margins(3, int(word[3]), [cap], loc, X)
        assert k == cap and z == 3
    finally:
        c.D[3] = old

    # A direct sum with every mixed and pure marginal rounded up.
    order = sorted(c.mixed, key=lambda m: (3 not in loc[m], m))
    fees = c.experiment(cap, 5, 0)(order, c.activities(shape))
    low = Q(sum(v for m, v in (fees | pure).items() if 3 in loc[m]), c.S)
    gamma = [Q(1000, 1000 - d) for d in cap]
    F = c.refined_profile(shape)
    high = sum(
        Q(X[3][i], c.scale) * c.mass(i) * F[i[:2]]
        * prod(y if bit else (p - y) / (p - 1)
               for bit, p, y in zip(i[2:], c.P, gamma))
        for i in c.cells
    )
    tail = {m: v * prod(y for p, y in zip(c.P, gamma) if m[1] % p == 0)
            for m, v in c.tail.items()}
    rounded = low + high + sum(v for m, v in tail.items() if 3 in loc[m])
    rounded -= Q(27 * width, N)
    assert gap <= rounded < 0 and rounded - gap < Q(544, c.S)
    free = rounded + sum(v for m, v in tail.items() if 3 not in loc[m])
    assert free < 0

    print(word, width, *cap, *(-v * N * 10**6 // 1 for v in (gap, rounded, free)))


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    c.tables(note)
    K, E = c.revised(note, update)
    print("word width cap5 cap7 cap11 exact rounded unrestricted_tail")
    test("0100100", (9, 29, 182), (576, 768, 1152), K)
    test("0101100", (42, 44, 190), (), K)
