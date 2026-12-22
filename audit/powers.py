"""El precio de las potencias superiores de weights/README.md §2.

Modelo pequeño: coordenadas uniformes de 2, 3 y 5, un primer dígito de q con
densidad a lo sumo a (ley arbitraria, dependiente del punto) y clases de
valoración e >= 2 con módulos f q^e. Cada par (f, e) tiene su propia
dirección. Se comprueba que el pago real ponderado

    E[W(x) g_b(alpha_2(x, primer dígito))]

no supera (a/q) por la suma, sobre cofactores f, del máximo sobre direcciones
de la columna acumulada de pagos, cuando en cada estado y fila se paga
g_b(suma de K_f) con capacidad b K_f por cofactor, K_f = sum_e q^(1-e).

Los controles negativos quitan el factor a del primer dígito o pagan menos.
"""

import argparse
import random
from fractions import Fraction as F

from audit.rows import SHAPES, Model, layers, prices
from audit.toy import hinge


def law(rng, q, a, favourite):
    """Ley del primer dígito con masas <= a/q, cargada en el dígito favorito."""
    cap = a / q
    mass = [F(0)] * q
    left = F(1)
    order = [favourite] + rng.sample([z for z in range(q) if z != favourite], q - 1)
    for z in order:
        mass[z] = min(cap, left)
        left -= mass[z]
    assert left == 0 and max(mass) <= cap
    return mass


def case(rng, index, caught):
    shape = SHAPES[index % len(SHAPES)]
    m = 12 if index % 2 and shape[0] >= 2 else 6
    model = Model(shape, m)
    q = rng.choice([7, 11]) if shape[2] else rng.choice([5, 7])
    top = 3
    a = F(rng.randint(100, 100 * min(q, 4)), 100)
    b = F(rng.randint(100, 100 * min(q, 4)), 100)
    tight = index % 3 == 2
    point = rng.randrange(model.q0)
    target = rng.randrange(q)
    block = q ** (top - 1)
    present = []
    if tight:
        # Nearly extremal: one class of survivors around a point, every
        # class aimed at it through the same first digit, and pairwise
        # disjoint cylinders in the later digits.
        d0 = rng.choice([d for d in range(1, model.q0 + 1) if model.q0 % d == 0])
        lay = [(F(1), [1 if (x - point) % d0 == 0 else 0 for x in range(model.q0)])]
        free = rng.sample(range(q), q)
        leaves = []
        listed = {}
        pairs = [(f, e) for f in model.even for e in range(2, top + 1)]
        for f, e in rng.sample(pairs, len(pairs)):
            if e == 2 and free:
                high = free.pop()
            elif e == 3 and (leaves or free):
                if not leaves:
                    c = free.pop()
                    leaves = [c + q * k for k in range(q)]
                high = leaves.pop()
            else:
                continue
            listed.setdefault(f, []).append(e)
            present.append((f, e, point % f, target, high))
    else:
        lay = layers(rng, model)
        listed = {f: [e for e in range(2, top + 1) if rng.random() < 0.85] for f in model.even}
        listed = {f: es for f, es in listed.items() if es and rng.random() < 0.9}
        turn = rng.randrange(block)
        for f, es in listed.items():
            for e in es:
                if rng.random() < 0.85:
                    aimed = rng.random() < 0.7
                    addr = point % f if aimed else rng.randrange(f)
                    turn += 1 if e == top else q ** (top - e)
                    first = target if aimed else rng.randrange(q)
                    present.append((f, e, addr, first, turn % q ** (e - 1)))
    weight = {f: sum(F(q, q**e) for e in es) for f, es in listed.items()}
    laws = {}
    real = F(0)
    for x in range(model.q0):
        w = sum(lam for lam, y in lay if y[x])
        if not w:
            continue
        key = x % 6 if not tight else 0
        if key not in laws:
            laws[key] = law(rng, q, a, target if tight or rng.random() < 0.7 else rng.randrange(q))
        for z0 in range(q):
            if not laws[key][z0]:
                continue
            hit = set()
            for f, e, addr, first, high in present:
                if first == z0 and (x - addr) % f == 0:
                    hit.update(range(high, block, q ** (e - 1)))
            real += w * laws[key][z0] * hinge(b, F(len(hit), block))
    real /= model.q0
    table = prices(model, lay)

    def bound(short=False):
        column = {f: [F(0)] * model.m for f in listed}
        for t in model.states:
            live = [f for f in listed if model.active(f, t)]
            total = hinge(b, sum(weight[f] for f in live))
            if short:
                total *= F(9, 10)
            for r in range(model.m):
                price = table.get((t, r), 0)
                if not price:
                    continue
                left = total
                for f in rng.sample(live, len(live)):
                    pay = min(b * weight[f], left)
                    left -= pay
                    column[f][r] += price * pay
                assert left == 0 or short
        out = F(0)
        for f in listed:
            d = model.split(f)[0]
            out += max(sum(column[f][r] for r in range(b0, model.m, d)) for b0 in range(d))
        return out

    value = a / q * bound()
    if real > value:
        raise SystemExit(f"Falla el precio de las potencias: {real} > {value}")
    caught["sin factor a"] += real > value / a
    caught["pago corto"] += real > a / q * bound(short=True)
    return real > 0, real == value and real > 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=300)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    caught = {"sin factor a": 0, "pago corto": 0}
    positive = equal = 0
    for index in range(args.cases):
        p, e = case(rng, index, caught)
        positive += p
        equal += e
    print(f"casos {args.cases} con pago positivo {positive} igualdades {equal} fallos 0")
    for name, count in caught.items():
        print(f"control {name}: {count} de {args.cases} fallan")
    if not all(caught.values()):
        raise SystemExit("Un control negativo no detectó nada")
    print("PASS")


if __name__ == "__main__":
    main()
