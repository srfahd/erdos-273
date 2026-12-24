"""Charge high powers only above the spare coverage at a middle prime."""

import subprocess as sp
from fractions import Fraction as F
from pathlib import Path

from dozen.hinge import charge
from dozen.middle import (
    GRID,
    HERE,
    LIMIT,
    PRIMES,
    START,
    C,
    K,
    S,
    add_prime,
    ceil,
    cost,
    cum_mass,
    inflate,
    initial,
    intervals,
    profile,
    rank,
    sieve,
    trials,
    update,
    upper,
    wheel,
)
from weights.check import HERE as WEIGHTS
from weights.check import build


def threshold(q, d, k, r, last=113):
    if last == 131:
        assert q >= 137 and (d, k, r) == (2, 112, 137)
        # Exclude the three short cofactor periods left by the constant level.
        k = {139: 113, 311: 114, 541: 118}.get(q, k)
        return max(F(136, q), 1 - F((q - k) ** 2, q * q), F(21, 100))
    if last == 127:
        assert q >= 131 and (d, k, r) == (2, 126, 239)
        if q == 131:
            return 1 - F(23, q * q)
        return max(1 - F((q - k) ** 2, q * q), F(21, 100))
    assert last == 113
    if d == 1:
        return max(F(k, q), F(1, 5))
    assert 127 <= r <= 252
    return max(
        1 - F((q - k) ** 2, q * q), 1 - F((q - 126) * (q + 127 - r), q * q), F(21, 100)
    )


def spare(q, d, last=113):
    if last == 131:
        assert d == 2 and q >= 137
        return F(
            49 if q == 137 else 35 if q == 139 else 25 if q < 155
            else 18 if q < 200 else 8 if q < 300 else 2, 100
        )
    if last == 127:
        assert d == 2 and q >= 131
        return F(
            (
                38
                if q == 131
                else 28 if q < 140 else 16 if q < 200 else 8 if q < 300 else 2
            ),
            100,
        )
    assert last == 113
    if d == 1:
        return F(
            39
            if q <= 137
            else 42
            if q < 180
            else 45
            if q < 250
            else 48
            if q < 400
            else 51,
            100,
        )
    return F(
        57
        if q == 127
        else 35
        if q <= 131
        else 25
        if q <= 139
        else 14
        if q < 200
        else 6
        if q < 300
        else 2,
        100,
    )


