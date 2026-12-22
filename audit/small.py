"""Las cotas para las clases de módulo pequeño, por enumeración.

Sobre periodos reducidos se comprueba con fracciones exactas:

* PROOF.md §1: B(U) no supera el exceso real de las clases;
* SMOOTH.md §3 y branches/README.md §3: la masa ponderada de una clase y de
  la intersección de una arista es exacta por el teorema chino cuando
  mcd(m, n) | Q, la deducción del bosque es válida y la recursión por
  árboles da el mínimo sobre todas las fases;
* cut/README.md §1: la cota condicional de la unión por ejes primos y la
  cota de sus incrementos.

El control negativo usa aristas con mcd(m, n) que no divide a Q.
"""

import argparse
import random
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod

from audit.toy import val

SHAPES = [(60, 3600), (72, 864), (120, 3600), (36, 1296), (180, 5400)]


def weight(rng, q):
    """Peso en centésimas sobre el complemento de unas clases colocadas."""
    alive = [1] * q
    placed = []
    for m in rng.sample([d for d in range(2, q + 1) if q % d == 0], rng.randint(0, 4)):
        a = rng.randrange(m)
        placed.append((m, a))
        for x in range(a, q, m):
            alive[x] = 0
    kind = rng.randrange(3)
    w = []
    for x in range(q):
        if not alive[x]:
            w.append(F(0))
        elif kind == 0:
            w.append(F(1))
        elif kind == 1:
            w.append(F(rng.choice([0, 25, 50, 75, 100, 100]), 100))
        else:
            w.append(F([100, 0, 87, 98, 96, 87][x % 6], 100))
    return w, placed


def mass(w, q, n, members):
    """Masa ponderada de un conjunto de residuos módulo n."""
    return F(sum(w[x % q] for x in members), 1) / n


def forest_case(rng, stats):
    q, big = rng.choice(SHAPES)
    w, _ = weight(rng, q)
    pool = [m for m in range(4, big + 1, 2) if big % m == 0 and q % m]
    mods = rng.sample(pool, rng.randint(2, 6))
    n = lcm(q, *mods)
    res = {m: rng.randrange(m) for m in mods}
    cls = {m: set(range(res[m], n, m)) for m in mods}
    d = {m: gcd(m, q) for m in mods}

    gains = {m: [F(0)] * d[m] for m in mods}
    for m in mods:
        for x in range(q):
            gains[m][x % d[m]] += w[x] / lcm(q, m)
    edges = {}

    def gain(m, j):
        return gains[m][j % d[m]]

    def edge(m, k, j, i):
        if (m, k) not in edges:
            table = {}
            for x in range(q):
                key = (x % d[m], x % d[k])
                table[key] = table.get(key, 0) + w[x] / lcm(q, m, k)
            edges[m, k] = table
            edges[k, m] = {(b, a): v for (a, b), v in table.items()}
        return edges[m, k].get((j % d[m], i % d[k]), F(0))

    for m in mods:
        if mass(w, q, n, cls[m]) != gain(m, res[m]):
            raise SystemExit("La masa de una clase no es la del teorema chino")
    good = []
    for i, m in enumerate(mods):
        for k in mods[i + 1 :]:
            true = mass(w, q, n, cls[m] & cls[k])
            formula = edge(m, k, res[m], res[k])
            if q % gcd(m, k) == 0:
                if true != formula:
                    raise SystemExit("La intersección de una arista no es exacta")
                good.append((m, k))
            else:
                stats["bad_edges"] += 1
                stats["bad_wrong"] += true != formula
    rng.shuffle(good)
    root = {m: m for m in mods}

    def find(m):
        while root[m] != m:
            m = root[m]
        return m

    tree = []
    for m, k in good:
        if find(m) != find(k) and rng.random() < 0.85:
            root[find(m)] = find(k)
            tree.append((m, k))
    whole = set().union(*cls.values())
    true = mass(w, q, n, whole)
    bound = sum(gain(m, res[m]) for m in mods) - sum(
        edge(m, k, res[m], res[k]) for m, k in tree
    )
    if true > bound:
        raise SystemExit("Falla la deducción del bosque")
    stats["forest"] += 1
    stats["tight"] += true == bound and bool(tree)

    # Tree recursion against the minimum over all projected phases.
    best = {m: max(gain(m, j) for j in range(d[m])) for m in mods}
    children = {m: [] for m in mods}
    seen = set()

    def hang(m):
        seen.add(m)
        for x, y in tree:
            for parent, child in ((x, y), (y, x)):
                if parent == m and child not in seen:
                    children[m].append(child)
                    hang(child)

    roots = []
    for m in mods:
        if m not in seen:
            roots.append(m)
            hang(m)

    memo = {}

    def cost(m, j):
        if (m, j) not in memo:
            total = best[m] - gain(m, j)
            for k in children[m]:
                total += min(cost(k, i) + edge(m, k, j, i) for i in range(d[k]))
            memo[m, j] = total
        return memo[m, j]

    least = sum(min(cost(m, j) for j in range(d[m])) for m in roots)
    if true > sum(best.values()) - least:
        raise SystemExit("Falla la cota con máximos menos el bosque")
    if prod(d.values()) <= 20000:
        direct = min(
            sum(best[m] - gain(m, j) for m, j in zip(mods, phase))
            + sum(
                edge(m, k, phase[mods.index(m)], phase[mods.index(k)]) for m, k in tree
            )
            for phase in product(*[range(d[m]) for m in mods])
        )
        if direct != least:
            raise SystemExit("La recursión del bosque no da el mínimo")
        stats["recursion"] += 1


