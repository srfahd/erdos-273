"""Enumerate the finite tail again, using gcd tests for arm incidences."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd, prod
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core
from tail355.prices import groups, saving


def candidates():
    # Build each allowed smooth integer once by successive prime powers.
    numbers = {2}
    for p in (11, 7, 5, 3, 2):
        for base in tuple(numbers):
            n = p * base
            while n <= 10**11:
                assert n not in numbers
                numbers.add(n)
                n *= p
    return sorted(n for n in numbers if n > 10**6 and pow(2, n, n + 1) == 1)


def rates(path):
    # All eighteen files have q40=1, h60=0 and h100=1.
    terms = Counter()
    for row, v in json.load(gzip.open(path)):
        if row[0] != "p":
            continue
        _, z, level, arm, x, y, d, _ = row
        q = range(arm, 4, 2 ** (level - 1))
        compulsory = (
            min(
                208
                + 240 * (z == 0)
                + 200 * (t == 1)
                + 200 * (z == 0 and not t % 2)
                + 40 * (t % 2)
                for t in q
            )
            if z < 2
            else 0
        )
        remaining = min(Q(1), Q(max(200, 1000 - compulsory), 1000 - x))
        for g in (1, 5, 7, 11, 35, 55, 77, 385):
            ratio = prod(
                Q(1000, 1000 - cap)
                for p, cap in zip((5, 7, 11), (x, y, d))
                if g % p == 0
            )
            terms[(z, level, arm), g] += v * ratio * (remaining if g % 5 else 1)
    return terms


@cache
def occupancy(widths, divisor):
    # Count by columns in the upper envelope rather than by rows.
    x, y = 256 // gcd(256, divisor), 243 // gcd(243, divisor)
    return Q(sum(min(y, sum(w > i for w in widths)) for i in range(x)), x * y)


@cache
def arms(t, r):
    # Region and arm are simultaneous congruences mod 6 and 2^level.
    return [
        (z, level, u)
        for z in (0, 1, 3, 5)
        for level in range(1, 4)
        if z < 2 or level == 1
        for u in range(2 ** (level - 1))
        if ((4 if z == 1 else z) - r) % gcd(t, 6) == 0
        and (2 * u + z // 3 - r) % gcd(t, 2**level) == 0
    ]


def direct(grid, terms, numbers):
    widths = {p: core.geometry(grid, *p)[0][0] for p, g in terms}

    @cache
    def before(t, g):
        return max(sum(terms[p, g] for p in arms(t, r)) for r in range(t))

    @cache
    def after(divisor, g):
        t = gcd(24, divisor)
        return max(
            sum(
                terms[p, g] * occupancy(widths[p], divisor)
                for p in arms(t, r)
                if p in widths
            )
            for r in range(t)
        )

    return sum(
        (
            before(24 if n % 3 == 0 else 8, gcd(385, n))
            - after(gcd(n, 256 * 243), gcd(385, n))
        )
        / n
        for n in numbers
    )


def run():
    numbers = candidates()
    assert len(numbers) == 4474
    charges, rest = groups()
    assert sum(Q(1, n) for n in numbers) == sum(charges.values())
    assert sum(charges.values()) + sum(rest.values()) == sum(core.tail.values())
    print("individual moduli", len(numbers))
    for t in (2, 4, 6, 8, 12, 24):
        for r in range(t):
            usual = {
                p
                for p in core.positions(t, r)
                if p[0] < 2 or (p[0] in (3, 5) and p[1] == 1)
            }
            assert set(arms(t, r)) == usual
    print("addresses", sum((2, 4, 6, 8, 12, 24)))
    source = here.parent / "trials355"
    paths = sorted(source.glob("G270/*.gz")) + sorted(source.glob("cross/*.gz"))
    assert len(paths) == 18
    for path in paths:
        grid, key, flags, *_ = path.stem.split("-")
        assert (key, flags) == ("1010Y", "ESS")
        terms = rates(path)
        exact = direct(grid, terms, numbers)
        assert exact == saving(grid, terms, core.geometry, core.positions)
        print(path.stem, "verified", flush=True)
    print("PASS")


if __name__ == "__main__":
    run()
