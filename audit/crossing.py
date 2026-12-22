"""La corrección de los primeros cruces de dozen/README.md §2.

1. Modelo pequeño y exacto. Con exponentes acotados la ley de T es finita y
   se comprueba, para listas arbitrarias de cofactores retenidos, que

       E[g_a(X(T)/q)] <= (a/q) E[X(T)] - sum_{T<=N} Pr(T) min - sum_n Pr(E_n) min_n,

   donde n recorre los primeros cruces, E_n es el suceso de que la lista
   ordenada de factores de T empiece por n, y min_n = min(a X(n)/q, a - 1).

2. Escala real. Para q = 29 (y 31 con --stages 2) se recalculan con otro
   algoritmo los cuatro totales que imprime dozen/cross.cpp: masa de los
   cruces, crédito, primer momento rechazado y primer momento total. Los
   divisores se suman con una transformada sobre un diccionario y las
   probabilidades con la fórmula cerrada de cada exponente.
"""

import argparse
import random
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path

from audit.stage import A, B, PRIMES, screened

PS = PRIMES + (59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127)
AS = A + (251, 260) + (268,) * 13
BS = B + (200, 203) + (240,) * 13
N = 4 * 10**11


def toy(rng):
    primes = rng.choice([(2, 3), (2, 3, 5), (2, 3, 5, 7)])
    cap = {p: rng.randint(1, 4 if p == 2 else 3) for p in primes}
    tails = {}
    for p in primes:
        a = F(1) if p == 2 else F(rng.randint(100, 100 * p), 100)
        b = F(1) if p == 2 else F(rng.randint(100, 100 * p), 100)
        tails[p] = [F(1), a / p] + [a * b / p**j for j in range(2, cap[p] + 1)] + [F(0)]
    q = rng.choice([11, 13, 17])
    a = F(rng.randint(100, 100 * q), 100)
    limit = rng.randint(2, 60)
    keep = rng.random()
    retained = {}

    def kept(d):
        if d not in retained:
            retained[d] = rng.random() < keep
        return retained[d]

    def count(t):
        """Divisores pares retenidos de un vector de exponentes."""
        total = 0
        for e in product(*[range(t[p] + 1) for p in primes]):
            if e[0]:
                total += kept(prod(p**k for p, k in zip(primes, e)))
        return total

    exact = linear = inside = crossing = F(0)
    begins = {}
    for e in product(*[range(cap[p] + 1) for p in primes]):
        if not e[0]:
            continue
        t = dict(zip(primes, e))
        pr = prod(tails[p][t[p]] - tails[p][t[p] + 1] for p in primes)
        if not pr:
            continue
        value = prod(p**k for p, k in t.items())
        x = count(t)
        exact += pr * max(F(0), 1 - a + a * F(x, q))
        linear += pr * a * F(x, q)
        low = min(a * F(x, q), a - 1)
        if value <= limit:
            inside += pr * low
            continue
        # First crossing of the ordered factors: n = f r with f <= limit.
        part = 1
        n = {p: 0 for p in primes}
        for p in primes:
            for _ in range(t[p]):
                part *= p
                n[p] += 1
                if part > limit:
                    break
            if part > limit:
                break
        assert part > limit and part // p <= limit
        crossing += pr * min(a * F(count(n), q), a - 1)
        assert count(n) <= x
        key = tuple(n[r] for r in primes)
        begins[key] = begins.get(key, 0) + pr
    # Closed form for Pr(E_n): exact exponents below the last prime of n.
    for key, value in begins.items():
        last = max(i for i, k in enumerate(key) if k)
        closed = tails[primes[last]][key[last]]
        for i in range(last):
            closed *= tails[primes[i]][key[i]] - tails[primes[i]][key[i] + 1]
        if closed != value:
            raise SystemExit("Falla la fórmula cerrada de Pr(E_n)")
    if exact != linear - sum_min(primes, cap, tails, a, q, count):
        raise SystemExit("Falla la identidad de la bisagra")
    if exact > linear - inside - crossing:
        raise SystemExit("Falla la corrección de los primeros cruces")
    return exact == linear - inside - crossing