def excess_case(rng, stats):
    """B(U) de PROOF.md §1 frente al exceso real."""
    q, big = rng.choice(SHAPES)
    core = [(m, rng.randrange(m)) for m in rng.sample([d for d in range(2, q + 1) if q % d == 0], rng.randint(1, 6))]
    pool = [m for m in range(2, big + 1) if big % m == 0 and m not in dict(core)]
    extra = [(m, rng.randrange(m)) for m in rng.sample(pool, rng.randint(1, 8))]
    n = lcm(q, *[m for m, _ in extra])
    u = set()
    for m, a in core:
        u |= set(range(a, q, m))
    b = sum(F(1, m) for m, _ in core) - F(len(u), q)
    for m, _ in extra:
        g = gcd(q, m)
        b += F(min(sum(1 for x in u if x % g == j) for j in range(g)), lcm(q, m))
    whole = set()
    for m, a in core + extra:
        whole |= set(range(a, n, m))
    true = sum(F(1, m) for m, _ in core + extra) - F(len(whole), n)
    if b > true:
        raise SystemExit("B(U) supera el exceso real")
    stats["excess"] += 1
    stats["excess_tight"] += b == true


def axes_case(rng, stats):
    """La cota condicional 1 - prod_p (1 - s_p)_+ de cut/README.md §1."""
    q, big = rng.choice(SHAPES)
    w, _ = weight(rng, q)
    primes = [p for p in (2, 3, 5) if big % p == 0]
    pool = []
    for m in range(2, big + 1):
        if big % m == 0:
            b = m // gcd(m, q)
            if b == 1 or sum(b % p == 0 for p in primes) == 1:
                pool.append(m)
    mods = rng.sample(pool, rng.randint(2, 7))
    n = lcm(q, *mods)
    res = [(m, rng.randrange(m)) for m in mods]

    def upper(assigned, x):
        s = {p: F(0) for p in primes}
        for m, a in assigned:
            dm = gcd(m, q)
            if (x - a) % dm:
                continue
            b = m // dm
            if b == 1:
                return F(1), s, True
            p = next(p for p in primes if b % p == 0)
            s[p] += F(1, b)
        return 1 - prod(max(F(0), 1 - v) for v in s.values()), s, False

    covered = set()
    for m, a in res:
        covered |= set(range(a, n, m))
    for x in range(q):
        fibre = range(x, n, q)
        true = F(sum(1 for y in fibre if y in covered), n // q)
        if true > upper(res, x)[0]:
            raise SystemExit("Falla la cota condicional de la unión")
    stats["axes"] += 1
    # Increments: each new assignment adds at most its bound in any earlier state.
    order = list(res)
    rng.shuffle(order)
    for x in range(q):
        for cut in range(len(order)):
            before = order[:cut]
            value, s, full = upper(before, x)
            later = F(0)
            for m, a in order[cut:]:
                dm = gcd(m, q)
                if (x - a) % dm or full:
                    continue
                b = m // dm
                rest = [p for p in primes if b == 1 or b % p]
                later += F(1, b) * prod(max(F(0), 1 - s[p]) for p in rest)
            if upper(order, x)[0] > value + later:
                raise SystemExit("Falla la cota de los incrementos")
    stats["increments"] += 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=600)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    stats = dict.fromkeys(
        ["forest", "tight", "recursion", "bad_edges", "bad_wrong", "excess", "excess_tight", "axes", "increments"], 0
    )
    for _ in range(args.cases):
        forest_case(rng, stats)
        excess_case(rng, stats)
        axes_case(rng, stats)
    print(f"bosques {stats['forest']} con igualdad {stats['tight']} recursiones exactas {stats['recursion']}")
    print(f"B(U): {stats['excess']} casos, {stats['excess_tight']} igualdades")
    print(f"ejes: {stats['axes']} casos, incrementos {stats['increments']}")
    print(f"control: {stats['bad_wrong']} de {stats['bad_edges']} aristas con mcd que no divide a Q dan una intersección falsa")
    if not stats["bad_wrong"]:
        raise SystemExit("El control negativo no detectó nada")
    print("PASS")


if __name__ == "__main__":
    main()
