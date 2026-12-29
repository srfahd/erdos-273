"""Recompute the cost by direct enumeration in the original coordinates."""

from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

from check import core, d, p, mixed, variants


def replay(word, thirds, fixed, B):
    s = int(word[3])
    d.s, d.at88, d.at112 = s, (3, 0)[s], 0
    p.small, p.at198, p.include112 = True, 3, False
    p.lengths = d.lengths
    core.allowed, core.factors = d.allowed, p.factors
    for f in (p.local, p.credits, p.factors):
        f.cache_clear()
    A = {m: r for m, r, *_ in json.loads((d.here / (word + ".json")).read_text())}
    free = mixed - fixed
    period = 72 if thirds else 24
    parts = {}
    for x in range(period):
        destination = {5: 0, 3: 1, 0: 3, 4: 5}.get(x % 6)
        if destination is None:
            continue
        if destination >= 3:
            label = (destination,)
        else:
            q = (1 + (x - A[40]) // 2) % 4
            y = (x - A[126]) // 3 % 3 if destination == 1 and thirds else 0
            label = destination, q, y
        parts.setdefault(label, []).append(x)
    cost = Counter()
    weight = 0
    with gzip.open(d.here / (word + ".gz")) as archive:
        cert = json.load(archive)
    keys = {core.request(k, d.code, "555T") for k, v in cert if k[0] == "p"}
    # Eliminate every mixed price before adding the new one.
    _, ceiling = core.check(d.code, "555T", None, cert, B, {key: {} for key in keys})
    for k, v in cert:
        if k[0] != "p":
            continue
        weight += v
        _, z, l, u, i, j, h, order = k
        for label, xs in parts.items():
            if label[0] != z:
                continue
            if z >= 3:
                prices = core.evaluate(core.request(k, d.code, "555T"))
                current = free
            else:
                _, q, y = label
                if q % 2 ** (l - 1) != u:
                    continue
                chosen = {
                    m
                    for m in fixed
                    if any((x - A[m]) % gcd(m, period) == 0 for x in xs)
                }
                current = chosen | free
                singleton = {10, 30, 40, 60, 100, 150, 250} & chosen
                amount = sum(1000 // gcd(m, 125) for m in singleton)
                H = Fraction(max(0, min(800, amount) - i), 1000 - i)
                rows = 81 * 24 * len(xs) // period
                histogram = ((32,) * rows, 5)
                neworder = sorted(chosen) + sorted(free) + sorted(fixed - chosen)
                prices = core.task(
                    (histogram, (i, j, h), tuple(neworder), ((H,) * 4,) * 2)
                )
            for m in current:
                cost[m, label] += v * prices[m]
    total = 0
    for m in mixed:
        fees = [0] * gcd(m, period)
        for label, xs in parts.items():
            for r in {x % len(fees) for x in xs}:
                fees[r] += cost[m, label]
        total += fees[A[m] % len(fees)] if m in fixed else max(fees)
    debit = (total * 10**15 + weight * core.S - 1) // (weight * core.S)
    print(word, int(thirds), ceiling, debit, ceiling - debit, flush=True)
    assert ceiling > debit


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    print("word thirds nonmixed debit margin")
    for args in variants:
        replay(*args, B)
    print("PASS")
