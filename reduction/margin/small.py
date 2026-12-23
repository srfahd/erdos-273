"""Cota inferior R de la masa ponderada que dejan libre las clases 7-lisas.

Es reduction/rows/small_exact.py escrito como función de la disposición y
de los pesos por filas. Las clases fijadas se descuentan exactamente. Cada
otro módulo admisible 7-liso hasta 10^8 se cobra por su máximo, los mayores
por su densidad, y un bosque de intersecciones devuelve parte del exceso.

El periodo 1058400 añade a 5040 un dígito de cada primo 2, 3, 5 y 7. Sobre
cada residuo módulo 5040 quedan 210 estados de esos cuatro dígitos. Una clase
fijada cuyo módulo divide a 1058400 cubre, sobre su proyección, el cilindro
de estados con sus dígitos. El programa original solo admitía las cuatro
anclas, una por primo y con dígito cero. Aquí se guarda, para cada región de
5040, el conjunto de estados libres, de modo que varias clases pueden
compartir un dígito. Con las 28 clases originales el resultado es idéntico.
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod

from reduction.margin.model import ANCHORS, CORE, PLACE, Q

WT = 10000
PRIMES = (2, 3, 5, 7)
STATES = 210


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


@lru_cache(None)
def cylinder(cond):
    """Estados de los cuatro dígitos adicionales con los dígitos de cond."""
    mask = 0
    for k, e in enumerate(product(range(2), range(3), range(5), range(7))):
        if all(e[PRIMES.index(p)] == d for p, d in cond):
            mask |= 1 << k
    return mask


@lru_cache(None)
def beyond(n):
    """Primos en los que n tiene más dígitos que 5040."""
    return tuple(p for p in PRIMES if n % (p * PLACE[p]) == 0)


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

    @lru_cache(maxsize=None)
    def measure(c):
        return sum((c & mask).bit_count() * w for w, mask in zip(weights, rows))

    covered = 0
    for m, r in zip(CORE, place.core):
        covered |= classes(Q, m)[r]
    free = (1 << Q) - 1 - covered
    fixed = dict(place.anchors + place.base + place.more)
    extra = tuple(m for m in EXTRA if m not in fixed)
    for m, r in place.base:
        free &= ~classes(Q, m)[r]
    # Regions of 5040 by their set of free states of the four extra digits.
    regions = {cylinder(()): free}
    used = {p: set() for p in PRIMES}
    for m, r, cond in place.extras():
        mask = classes(Q, gcd(m, Q))[r]
        gone = cylinder(cond)
        for p, d in cond:
            used[p].add(d)
        new = {}
        for s, t in regions.items():
            if t & mask:
                new[s & ~gone] = new.get(s & ~gone, 0) | (t & mask)
            if t & ~mask:
                new[s] = new.get(s, 0) | (t & ~mask)
        regions = new
    pieces = [(s, t) for s, t in regions.items() if s]
    alive = 0
    for _, t in pieces:
        alive |= t
    # A digit used by no fixed class stands for all such digits.
    choice = {p: sorted(used[p]) + [d for d in range(p) if d not in used[p]][:1] for p in PRIMES}

    @lru_cache(maxsize=None)
    def mass(cond, c):
        states = cylinder(cond)
        scale = prod(p for p, _ in cond)
        return sum((s & states).bit_count() * scale * measure(c & t) for s, t in pieces if c & t)

    @lru_cache(maxsize=None)
    def conds(primes):
        return [tuple(zip(primes, digits)) for digits in product(*(choice[p] for p in primes))]

    if gains:
        g = gcd(gains, Q)
        unit = lcm(Q, gains) * STATES * WT
        if g == gains or gains in ANCHORS:
            cond = tuple((p, 0) for p in beyond(gains))
            return [F(mass(cond, c & alive), unit) for c in classes(Q, g)]
        out = []
        for r in range(gains):
            cond = tuple((p, r // PLACE[p] % p) for p in beyond(gains))
            out.append(F(mass(cond, classes(Q, g)[r % g] & alive), unit))
        return out

    def prep(m):
        found = {}
        for c in classes(Q, gcd(Q, m)):
            for cond in conds(beyond(m)):
                found[c & alive, cond] = mass(cond, c & alive)
        top = max(found.values())
        return sorted((top - w, c, cond) for (c, cond), w in found.items())

    def both(a, b):
        return tuple(sorted(a + b))

    options = {m: prep(m) for m in extra}
    scores = {}
    for m, n in combinations(extra, 2):
        if Q % gcd(m, n):
            continue
        period = lcm(m, n, Q)
        x = sorted((w * (period // lcm(Q, m)), c, cond) for w, c, cond in options[m])
        y = sorted((w * (period // lcm(Q, n)), c, cond) for w, c, cond in options[n])
        best = period * WT * STATES
        for u, c, first in x:
            if u >= best:
                break
            for v, d, second in y:
                if u + v >= best:
                    break
                best = min(best, u + v + mass(both(first, second), c & d))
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
        values = [w * (D // lcm(Q, m)) for w, _, _ in options[m]]
        for n in near[m]:
            if n == par:
                continue
            below = calc(n, m)
            cost = D // lcm(m, n, Q)
            ranked = sorted((w, c, cond) for w, (_, c, cond) in zip(below, options[n]))
            for i, (_, a, first) in enumerate(options[m]):
                b = D * WT * STATES
                for w, c, second in ranked:
                    if w >= b:
                        break
                    b = min(b, w + mass(both(first, second), a & c) * cost)
                values[i] += b
        return values

    forest = F(sum(min(calc(m)) for m in near if comp(m) == m), D)
    left = F(mass((), alive), Q * STATES * WT)
    moduli, tail = catalogue()
    sums = {}
    for n in moduli:
        if n in CORE or n in fixed:
            continue
        key = gcd(Q, n), beyond(n)
        sums[key] = sums.get(key, 0) + F(1, lcm(Q, n))
    paid = F(0)
    for (g, primes), total in sums.items():
        paid += max(mass(cond, c & alive) for c in classes(Q, g) for cond in conds(primes)) * total
    paid /= STATES * WT
    gain = forest / (STATES * WT)
    value = left - paid - tail + gain
    return (value, left, paid, gain) if parts else value

