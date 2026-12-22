"""Cota inferior R de la masa ponderada que dejan libre las clases 7-lisas.

Es reduction/rows/small_exact.py escrito como función de la disposición y
de los pesos por filas. Las clases fijadas se descuentan exactamente. Cada
otro módulo admisible 7-liso hasta 10^8 se cobra por su máximo, los mayores
por su densidad, y un bosque de intersecciones devuelve parte del exceso.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, lcm

from reduction.margin.model import CORE, Q

WT = 10000


def prime(n):
    return all(n % p for p in range(2, isqrt(n) + 1))


def smooth(m):
    for p in (2, 3, 5, 7):
        while m % p == 0:
            m //= p
    return m == 1


EXTRA = tuple(m for m in range(4, 10001, 2) if m not in CORE and smooth(m) and prime(m + 1))
D = lcm(Q, *EXTRA)


@lru_cache(None)
def classes(n, g):
    word = ((1 << n) - 1) // ((1 << g) - 1)
    return tuple(word << j for j in range(g))


@lru_cache(1)
def catalogue():
    """Módulos admisibles 7-lisos hasta 10^8 y la suma de inversos del resto."""

    def enum(i=0, k=1):
        if i == 4:
            if k % 2 == 0:
                yield k
            return
        p = (2, 3, 5, 7)[i]
        while k <= 10**8:
            yield from enum(i + 1, k)
            k *= p

    total = F(35, 16)
    out = []
    for n in enum():
        total -= F(1, n)
        if n >= 4 and prime(n + 1):
            out.append(n)
    assert total >= 0
    return tuple(out), total


def bound(place, weights, parts=False, gains=None):
    """Cota R. Con gains=m devuelve la masa libre que cubriría cada residuo de m."""
    rows = classes(Q, 6)
    anchors, base = place.anchors, place.base

    @lru_cache(maxsize=None)
    def measure(c):
        return sum((c & mask).bit_count() * w for w, mask in zip(weights, rows))

    covered = 0
    for m, r in zip(CORE, place.core):
        covered |= classes(Q, m)[r]
    free = (1 << Q) - 1 - covered
    fixed = dict(anchors + base)
    extra = tuple(m for m in EXTRA if m not in fixed)
    for m, r in base:
        free &= ~classes(Q, m)[r]
    # An anchor covers one value of an extra digit over its projection.
    root = 1
    regions = {0: free}
    for i, (m, r) in enumerate(anchors):
        mask = classes(Q, gcd(m, Q))[r]
        root *= m // gcd(m, Q)
        new = {}
        for k, t in regions.items():
            if t & mask:
                new[k + (1 << i)] = t & mask
            if t & ~mask:
                new[k] = t & ~mask
        regions = new
    table = {}
    for s in range(1 << len(anchors)):
        table[s] = []
        for k, t in regions.items():
            w = root
            for i, (m, r) in enumerate(anchors):
                if k & ~s & (1 << i):
                    p = m // gcd(m, Q)
                    w = w // p * (p - 1)
            table[s].append((w, t))

    @lru_cache(maxsize=None)
    def mass(s, c):
        return sum(w * measure(c & t) for w, t in table[s] if c & t)

    if gains:
        g = gcd(gains, Q)
        return [F(mass(0, c & free), Q * root * WT * (gains // g)) for c in classes(Q, g)]

    def touch(m):
        return sum(1 << i for i, (u, _) in enumerate(anchors) if Q % gcd(u, m))

    touches = {n: touch(n) for n in extra}

    def prep(m):
        ts = touches[m]
        masks = {c & free for c in classes(Q, gcd(Q, m))}
        for i, (u, r) in enumerate(anchors):
            if ts & (1 << i):
                sel = classes(Q, gcd(Q, u))[r]
                masks |= {c & ~sel for c in masks}
        cnt = [mass(ts, c) for c in masks]
        top = max(cnt)
        return sorted((top - w, c) for w, c in zip(cnt, masks))

    options = {m: prep(m) for m in extra}
    scores = {}
    for m, n in combinations(extra, 2):
        if Q % gcd(m, n):
            continue
        period = lcm(m, n, Q)
        x = sorted((w * (period // lcm(Q, m)), c) for w, c in options[m])
        y = sorted((w * (period // lcm(Q, n)), c) for w, c in options[n])
        best = period * WT * root
        for u, c in x:
            if u >= best:
                break
            for v, d in y:
                if u + v >= best:
                    break
                best = min(best, u + v + mass(touches[m] | touches[n], c & d))
        if best:
            scores[m, n] = F(best, period)
    # Greedy forest by decreasing score, then exact minimization on it.
    group = {}

    def comp(v):
        if v not in group:
            group[v] = v
        if group[v] != v:
            group[v] = comp(group[v])
        return group[v]

    near = {}
    for (m, n), x in sorted(scores.items(), key=lambda x: -x[1]):
        if comp(m) != comp(n):
            group[comp(m)] = comp(n)
            near.setdefault(m, []).append(n)
            near.setdefault(n, []).append(m)

    def calc(m, par=0):
        values = [w * (D // lcm(Q, m)) for w, _ in options[m]]
        for n in near[m]:
            if n == par:
                continue
            below = calc(n, m)
            cost = D // lcm(m, n, Q)
            ranked = sorted((w, c) for w, (_, c) in zip(below, options[n]))
            for i, (_, a) in enumerate(options[m]):
                b = D * WT * root
                for w, c in ranked:
                    if w >= b:
                        break
                    b = min(b, w + mass(touches[m] | touches[n], a & c) * cost)
                values[i] += b
        return values

    forest = F(sum(min(calc(m)) for m in near if comp(m) == m), D)
    left = F(mass(0, free), Q * root * WT)
    moduli, tail = catalogue()
    sums = {}
    for n in moduli:
        if n in CORE or n in fixed:
            continue
        key = gcd(Q, n), touch(n)
        sums[key] = sums.get(key, 0) + F(1, lcm(Q, n))
    paid = F(0)
    for (g, s), total in sums.items():
        paid += max(mass(s, c & free) for c in classes(Q, g)) * total
    paid /= root * WT
    gain = forest / (root * WT)
    value = left - paid - tail + gain
    return (value, left, paid, gain) if parts else value
