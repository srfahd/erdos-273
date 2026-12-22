"""El método de las filas para el primer dígito, por enumeración.

Modelo pequeño de transport/README.md, branches/README.md §2 y
dozen/rows.md. Las coordenadas de 2, 3 y 5 son uniformes y la etapa es un
primo q con clases de valoración uno y módulos fq, f par. Se fija la fila
x mód 6 o x mód 12, se comprime cada capa del peso dentro de su fila y se
pagan las bisagras con capacidad a/q por término. Se comprueba que

* el pago real ponderado E[W(x) g_a(alpha(x))] no supera la suma, sobre
  etiquetas, del máximo sobre direcciones de la columna acumulada;
* esto vale con pagos distintos en cada fila y con módulos ausentes;
* los precios cumplen v <= 1/m bajo el presupuesto por filas;
* la media con precios 1/m y direcciones nulas es la esperanza escalar.

Los controles negativos omiten la compresión, pagan menos que la bisagra o
ignoran el presupuesto por filas.
"""

import argparse
import random
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from audit.toy import compress, hinge, val

SHAPES = [(3, 2, 0), (2, 2, 1), (3, 1, 1), (4, 2, 0), (2, 3, 0), (3, 2, 1), (4, 1, 1)]


class Model:
    def __init__(self, shape, m):
        e2, e3, e5 = shape
        self.exp = {2: e2, 3: e3, 5: e5}
        self.m = m
        self.q0 = 2**e2 * 3**e3 * 5**e5
        self.coords = [(p, e) for p, e in self.exp.items() if e]
        self.held = {2: val(m, 2), 3: val(m, 3), 5: 0}
        self.free = [(p, j) for p, e in self.coords for j in range(self.held[p], e)]
        self.span = {p: self.exp[p] - self.held[p] for p in (2, 3, 5)}
        self.states = list(product(*[range(self.span[p] + 1) for p in (2, 3, 5)]))
        self.even = [f for f in range(2, self.q0 + 1, 2) if self.q0 % f == 0]

    def state(self, x):
        """Rachas de ceros en los dígitos que la fila deja libres."""
        out = []
        for p in (2, 3, 5):
            y = x % p ** self.exp[p] // p ** self.held[p]
            t = 0
            while t < self.span[p] and y % p == 0:
                y //= p
                t += 1
            out.append(t)
        return tuple(out)

    def prob(self, t):
        pr = F(1)
        for p, k in zip((2, 3, 5), t):
            pr *= F(1, p**k) if k == self.span[p] else F(p - 1, p ** (k + 1))
        return pr

    def split(self, f):
        d = gcd(f, self.m)
        return d, f // d

    def active(self, f, t):
        i = self.split(f)[1]
        return all(val(i, p) <= k for p, k in zip((2, 3, 5), t))


def layers(rng, model, budget=True):
    """Capas Y_i y coeficientes con presupuesto por filas módulo 6."""
    q0 = model.q0
    alive = [1] * q0
    for d in rng.sample([d for d in range(2, q0 + 1) if q0 % d == 0], rng.randint(0, 3)):
        for x in range(rng.randrange(d), q0, d):
            alive[x] = 0
    out = []
    kind = rng.randrange(4)
    if kind == 0:
        out = [(F(1), alive)]
    elif kind == 1:
        for r in range(6):
            lam = F(rng.choice([0, 87, 96, 98, 100]), 100)
            out.append((lam, [alive[x] if x % 6 == r else 0 for x in range(q0)]))
    else:
        parts = rng.randint(2, 4)
        cuts = sorted(rng.sample(range(1, 100), parts - 1)) + [100]
        lam = [F(b - a, 100) for a, b in zip([0] + cuts, cuts)]
        for k in range(parts):
            sub = list(alive)
            if k:
                d = rng.choice([d for d in range(2, q0 + 1) if q0 % d == 0])
                for x in range(rng.randrange(d), q0, d):
                    sub[x] = 0
            out.append((lam[k] if budget else F(1), sub))
    return out


def prices(model, lay, squeeze=True):
    """Pr(T = t) v_{t,r}: masa comprimida de cada fila en cada estado."""
    table = {}
    for lam, y in lay:
        packed = compress(y, model.coords, model.free) if squeeze else y
        for x in range(model.q0):
            if packed[x]:
                key = model.state(x), x % model.m
                table[key] = table.get(key, 0) + lam / model.q0
    return table


def payments(rng, model, listed, q, a, t, mode):
    """Pagos de total g_a(suma) con capacidad a/q, uno por fila si mode=free."""
    live = [f for f in listed if model.active(f, t)]
    total = hinge(a, F(len(live), q))
    if mode == "short":
        total *= F(9, 10)
    cap = a / q

    def fill(order):
        left = total
        pay = {}
        for f in order:
            pay[f] = min(cap, left)
            left -= pay[f]
        assert left == 0 or mode == "short"
        return pay

    if mode == "free":
        return {r: fill(rng.sample(live, len(live))) for r in range(model.m)}
    # The fixed rule: fill coarser address types first, each by increasing index.
    order = sorted(live, key=lambda f: (model.split(f)[0], model.split(f)[1]))
    pay = fill(order)
    return {r: pay for r in range(model.m)}


