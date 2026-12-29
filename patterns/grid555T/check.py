"""Reprice the two new assignments by separate mixed comparisons in quarters."""

from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from address555T import check as d
from more198Z import check as core
from pair555T import check as p

words = ("0100100", "0101100")
mixed = set(core.mixed)
assert len(mixed) == 517
common = {
    10,
    22,
    28,
    30,
    40,
    42,
    60,
    66,
    70,
    88,
    100,
    112,
    126,
    150,
    198,
    210,
    250,
    270,
    330,
}
short0 = common | {196, 280, 336, 352, 400, 420, 448}
third1 = common | {196, 280, 336, 352, 378, 396, 420, 448, 462, 660}
short1 = third1 | {616, 672, 700, 726, 880, 990, 1320, 1372, 1408, 1452, 1600}
variants = (
    (words[0], False, short0),
    (words[1], False, short1),
    (words[1], True, third1),
)


def solve(word, thirds, fixed, B):
    quarters = [
        (z, q, y)
        for z in range(2)
        for q in range(4)
        for y in range(3 if z and thirds else 1)
    ]
    s = int(word[3])
    d.s, d.at88, d.at112 = s, (3, 0)[s], 0
    p.small, p.at198, p.include112 = True, 3, False
    p.lengths = d.lengths
    core.allowed, core.factors = d.allowed, p.factors
    for f in (p.local, p.credits, p.factors, d.extra):
        f.cache_clear()
    raw = json.loads((d.here / (word + ".json")).read_text())
    A = {m: r for m, r, *_ in raw}
    assert mixed <= A.keys() and A[40] % 8 == 5
    with gzip.open(d.here / (word + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, d.code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    n, initial = core.check(d.code, "555T", None, cert, B, jobs)
    weight = 0
    old = {m: Counter() for m in mixed}
    new = {m: Counter() for m in mixed}
    rates = Counter()
    for k, v in cert:
        if k[0] != "p":
            continue
        _, z, level, u, i, j, h, order = k
        weight += v
        prices = jobs[core.request(k, d.code, "555T")]
        for m in mixed:
            for r in core.residues(z, level, u, gcd(m, 144)):
                old[m][r] += v * prices[m]
                if z >= 3:
                    new[m][r] += v * prices[m]
        if z < 2:
            for q in range(4):
                if q % (2 ** (level - 1)) == u:
                    for y in range(3 if z and thirds else 1):
                        rates[z, q, y, i, j, h] += v
    options = {m: [r for r in range(gcd(m, 144)) if d.allowed(m, r)] for m in mixed}
    # Absolute units are weight times 1/S.
    before = sum(max(old[m][r] for r in options[m]) for m in mixed)
    positions = {}
    for m in mixed:
        for r in options[m]:
            positions[m, r] = tuple(
                (z, q, y)
                for z, q, y in quarters
                if r % 2 == 0
                and (m % 3 or r % 3 == z)
                and (r - 2 * q) % gcd(m, 8) == 0
                and (not thirds or not z or m % 9 or r // 3 % 3 == y)
            )
    required = {
        m: tuple(
            (z, q, y)
            for z, q, y in quarters
            if A[m] % 2
            and (m % 3 or A[m] % 6 == (5, 3)[z])
            and (A[m] - 3 - 2 * q) % gcd(m, 8) == 0
            and (not thirds or not z or m % 9 or (A[m] - A[126]) % 9 == y * 3)
        )
        for m in fixed
    }
    assert all(required[m] in (positions[m, r] for r in options[m]) for m in fixed)
    assert common <= fixed <= mixed and all(required[m] for m in fixed)
    free = mixed - fixed
    assert all(len(options[m]) == gcd(m, 144) for m in free)
    low = 0
    charge = {m: Counter() for m in free}
    for (z, q, y, i, j, h), rate in sorted(rates.items()):
        length = (
            208
            + 240 * (z == 0)
            + 40 * (q % 2)
            + 200 * (q == 1)
            + 200 * (z == s and q % 2 == 1)
        )
        assert length == d.lengths(z, q, 1)[0]
        H = Fraction(max(0, min(800, length) - i), 1000 - i)
        early = [m for m in fixed if (z, q, y) in required[m]]
        order = tuple(sorted(early) + sorted(free) + sorted(fixed - set(early)))
        shape = ((32,) * (27 if z and thirds else 81), 5)
        pr = core.task((shape, (i, j, h), order, ((H,) * 4,) * 2))
        low += rate * sum(pr[m] for m in early)
        for m in free:
            charge[m][z, q, y] += rate * pr[m]
    for m in free:
        low += max(
            new[m][r] + sum(charge[m][pos] for pos in positions[m, r])
            for r in options[m]
        )
    change = (before - low) * 10**15 // (weight * core.S)
    print(
        word,
        int(thirds),
        len(fixed),
        max(fixed),
        n,
        len(rates),
        initial,
        change,
        initial + change,
        flush=True,
    )
    assert initial + change > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    print("word thirds fixed largest tests rectangles base change final")
    for word, thirds, fixed in variants:
        solve(word, thirds, fixed, B)
    print("PASS")