def improve_third(curve):
    vals = [(p, tuple(trials(p, *profile(113, p)))) for p in PRIMES[:6]]

    def inside(i, m, z):
        if i == len(vals):
            return z
        p, t = vals[i]
        value = 0
        for j, k, h, a, b in t:
            if m * p**j > LIMIT:
                break
            value += inside(i + 1, m * p**j, z * k**3 * a // b)
        return value

    return inside(0, 1, S) - sum(
        int(a) ** 3 * int(b) * 10**12 for a, b in map(str.split, curve.splitlines())
    )


def extra17(standard, screened, a, b, c, d):
    p = 17
    base = b * d * p**21
    v = [0] * (C + 1)
    for t, k, h, n, m in trials(p, a, b, c, d):
        assert k == 1 + t
        factor = n * (base // m)
        for i, (x, y) in enumerate(zip(standard, screened)):
            if x or y:
                v[min(C, i + h)] += (t * x + y) * factor
    v[C] += 23 * a * c * sum(standard)
    return [ceil(z, base) for z in v]


def run(curve, counts, d, level, r, cutoff, exponent, screen, *, last=113):
    assert last in (113, 127, 131)
    j = 6
    assert 1 <= d <= 2 and 0 < level < 127
    assert START <= cutoff < LIMIT and LIMIT % cutoff == 0
    assert exponent > 0 and 2 <= j <= 20
    assert (S, GRID, C, K) == (10**30, 64, 2048, 36)
    prime = sieve(10 * START)
    assert tuple(p for p in range(128) if prime[p]) == PRIMES
    base = initial(curve, last)
    third, prod, powers = 13 * S, S, 0
    bound = 1250 if d == 2 else 700
    screened = initial(screen, last)
    for p in range(2, bound + 1):
        if not prime[p]:
            continue
        if p == 131 and last == 131:
            a, b, c, e = 268, 100, 240, 100
        elif p <= last:
            a, b, c, e = profile(min(last, 127), p)
        else:
            theta = threshold(p, d, level, r, last)
            gap = (1 - theta) * spare(p, d, last)
            mult = 1 / (1 - theta - gap)
            powers += charge(p, [S], cum_mass(base), d, theta, mult)
            # T_p has tails min(1,mult/p^i). Only the first can saturate.
            assert 1 <= mult <= p * p
            first = min(F(p), mult)
            later = mult / first
            a, b = first.numerator, first.denominator
            c, e = later.numerator, later.denominator
        prod = rank(a, b, c, e, p, j, 1, prod)
        if p == 17:
            base = extra17(base, screened, a, b, c, e)
        elif p > 13:
            base = add_prime(base, p, a, b, c, e)
        if p > 2:
            z = (p - 1) ** 3
            third += ceil(
                third * a * (7 * e * z + c * (19 * p * p - 20 * p + 7)), b * e * p * z
            )
        if p == 13:
            third -= improve_third(curve)
    table = cum_mass(base)
    mom = [S] + [0] * K
    pay = 0
    theta = threshold(bound + 1, d, level, r, last)
    assert theta == (F(1, 5) if d == 1 else F(21, 100))
    for p, m, t in intervals(prime, counts, cutoff, True):
        if m <= bound:
            continue
        if p <= bound:
            p = bound + 1
            t = prime.count(1, p, m + 1)
        if m <= cutoff:
            a, b = (127, 100) if d == 2 else (13, 10)
            if d == 1 and p < 2400:
                a, b = 2, 1
            prod = rank(a, b, 1, 1, p, j, t, prod)
        else:
            assert p > cutoff
            a, b = 2, 1
        mom = update(mom, p, t, a, b)
        third = inflate(third, p, t, a, b)
        if p > cutoff:
            pay += t * cost(p, mom, table, a, b)
        else:
            powers += t * charge(p, mom, table, d, theta, F(a, b))

    growth = F(21, 10)
    assert 2**39 < LIMIT and 7 * LIMIT < F(701, 100) * (LIMIT - 8)
    assert (1 - F(2804, 390000)) ** (-100) < growth < 4
    far = F(2 * 32 * third, 27 * 39 * S * LIMIT**2) * growth / (1 - growth / 4)
    target = 10**exponent * S**j
    lo, hi = 1, 10 ** (30 + ceil(exponent, j)) + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**j <= target:
            lo = mid
        else:
            hi = mid
    assert lo**j <= target < (lo + 1) ** j
    return F(pay, S), far, F(prod, lo) * wheel(j), F(powers, S)


ROWS = ((1, 117, 0, 10**9, 100), (2, 124, 247, 5 * 10**11, 160))


def exterior(tmp, margin):
    outputs = {}
    for source in (
        HERE / "quotients.cpp",
        HERE / "smooth.cpp",
        Path(__file__).with_name("wheel17.cpp"),
        WEIGHTS / "local.cpp",
    ):
        binary = build(tmp, source)
        outputs[source.stem] = sp.check_output([binary], text=True)
    local = outputs["local"]
    assert local == (WEIGHTS.parent / "checks/weights-local.txt").read_text()
    pairs = [
        tuple(int(t.split("=")[1]) for t in s.split()) for s in local.splitlines()[:-1]
    ]
    assert len(pairs) == 29 and max(max(x, y) for q, D, x, y, l in pairs) == 118
    assert [(q, D, x, y, l) for q, D, x, y, l in pairs if x >= 118] == [
        (541, 14414400, 118, 73, 14414400)
    ]
    print(local.splitlines()[-1], flush=True)
    print(
        "depth k r X l finite far large powers total small_period (scale 10^15)",
        flush=True,
    )
    for row in ROWS:
        costs = run(outputs["smooth"], outputs["quotients"], *row, outputs["wheel17"])
        corr = F(157 * 162, 10000 * 14414400) if row[0] == 1 else F()
        print(
            *row, *(upper(c) for c in costs), upper(sum(costs)), upper(corr), flush=True
        )
        assert F(upper(sum(costs)) + upper(corr), 10**15) < margin

    from cut.centres import centres

    centres(tmp, margin, outputs, pairs)
