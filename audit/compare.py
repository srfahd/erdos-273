"""La comparación con sucesos anidados de PROOF.md §3 y SMOOTH.md §1.

Lema. Si Y = b + sum_i c_i 1_{E_i} con c_i >= 0 y Pr(E_i) <= a_i, entonces
E[Y_+] <= E[(b + sum_i c_i 1_{V <= a_i})_+] con V uniforme en [0, 1].

Se comprueba con leyes conjuntas arbitrarias sobre espacios finitos, con
aritmética exacta, junto con la versión de dos bloques del dígito partido.
El control negativo admite coeficientes negativos y debe fallar.
"""

import argparse
import random
from fractions import Fraction as F
from itertools import product


def positive(x):
    return x if x > 0 else F(0)


def nested(b, terms):
    """E[(b + sum c_i 1_{V<=a_i})_+] exacto, con terms = [(c_i, a_i)]."""
    cuts = sorted({F(0), F(1)} | {a for _, a in terms})
    total = F(0)
    for lo, hi in zip(cuts, cuts[1:]):
        total += (hi - lo) * positive(b + sum(c for c, a in terms if a >= hi))
    return total


def law(rng, n):
    w = [rng.randint(0, 9) for _ in range(n)]
    if not sum(w):
        w[0] = 1
    return [F(x, sum(w)) for x in w]


def one_block(rng, signed=False):
    n = rng.randint(2, 9)
    mu = law(rng, n)
    k = rng.randint(1, 6)
    b = F(rng.randint(-30, 5), 10)
    events = []
    terms = []
    chain = rng.random() < 0.3
    for i in range(k):
        if chain:
            event = set(range(rng.randint(0, n)))
        else:
            event = {x for x in range(n) if rng.random() < 0.5}
        pr = sum(mu[x] for x in event)
        a = pr if rng.random() < 0.6 else min(F(1), pr + F(rng.randint(0, 30), 100))
        c = F(rng.randint(-20 if signed else 0, 30), 10)
        events.append(event)
        terms.append((c, a))
    lhs = sum(
        mu[x] * positive(b + sum(c for (c, _), e in zip(terms, events) if x in e))
        for x in range(n)
    )
    rhs = nested(b, terms)
    return lhs, rhs, chain and all(sum(mu[x] for x in e) == a for e, (_, a) in zip(events, terms))


def two_blocks(rng):
    """Primer dígito con densidad <= a y bloque posterior con densidad <= b.

    Un requisito de j >= 2 dígitos pasa a ser {V1 <= a/p} ∩ {V2 <= b/p^(j-1)}
    con V1 y V2 independientes; uno de un dígito, {V1 <= a/p}.
    """
    p = rng.choice([2, 3, 5])
    depth = rng.randint(1, 2)
    rest = p**depth
    a = F(rng.randint(100, 100 * p), 100)
    bm = F(rng.randint(100, 100 * p), 100)

    def bounded(size, cap):
        # Random law on `size` points with every mass at most cap/size.
        while True:
            w = [F(rng.randint(0, 100)) for _ in range(size)]
            if not sum(w):
                continue
            w = [x / sum(w) for x in w]
            top = max(w)
            lam = min(F(1), (cap - 1) / (size * top - 1)) if size * top > 1 else F(1)
            return [lam * x + (1 - lam) / size for x in w]

    first = bounded(p, a)
    second = [bounded(rest, bm) for _ in range(p)]
    assert all(x <= a / p for x in first)
    assert all(x <= bm / rest for row in second for x in row)
    b0 = F(rng.randint(-30, 0), 10)
    reqs = []
    for _ in range(rng.randint(1, 7)):
        j = rng.randint(1, depth + 1)
        c = F(rng.randint(0, 30), 10)
        reqs.append((c, j, rng.randrange(p), rng.randrange(p ** (j - 1))))
    lhs = F(0)
    for z0, t in product(range(p), range(rest)):
        y = b0
        for c, j, r0, r1 in reqs:
            if z0 == r0 and t % p ** (j - 1) == r1:
                y += c
        lhs += first[z0] * second[z0][t] * positive(y)
    # Independent V1 and V2: integrate exactly over the product of intervals.
    one = min(F(1), a / p)
    rhs = (1 - one) * positive(b0)
    inner = [(c, min(F(1), bm / p ** (j - 1))) for c, j, _, _ in reqs if j >= 2]
    base = b0 + sum(c for c, j, _, _ in reqs if j == 1)
    rhs += one * nested(base, inner)
    return lhs, rhs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    equal = 0
    for _ in range(args.cases):
        lhs, rhs, tight = one_block(rng)
        if lhs > rhs:
            raise SystemExit(f"Falla la comparación anidada: {lhs} > {rhs}")
        if tight and lhs != rhs:
            raise SystemExit("La cota no se alcanza con sucesos anidados exactos")
        equal += lhs == rhs and lhs > 0
    print(f"un bloque: {args.cases} casos, {equal} igualdades con valor positivo")
    equal = 0
    for _ in range(args.cases):
        lhs, rhs = two_blocks(rng)
        if lhs > rhs:
            raise SystemExit(f"Falla la comparación de dos bloques: {lhs} > {rhs}")
        equal += lhs == rhs and lhs > 0
    print(f"dos bloques: {args.cases} casos, {equal} igualdades con valor positivo")
    bad = sum(lhs > rhs for lhs, rhs, _ in (one_block(rng, True) for _ in range(args.cases)))
    print(f"control con coeficientes negativos: {bad} de {args.cases} fallan")
    if not bad:
        raise SystemExit("El control negativo no detectó nada")
    print("PASS")


if __name__ == "__main__":
    main()