def sum_min(primes, cap, tails, a, q, count):
    total = F(0)
    for e in product(*[range(cap[p] + 1) for p in primes]):
        if e[0]:
            t = dict(zip(primes, e))
            pr = prod(tails[p][t[p]] - tails[p][t[p] + 1] for p in primes)
            total += pr * min(a * F(count(t), q), a - 1)
    return total


def full(j):
    """Los totales de dozen/cross.cpp en la etapa j, con otro algoritmo."""
    q, a = PS[j], F(AS[j], 100)

    def tail(i, k):
        if k == 0:
            return F(1)
        x, y = F(AS[i], 100), F(BS[i], 100)
        return x / PS[i] if k == 1 else x * y / PS[i] ** k

    def point(i, k):
        return tail(i, k) - tail(i, k + 1)

    gaps = [point(i, 0) for i in range(j)]
    nodes = {}
    stack = [(2, 0, 1, F(1), tail(0, 1))]
    while stack:
        n, i, k, before, divides = stack.pop()
        nodes[n] = (before * tail(i, k), divides)
        if n > N:
            continue
        stack.append((n * PS[i], i, k + 1, before, divides * tail(i, k + 1) / tail(i, k)))
        skip = before * point(i, k)
        for s in range(i + 1, j):
            stack.append((n * PS[s], s, 1, skip, divides * tail(s, 1)))
            skip *= gaps[s]
    order = sorted(nodes)
    own = {n: 0 if screened(n * q + 1) else 1 for n in order}
    count = dict(own)
    for p in PS[:j]:
        for n in order:
            m = n * p
            if m in count:
                count[m] += count[n]
    # Direct enumeration of even divisors on a sample of crossings.
    rng = random.Random(273)
    crossings = [n for n in order if n > N]
    for n in rng.sample(crossings, 300):
        divs = [1]
        for p in PS[:j]:
            k = 1
            grown = list(divs)
            while n % (p * k) == 0:
                k *= p
                grown += [d * k for d in divs]
            divs = grown
        direct = sum(own[d] for d in divs if d % 2 == 0)
        if direct != count[n]:
            raise SystemExit("La transformada de divisores no coincide con la enumeración")
    mass = sum(nodes[n][0] for n in crossings)
    credit = sum(nodes[n][0] * min(a * F(count[n], q), a - 1) for n in crossings)
    rejected = sum(nodes[n][1] * a / q for n in crossings if not own[n])
    total = sum(nodes[n][1] * a / q for n in crossings)
    return len(nodes), len(crossings), mass, credit, rejected, total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=400)
    parser.add_argument("--stages", type=int, default=1)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    equal = sum(toy(rng) for _ in range(args.cases))
    print(f"modelo pequeño: {args.cases} casos, {equal} igualdades, fallos 0")
    book = {}
    for line in Path("dozen/cross.txt").read_text().splitlines():
        parts = [int(x) for x in line.split()]
        book[parts[0]] = parts[1:]
    for j in range(9, 9 + args.stages):
        size, border, mass, credit, rejected, total = full(j)
        theirs = book[PS[j]]
        assert (size, border) == tuple(theirs[:2])
        worst = 0
        for mine, value in zip((mass, credit, rejected, total), theirs[3:]):
            gap = mine - F(value, 10**18)
            if not 0 <= gap <= F(size * 140, 10**24) + F(1, 10**18):
                raise SystemExit(f"q={PS[j]}: un total no coincide: {float(gap):.3e}")
            worst = max(worst, gap)
        print(
            f"q={PS[j]}: nodos {size} cruces {border} deducción {float(credit + rejected):.12e}"
            f" diferencia máxima {float(worst):.1e}"
        )
    print("PASS")


if __name__ == "__main__":
    main()
