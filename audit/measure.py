"""Cambio de medida y comparación escalar en sistemas pequeños.

Comprueba por enumeración exacta las afirmaciones de PROOF.md §2–3 y
SMOOTH.md §1 sobre sistemas aleatorios y sobre cubrimientos auténticos:

* cada etapa conserva las marginales anteriores y acota la densidad;
* la masa cubierta en una fibra es la bisagra g_c(alpha);
* las colas de los dígitos prescritos son las que usa la comparación;
* el pago real fuera del núcleo no supera E[u_{mcd(T,Q)} g(Z(T))];
* en un cubrimiento la cota total es al menos uno.

Los controles negativos alteran una hipótesis y deben producir fallos.
"""

import argparse
import random
from fractions import Fraction as F
from math import prod

from audit.toy import (
    compress,
    crt,
    digits,
    distort,
    distort_split,
    divisors,
    hinge,
    shells,
    states,
    top,
    union,
    val,
)

SHAPES = [
    ([(2, 2), (3, 1), (5, 1), (7, 1)], (2, 3)),
    ([(2, 3), (3, 1), (5, 2)], (2, 3)),
    ([(2, 2), (3, 2), (5, 1), (7, 1)], (2, 3)),
    ([(2, 1), (3, 2), (5, 2)], (2,)),
    ([(2, 2), (3, 1), (5, 1), (7, 2)], (2, 3)),
    ([(2, 1), (3, 1), (5, 3)], (2, 3)),
    ([(2, 2), (3, 3), (5, 1)], (2,)),
]


