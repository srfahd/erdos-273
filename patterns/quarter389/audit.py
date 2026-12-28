"""Standard-library audit of assignments and tested positions. No price calculation."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import gzip, json

here = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")


def read(path):
    with gzip.open(path) as f:
        return json.load(f)


def region(y):
    return 3 * (y % 2) + y % 3


@cache
def permutation(swap, flip2, flip4):
    # Translation by 1. Exchange ternary digits on the new odd parity
    # and optionally on the even parity. Normalize 28 and 40 throughout
    # the even parity by the same flips, keeping all higher digits.
    result = []
    for x in range(24):
        d = (x + 1) % 3
        b = (x + 1) % 8
        if d != 2 and (b % 2 or swap):
            d = 1 - d
        if b % 2 == 0:
            b ^= 2 * flip2 + 4 * flip4
        (y,) = [k for k in range(24) if k % 3 == d and k % 8 == b]
        result.append(y)
    assert sorted(result) == list(range(24))
    for m in (2, 4, 6, 8, 12, 24):
        for x, y in enumerate(result):
            assert result[(x + m) % 24] % m == y % m
    return tuple(result)


def correspondence(whole, half, quarters):
    assert set(quarters) == {"0", "1"}
    assert all(whole.values()) and all(half.values()) and all(quarters.values())
    counts = Counter()
    normalized = set()
    # Physical residues before normalization. At 60, adding 6 changes
    # the binary half without changing the address modulo 6.
    live = (0, 3, 4, 5)
    for a, b, c, d, e, f, g, r, t, q in product(
        live, live, (0, 1), live, live, (0, 1), (0, 1), (1, 3), (1, 3), (0, 1)
    ):
        terminals = set()
        # Either next bit at 40 must lead to the same certificate.
        for m40 in (t, t + 4):
            phi = permutation(a == 3, (r + 1) // 2 % 2, (m40 + 1) // 4 % 2)
            assert phi[r] % 4 == 0 and phi[m40] % 8 in (0, 2)
            m60 = d + 6 * q
            arms = [region(phi[n]) for n in (a, b, m60, e)]
            assert set(arms) <= {0, 1, 3, 5} and arms[0] != 1
            par = [3 * (phi[n] % 2) for n in (c, f, g)]
            path = "".join(
                map(str, (arms[0], arms[1], par[0], arms[2], arms[3], par[1], par[2]))
            )
            bits = str(phi[m40] // 2 % 2) + str(phi[m60] // 2 % 2)
            normalized.add((path, bits))
            choices = [("whole", k) for k in whole if path.startswith(k)]
            for k in half:
                prefix, side = k.split("-")
                if path.startswith(prefix) and side == bits:
                    choices.append(("half", k))
            # The quarter hypotheses, expressed in the original coordinates.
            if a == d and b == e and {a, b} == {3, 5} and c == f == g == 1:
                assert path == "0100100"
                choices.append(("quarter", str(phi[m40] // 2 % 4)))
            (choice,) = choices
            terminals.add(choice)
        (leaf,) = terminals
        counts[leaf] += 1
    assert len(normalized) == 6144
    totals = []
    for tag, tree in (("whole", whole), ("half", half), ("quarter", quarters)):
        assert {k for label, k in counts if label == tag} == set(tree)
        totals.append(sum(counts[tag, k] for k in tree))
        print(tag, "leaves", len(tree), "physical assignments", totals[-1])
    assert totals == [16112, 256, 16]
    assert counts["quarter", "0"] == counts["quarter", "1"] == 8
    print("physical", sum(totals), "normalized", len(normalized))


def labels(n=2, i=0):
    if i == 5:
        if (
            n > 2
            and n not in (4, 6, 12, 16, 18, 36, 72)
            and all((n + 1) % k for k in range(2, isqrt(n + 1) + 1))
        ):
            yield n
        return
    while n <= 10**6:
        yield from labels(n, i + 1)
        n *= (2, 3, 5, 7, 11)[i]


def check_charges(side, cert):
    # Compare the separate choices of region and binary digit in charge()
    # with sets of compatible tests obtained directly modulo 24.
    pool = list(labels())
    mixed = sorted(m for m in pool if gcd(m, 385) > 1)
    assert len(pool) == 550 and len(mixed) == 517
    used = set()
    for k, v in cert:
        if k[0] == "p":
            assert sorted(k[-1]) == mixed
            z, l, u = k[1:4]
            assert z in (0, 1, 3, 5) and (l == 1 or z < 2) and (l != 3 or u % 2 == side)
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

    spec = {30: 0, 42: 1, 60: 0, 66: 1}
    even = {10, 22, 28, 40, 70, 88} | set(spec)
    for m in pool:
        t = gcd(24, m)
        physical = {
            actual(t, r)
            for r in range(t)
            if (m not in even or r % 2 == 0)
            and (m not in spec or r % 3 == spec[m])
            and (m != 28 or r % 4 == 0)
            and (m != 40 or r % 8 == 2 * side)
        }
        n = gcd(8, m)
        allowed = (0, 1, 2, 3, 5) if m % 3 == 0 else (0, 3)
        if m in even:
            allowed = (spec.get(m, 0),)
        split = {
            frozenset(
                (z, l, u)
                for z, l, u in used
                if (z == j if m % 3 == 0 else z // 3 == j // 3)
                and (2 * u + z // 3 - b) % gcd(n, 2**l) == 0
            )
            for j in allowed
            for b in range(j // 3, n, 2)
            if (m != 28 or b == 0) and (m != 40 or b == 2 * side)
        }
        assert physical | {frozenset()} == split | {frozenset()}
    # The upper price of a tail group chooses a full binary address.
    # All eight possible odd-prime supports use the same positions.
    for j in (0, 1):
        t = 8 * 3**j
        physical = {actual(t, r) for r in range(t)}
        options = [(z,) for z in (0, 1, 2, 3, 5)] if j else [(0, 1), (3, 5)]
        split = {
            frozenset((z, l, u) for z, l, u in used if z in A and u == h % 2 ** (l - 1))
            for A in options
            for h in range(4)
        }
        assert physical | {frozenset()} == split | {frozenset()}
    print("side", side, "listed", len(pool), "tail layouts", 2)


if __name__ == "__main__":
    other = here.parent / "force389"
    data = read(here / "cert.json.gz")
    correspondence(read(other / "whole.json.gz"), read(other / "half.json.gz"), data)
    for k, v in sorted(data.items()):
        check_charges(int(k), v)
    print("PASS")
