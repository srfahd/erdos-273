"""La comparación dígito a dígito de PROOF.md §3 sobre el periodo 5040.

Para un conjunto superviviente S módulo Q = 5040 y términos (d, a, k) con
peso k activo en x ≡ a (mód d), la afirmación es

    sum_x 1_S(x) g(K(x))  <=  sum_x 1_{S*}(x) g(K0(mcd(x, N))),

donde S* es la compresión en el orden del texto, K0(b) suma los pesos con
d | b, g es una bisagra convexa creciente y N es Q o un múltiplo con un
dígito adicional sobre el que S es constante. También se comprueba que

* la compresión de core.py coincide con una implementación independiente;
* la masa comprimida por capas es u_{mcd(T,Q)}, como usa bounds.py;
* el conjunto cubierto comprimido crece con la inclusión (poda de core.py).

Los controles negativos invierten la compresión, omiten un dígito o
truncan la bisagra en uno, y deben fallar.
"""

import argparse
import random
import sys
from fractions import Fraction as F
from math import gcd

from audit.toy import compress, shells

Q = 5040
COORDS = [(2, 4), (3, 2), (5, 1), (7, 1)]
# (2,2),(2,4),(2,8),(3,3),(3,1),(5,1),(7,1),(2,1) as (prime, digit index).
ORDER = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 0), (5, 0), (7, 0), (2, 0)]
CORE = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)


def survivors(rng, point=None):
    if point is not None:
        # Adverse case: the survivors surround one point, which the terms
        # will require. Here the comparison is nearly an equality.
        d0 = rng.choice([d for d in range(1, Q + 1) if Q % d == 0])
        alive = [1 if (x - point) % d0 == 0 else 0 for x in range(Q)]
        for m in rng.sample(CORE, rng.randint(0, 4)):
            a = rng.randrange(m)
            if (point - a) % m:
                for x in range(a, Q, m):
                    alive[x] = 0
        return alive
    kind = rng.randrange(4)
    alive = [1] * Q
    if kind == 0:
        mods = CORE
    elif kind == 1:
        mods = rng.sample(CORE, rng.randint(1, 10))
    elif kind == 2:
        mods = [m for m in range(2, 200) if Q % m == 0 and rng.random() < 0.2]
    else:
        density = rng.random()
        return [1 if rng.random() < density else 0 for _ in range(Q)]
    for m in mods:
        for x in range(rng.randrange(m), Q, m):
            alive[x] = 0
    return alive


def terms(rng, n, point=None):
    divs = [d for d in range(2, n + 1, 2) if n % d == 0]
    aligned = rng.random()
    out = []
    for _ in range(rng.randint(2, 30)):
        d = rng.choice(divs)
        if point is not None and rng.random() < 0.9:
            a = point % d
        else:
            a = 0 if rng.random() < aligned else rng.randrange(d)
        out.append((d, a, rng.randint(1, 4)))
    return out


def sides(alive, packed, n, items, theta, cap=None):
    """Los dos lados multiplicados por n y por el denominador de theta."""
    scale = theta.denominator
    weight = [0] * n
    for d, a, k in items:
        for x in range(a, n, d):
            weight[x] += k

    def g(k):
        v = max(0, k * scale - theta.numerator)
        return v if cap is None else min(v, cap * scale)

    lhs = sum(g(weight[x]) for x in range(n) if alive[x % Q])
    table = {}
    rhs = 0
    for x in range(n):
        if packed[x % Q]:
            b = gcd(x, n)
            if b not in table:
                table[b] = g(sum(k for d, _, k in items if b % d == 0))
            rhs += table[b]
    return lhs, rhs, table


def repo_compress(core, covered):
    """El bucle de core.saving, copiado tal cual sobre una máscara de bits."""
    U = sum(1 << x for x in range(Q) if covered[x])
    for mask, h in core.masks():
        swaps = U & mask & ~((U >> h) | (U << (Q - h)))
        U ^= swaps | (((swaps << h) | (swaps >> (Q - h))) & ((1 << Q) - 1))
    return [U >> x & 1 for x in range(Q)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=300)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    sys.path.insert(0, ".")
    import core

    assert core.Q == Q and core.CORE == CORE
    rng = random.Random(args.seed)
    positive = equal = 0
    caught = {"reverse": 0, "skip": 0, "cap": 0}
    for case in range(args.cases):
        point = rng.randrange(Q * 1260) if case % 3 == 0 else None
        alive = survivors(rng, point)
        packed = compress(alive, COORDS, ORDER)
        # Independent implementation against the repository's bit loop.
        theirs = repo_compress(core, [1 - s for s in alive])
        if any(theirs[x] == packed[x] for x in range(Q)):
            raise SystemExit("La compresión de core.py difiere de la independiente")
        # Monotonicity used by the prefix pruning.
        more = list(alive)
        m = rng.choice(CORE)
        for x in range(rng.randrange(m), Q, m):
            more[x] = 0
        smaller = compress(more, COORDS, ORDER)
        if any(smaller[x] > packed[x] for x in range(Q)):
            raise SystemExit("La compresión no es monótona")
        extra = rng.choice([1, 1, 2, 3, 5, 7, 4, 9])
        n = Q * extra
        items = terms(rng, n, point)
        total = sum(k for _, _, k in items)
        theta = F(rng.randint(0, 8 * total), 8) * rng.choice([0, F(1, 10), F(1, 3), 1])
        lhs, rhs, table = sides(alive, packed, n, items, theta)
        if lhs > rhs:
            raise SystemExit(f"Falla la comparación de dígitos: {lhs} > {rhs}")
        positive += lhs > 0
        equal += lhs == rhs and lhs > 0
        # Shell form used by bounds.py: uniform on H_b given the valuations.
        u = shells(packed, Q)
        size = {}
        for x in range(n):
            b = gcd(x, n)
            size[b] = size.get(b, 0) + 1
        by_shell = sum(size[b] * u[gcd(b, Q)] * table.get(b, 0) for b in size)
        for b in size:
            if b not in table:
                scale = theta.denominator
                v = sum(k for d, _, k in items if b % d == 0) * scale - theta.numerator
                by_shell += size[b] * u[gcd(b, Q)] * max(0, v)
        if by_shell != rhs:
            raise SystemExit("La forma por capas no coincide con la comprimida")
        # Negative controls.
        back = packed[::-1]
        caught["reverse"] += lhs > sides(alive, back, n, items, theta)[1]
        short = compress(alive, COORDS, ORDER[:-1])
        caught["skip"] += lhs > sides(alive, short, n, items, theta)[1]
        a, b, _ = sides(alive, packed, n, items, F(0), rng.randint(1, 4))
        caught["cap"] += a > b
    print(f"casos {args.cases} con pago positivo {positive} igualdades {equal} fallos 0")
    for name, count in caught.items():
        print(f"control {name}: {count} de {args.cases} fallan")
    if not all(caught.values()):
        raise SystemExit("Un control negativo no detectó nada")
    print("PASS")


if __name__ == "__main__":
    main()