def random_system(rng, coords, small, mode):
    """Sistemas dispersos, densos con módulos repetidos o densos sin repetir.

    Los densos concentran muchas clases en cada etapa para que la bisagra sea
    positiva. Parte de las direcciones se alinean en cero, donde la
    comparación es más ajustada.
    """
    primes = [p for p, _ in coords]
    exps = dict(coords)
    n = prod(p**e for p, e in coords)
    mods = [m for m in divisors(n) if m > 1]
    if mode == "sparse":
        big = [m for m in mods if top(m, primes) not in small]
        count = rng.randint(3, 14)
        chosen = rng.choices(mods, k=count // 2) + rng.choices(big, k=count - count // 2)
        return [(m, rng.randrange(m)) for m in chosen]
    if mode in ("target", "crowd"):
        return target_system(rng, coords, small, lean=mode == "target")
    out = []
    for m in mods:
        if top(m, primes) in small and rng.random() < 0.35:
            out.append((m, rng.randrange(m)))
    aligned = rng.random()
    for q in primes:
        if q in small:
            continue
        before = prod(p ** exps[p] for p in primes if p < q)
        for d in divisors(before):
            if rng.random() < 0.3:
                continue
            address = 0 if rng.random() < aligned else rng.randrange(d)
            for v in range(1, exps[q] + 1):
                if mode == "distinct":
                    residues = [rng.randrange(q**v)] if rng.random() < 0.8 else []
                else:
                    residues = [r for r in range(q**v) if rng.random() < 0.5 / v]
                out += [(d * q**v, crt(address, d, r, q**v)) for r in residues]
    return out


def target_system(rng, coords, small, lean=True):
    """Sistema adverso: todo apunta a un punto que nunca queda cubierto.

    Cada etapa cubre casi toda su coordenada salvo el dígito del punto, donde
    la medida deformada concentra su masa. Las etapas posteriores exigen ese
    mismo punto en las coordenadas anteriores. En la variante escueta los
    dígitos se reparten sin repetición entre pocos cofactores, de modo que la
    suma alineada casi coincide con la fracción cubierta y el pago real se
    acerca a la cota de la comparación.
    """
    primes = [p for p, _ in coords]
    exps = dict(coords)
    n = prod(p**e for p, e in coords)
    point = rng.randrange(n)
    out = []
    for m in divisors(n):
        if m > 1 and top(m, primes) in small and rng.random() < 0.3:
            a = rng.randrange(m)
            if a != point % m:
                out.append((m, a))
    for q in primes:
        if q in small:
            continue
        before = prod(p ** exps[p] for p in primes if p < q)
        divs = divisors(before)
        if lean:
            chosen = rng.sample(divs, min(rng.randint(1, 3), len(divs)))
            others = [r for r in range(q) if r != point % q]
            if rng.random() < 0.3:
                others.pop(rng.randrange(len(others)))
            for r in others:
                d = rng.choice(chosen)
                out.append((d * q, crt(point % d, d, r, q)))
            for v in range(2, exps[q] + 1):
                if rng.random() < 0.7:
                    d = rng.choice(chosen)
                    low = q ** (v - 1)
                    for r in range(point % low, q**v, low):
                        if r != point % q**v and rng.random() < 0.9:
                            out.append((d * q**v, crt(point % d, d, r, q**v)))
            continue
        for d in divs:
            if rng.random() < 0.15:
                continue
            for v in range(1, exps[q] + 1):
                others = [r for r in range(q**v) if r != point % q**v]
                if v > 1 and rng.random() < 0.7:
                    others = [r for r in others if r % q == point % q]
                out += [
                    (d * q**v, crt(point % d, d, r, q**v))
                    for r in others
                    if rng.random() < 0.8
                ]
    return out


def random_cover(rng, coords):
    """Cubrimiento voraz: residuo que más puntos nuevos cubre en cada paso."""
    n = prod(p**e for p, e in coords)
    mods = [m for m in divisors(n) if m > 1]
    free = set(range(n))
    out = []
    while free:
        m = rng.choice(mods)
        count = {}
        for x in free:
            count[x % m] = count.get(x % m, 0) + 1
        best = max(count.values())
        a = rng.choice([r for r, c in count.items() if c == best])
        out.append((m, a))
        free -= set(range(a, n, m))
    for _ in range(rng.randint(0, 3)):
        m = rng.choice(mods)
        out.append((m, rng.randrange(m)))
    return out


def multiplier(rng, q):
    if rng.random() < 0.15:
        return F(q)
    if rng.random() < 0.1:
        return F(1)
    return F(rng.randint(100, 100 * q), 100)


class Failure(AssertionError):
    pass


STATS = {"stages": 0, "positive": 0, "equal": 0, "tight": F(1)}


def need(ok, text):
    if not ok:
        raise Failure(text)


def run(rng, coords, small, classes, split, control=None, cover=False):
    """Devuelve el número de desigualdades comprobadas en este sistema."""
    primes = [p for p, _ in coords]
    exps = dict(coords)
    q0 = prod(p ** exps[p] for p in small)
    later = [p for p in primes if p not in small]
    # The core may live on a proper divisor qc of the small period, as the
    # period 5040 does for 7-smooth moduli with higher powers.
    sub = {p: rng.randint(0, exps[p]) if rng.random() < 0.4 else exps[p] for p in small}
    qc = prod(p ** sub[p] for p in small)
    core_all = [c for c in classes if top(c[0], primes) in small]
    core = [c for c in core_all if qc % c[0] == 0 and rng.random() < 0.8]
    base = union(qc, core)
    inner = [(p, sub[p]) for p in small if sub[p]]
    order = digits(inner)
    rng.shuffle(order)
    order += rng.sample(order, rng.randint(0, len(order)))
    alive = [0 if b else 1 for b in base]
    packed = compress(alive, inner, order)
    if control == "reverse":
        packed = packed[::-1]
    u = shells(packed, qc)

    mult = {}
    for q in later:
        if split:
            mult[q] = (multiplier(rng, q), multiplier(rng, q))
        else:
            mult[q] = multiplier(rng, q)

    def tail(p):
        if p in small or control == "uniform":
            return lambda j: F(1, p**j)
        if split:
            a, b = mult[p]
            return lambda j: a / p if j == 1 else a * b / p**j
        return lambda j: mult[p] / p**j

    checks = 0
    mu = [F(1, q0)] * q0
    n = q0
    total_bound = F(sum(base), qc)
    for q in later:
        e = exps[q]
        size = q**e
        cls = [c for c in classes if top(c[0], primes) == q]
        if split:
            a, b = mult[q]
            new, al1, al2 = distort_split(mu, n, q, e, cls, a, b)
        else:
            c = mult[q]
            new, al = distort(mu, n, q, e, cls, c)
        # Marginal conservation and total mass.
        for y in range(n):
            need(sum(new[crt(y, n, z, size)] for z in range(size)) == mu[y], "marginal")
        need(sum(new) == 1, "masa total")
        # Tails of prescribed low digits, given the earlier coordinates.
        for y in range(n):
            if not mu[y]:
                continue
            for j in range(1, e + 1):
                mass = {}
                for z in range(size):
                    r = z % q**j
                    mass[r] = mass.get(r, 0) + new[crt(y, n, z, size)]
                if split:
                    cap = a / q if j == 1 else a * b / q**j
                else:
                    cap = c / q**j
                need(max(mass.values()) <= mu[y] * min(F(1), cap), "cola")
                checks += 1
        # Payments outside the core and their conditional formula.
        if split:
            one = union(n * size, [(m, r) for m, r in cls if val(m, q) == 1])
            two = union(n * size, [(m, r) for m, r in cls if val(m, q) >= 2])
            lhs1 = sum(new[w] for w in range(n * size) if one[w] and not base[w % qc])
            lhs2 = sum(new[w] for w in range(n * size) if two[w] and not base[w % qc])
            rhs1 = sum(mu[y] * hinge(a, al1[y]) for y in range(n) if not base[y % qc])
            rhs2 = F(0)
            for y in range(n):
                if base[y % qc] or not mu[y]:
                    continue
                for z0 in range(q):
                    m0 = sum(
                        new[crt(y, n, z0 + q * t, size)] for t in range(size // q)
                    )
                    rhs2 += m0 * hinge(b, al2[y, z0])
            need(lhs1 == rhs1 and lhs2 == rhs2, "pago partido")
            pay = rhs1 + rhs2
        else:
            hit = union(n * size, cls)
            lhs = sum(new[w] for w in range(n * size) if hit[w] and not base[w % qc])
            pay = sum(mu[y] * hinge(c, al[y]) for y in range(n) if not base[y % qc])
            need(lhs == pay, "pago")
            for y in range(n):
                bound = sum(
                    F(1, q ** val(m, q))
                    for m, r in cls
                    if (y - r) % (m // q ** val(m, q)) == 0
                )
                need(al[y] <= bound, "cota de unión")
        checks += 1
        # Scalar comparison with independent valuations.
        before = [(p, exps[p]) for p in primes if p < q]
        scalar = F(0)
        for w, t in states(before, {p: tail(p) for p, _ in before}):
            b0 = prod(p ** min(t[p], sub[p]) for p in small)
            active = [
                val(m, q)
                for m, r in cls
                if all(val(m, p) <= t[p] for p, _ in before)
            ]
            if split:
                x = sum(F(1, q) for v in active if v == 1)
                yv = sum(F(q, q**v) for v in active if v >= 2)
                cost = hinge(a, x) + a / q * hinge(b, yv)
            else:
                cost = hinge(c, sum(F(1, q**v) for v in active))
            if control == "cap":
                cost = min(F(1), cost)
            scalar += w * u[b0] * cost
        need(pay <= scalar, f"comparación en {q}: {pay} > {scalar}")
        checks += 1
        if control is None:
            STATS["stages"] += 1
            STATS["positive"] += pay > 0
            STATS["equal"] += pay == scalar and pay > 0
            if 0 < pay < scalar:
                STATS["tight"] = min(STATS["tight"], (scalar - pay) / scalar)
        total_bound += scalar
        mu, n = new, n * size
    everything = union(n, classes)
    covered = sum(mu[x] for x in range(n) if everything[x])
    extra = union(q0, core_all)
    slack = F(sum(1 for x in range(q0) if extra[x] and not base[x % qc]), q0)
    need(covered <= total_bound + slack, "cota total")
    if cover:
        need(all(everything), "no es un cubrimiento")
        need(total_bound + slack >= 1, "cubrimiento con cota menor que uno")
    return checks + 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=420)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    modes = ("sparse", "dense", "distinct", "crowd", "target", "target")
    rng = random.Random(args.seed)
    checks = 0
    for i in range(args.cases):
        coords, small = SHAPES[i % len(SHAPES)]
        cover = i % 4 == 0
        if cover:
            classes = random_cover(rng, coords)
        else:
            classes = random_system(rng, coords, small, modes[i % 6])
        checks += run(rng, coords, small, classes, split=i % 2 == 1, cover=cover)
    print(f"sistemas {args.cases} desigualdades {checks} fallos 0")
    print(f"comparaciones con pago positivo {STATS['positive']} de {STATS['stages']}")
    print(f"menor holgura relativa positiva {float(STATS['tight']):.6f}")
    print(f"igualdades exactas {STATS['equal']}")
    blind = []
    for control in ("uniform", "reverse", "cap"):
        rng = random.Random(args.seed)
        bad = 0
        for i in range(args.cases):
            coords, small = SHAPES[i % len(SHAPES)]
            classes = random_system(rng, coords, small, modes[1 + i % 5])
            try:
                run(rng, coords, small, classes, split=i % 2 == 1, control=control)
            except Failure:
                bad += 1
        print(f"control {control}: {bad} de {args.cases} sistemas fallan")
        if not bad:
            blind.append(control)
    if blind:
        raise SystemExit(f"Controles negativos sin detectar: {blind}")
    print("PASS")


if __name__ == "__main__":
    main()