def bound(rng, model, lay, listed, q, a, mode="fixed", squeeze=True):
    table = prices(model, lay, squeeze)
    column = {f: [F(0)] * model.m for f in listed}
    for t in model.states:
        pay = payments(rng, model, listed, q, a, t, mode)
        for r in range(model.m):
            price = table.get((t, r), 0)
            if price:
                for f, h in pay[r].items():
                    column[f][r] += price * h
    total = F(0)
    for f in listed:
        d = model.split(f)[0]
        total += max(sum(column[f][r] for r in range(b, model.m, d)) for b in range(d))
    return total, table


def real(model, lay, present, q, a):
    """E[W(x) g_a(alpha(x))] con la fracción realmente cubierta."""
    total = F(0)
    for x in range(model.q0):
        w = sum(lam for lam, y in lay if y[x])
        if w:
            digits = {r for f, (addr, r) in present.items() if (x - addr) % f == 0}
            total += w * hinge(a, F(len(digits), q))
    return total / model.q0


def identity(model, listed, q, a):
    """Media por filas con direcciones nulas frente a la esperanza escalar."""
    rows = F(0)
    for t in model.states:
        for r in range(model.m):
            k = sum(1 for f in listed if model.active(f, t) and r % model.split(f)[0] == 0)
            rows += model.prob(t) * hinge(a, F(k, q)) / model.m
    scalar = F(0)
    full = list(product(*[range(model.exp[p] + 1) for p in (2, 3, 5)]))
    for t in full:
        pr = F(1)
        for p, k in zip((2, 3, 5), t):
            pr *= F(1, p**k) if k == model.exp[p] else F(p - 1, p ** (k + 1))
        k = sum(1 for f in listed if all(val(f, p) <= j for p, j in zip((2, 3, 5), t)))
        scalar += pr * hinge(a, F(k, q))
    return rows, scalar


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=400)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    positive = equal = 0
    caught = {"sin comprimir": 0, "pago corto": 0, "sin presupuesto": 0}
    for case in range(args.cases):
        shape = SHAPES[case % len(SHAPES)]
        m = 12 if case % 2 and shape[0] >= 2 else 6
        model = Model(shape, m)
        tight = case % 3 == 2
        listed = [f for f in model.even if rng.random() < 0.9]
        if tight:
            # Nearly extremal: one class of survivors around a point, every
            # term aimed at it and all digits distinct.
            q = next(p for p in (5, 7, 11, 13, 17, 19, 23, 29, 31) if p >= len(listed))
            a = F(rng.randint(100, 100 * q), 100)
            point = rng.randrange(model.q0)
            d0 = rng.choice([d for d in range(1, model.q0 + 1) if model.q0 % d == 0])
            lay = [(F(1), [1 if (x - point) % d0 == 0 else 0 for x in range(model.q0)])]
            digits = rng.sample(range(q), len(listed))
            present = {f: (point % f, r) for f, r in zip(listed, digits)}
            if rng.random() < 0.3 and present:
                del present[rng.choice(listed)]
        else:
            q = rng.choice([5, 7, 11]) if shape[2] == 0 else rng.choice([7, 11, 13])
            a = F(rng.randint(100, 100 * min(q, 4)), 100)
            lay = layers(rng, model)
            point = rng.randrange(model.q0) if case % 3 else None
            turn = rng.randrange(q)
            present = {}
            for f in listed:
                if rng.random() < 0.85:
                    addr = point % f if point is not None and rng.random() < 0.9 else rng.randrange(f)
                    turn += 1
                    present[f] = (addr, turn % q if rng.random() < 0.8 else rng.randrange(q))
        rows = {}
        for lam, y in lay:
            for r in {x % 6 for x in range(model.q0) if y[x]}:
                rows[r] = rows.get(r, 0) + lam
        assert all(v <= 1 for v in rows.values())
        true = real(model, lay, present, q, a)
        for mode in ("fixed", "free"):
            value, table = bound(rng, model, lay, listed, q, a, mode)
            if true > value:
                raise SystemExit(f"Falla la cota por filas ({mode}): {true} > {value}")
        positive += true > 0
        equal += true == value and true > 0
        for (t, r), price in table.items():
            if price > model.prob(t) / m:
                raise SystemExit("Un precio supera 1/m")
        rows_mean, scalar = identity(model, listed, q, a)
        if rows_mean != scalar:
            raise SystemExit("La identidad con la esperanza escalar no se cumple")
        caught["sin comprimir"] += true > bound(rng, model, lay, listed, q, a, squeeze=False)[0]
        caught["pago corto"] += true > bound(rng, model, lay, listed, q, a, "short")[0]
        loose = layers(random.Random(case), model, budget=False)
        table = prices(model, loose)
        caught["sin presupuesto"] += any(
            price > model.prob(t) / m for (t, r), price in table.items()
        )
    print(f"casos {args.cases} con pago positivo {positive} igualdades {equal} fallos 0")
    for name, count in caught.items():
        print(f"control {name}: {count} de {args.cases} fallan")
    if not all(caught.values()):
        raise SystemExit("Un control negativo no detectó nada")
    print("PASS")


if __name__ == "__main__":
    main()
