"""La forma normal de las búsquedas y la poda de core.py.

1. Órbitas. Las biyecciones que permutan hijos en el árbol p-ádico de cada
   coordenada envían clases a clases del mismo módulo y conservan los
   cubrimientos. Para núcleos pequeños se calculan todas las órbitas de
   colocaciones y se exige que cada una contenga una colocación aceptada por
   la regla: la de core.py (la función real), y transcripciones literales de
   adaptive/replay.cpp, transport/search.cpp y weights/prefix.cpp. Esta
   última usa además permutaciones independientes en cada paridad para los
   primos impares, válidas porque todos los módulos son pares.

2. Poda. Con un núcleo de nueve módulos y periodo 5040 se enumeran todas las
   colocaciones normalizadas sin podar y se compara el mínimo exacto de
   B(U) más el descuento comprimido con el resultado de core.excess.

El control negativo aplica la regla por paridades al grupo sin paridades y
debe dejar órbitas sin representante.
"""

import argparse
import random
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod

from audit.toy import crt, val


def generators(n, parity):
    out = []
    for p in (2, 3, 5, 7):
        for j in range(val(n, p)):
            for r in range(p**j):
                for t in range(p - 1):
                    sides = (0, 1) if parity and p != 2 else (None,)
                    out += [(p, j, r, t, side) for side in sides]
    return out


def act(gen, m, a):
    """Imagen de la clase a (mód m) al trasponer dos hijos contiguos."""
    p, j, r, t, side = gen
    v = val(m, p)
    if v <= j or (side is not None and a % 2 != side):
        return a
    low = a % p**v
    if low % p**j != r:
        return a
    d = low // p**j % p
    if d == t:
        low += p**j
    elif d == t + 1:
        low -= p**j
    else:
        return a
    return crt(a % (m // p**v), m // p**v, low, p**v)


def orbits(mods, parity):
    n = lcm(*mods)
    stride = [prod(mods[:i]) for i in range(len(mods))]
    total = prod(mods)
    parent = list(range(total))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for gen in generators(n, parity):
        tables = [[act(gen, m, a) * s for a in range(m)] for m, s in zip(mods, stride)]
        for idx, place in enumerate(product(*[range(m) for m in reversed(mods)])):
            image = sum(tab[a] for tab, a in zip(tables, reversed(place)))
            x, y = find(idx), find(image)
            if x != y:
                parent[x] = y
    return find, stride


def union_size(mods, place):
    n = lcm(*mods)
    hit = bytearray(n)
    for m, a in zip(mods, place):
        hit[a::m] = b"\x01" * (n // m)
    return sum(hit)


def rule_core(core):
    def ok(mods, depth, a, path):
        core.CORE = tuple(mods)
        return not core.equivalent(a, mods[depth], tuple(path))

    return ok


def rule_replay(mods, depth, a, path):
    """adaptive/replay.cpp, canonical."""
    for p in (2, 3, 5, 7):
        e = p
        while mods[depth] % e == 0:
            used = {path[j] % e for j in range(depth) if mods[j] % e == 0}
            if not used:
                break
            if a % e not in used:
                v = a % (e // p)
                while v in used:
                    v += e // p
                if a % e != v:
                    return False
            e *= p
    return True


def rule_transport(mods, depth, a, path):
    """transport/search.cpp, ok."""
    d = gcd(mods[depth], lcm(1, *mods[:depth]))
    for p in (2, 3, 5, 7):
        h = p
        while d % h == 0:
            mask = {path[k] % h for k in range(depth) if mods[k] % h == 0}
            if a % h not in mask:
                j = a % h - h // p
                while j >= 0:
                    if j not in mask:
                        return False
                    j -= h // p
            h *= p
    return True


def rule_local(mods, depth, a, path):
    """weights/prefix.cpp, localCanonical."""
    period = lcm(1, *mods[:depth])
    for p in (2, 3, 5, 7):
        e = p
        while mods[depth] % e == 0:
            if period % e:
                break
            used = {
                path[j] % e
                for j in range(depth)
                if mods[j] % e == 0 and (p == 2 or path[j] % 2 == a % 2)
            }
            if a % e not in used:
                v = a % (e // p)
                while v in used:
                    v += e // p
                if a % e != v:
                    return False
            e *= p
    return True


def accepted(mods, rule):
    out = []

    def rec(depth, path):
        if depth == len(mods):
            out.append(tuple(path))
            return
        m = mods[depth]
        for a in range(gcd(m, lcm(1, *mods[:depth]))):
            if rule(mods, depth, a, path):
                rec(depth + 1, path + [a])

    rec(0, [])
    return out


CORES = [
    (4, 6, 12, 18),
    (6, 4, 12, 16),
    (4, 16, 12, 6),
    (8, 4, 16, 6),
    (18, 6, 36, 4),
    (6, 18, 54, 4),
    (28, 42, 4, 6),
    (4, 6, 10, 12, 30),
    (10, 30, 6, 4, 12),
    (12, 18, 4, 6, 36),
]


def check_orbits(core, quick):
    rng = random.Random(273)
    rules = [
        ("core.py", rule_core(core), False),
        ("adaptive/replay.cpp", rule_replay, False),
        ("transport/search.cpp", rule_transport, False),
        ("weights/prefix.cpp", rule_local, True),
    ]
    caught = 0
    for mods in CORES[:7] if quick else CORES:
        for parity in (False, True):
            find, stride = orbits(mods, parity)
            index = lambda place: sum(a * s for a, s in zip(place, stride))
            roots = {find(x) for x in range(prod(mods))}
            # The generators must preserve the size of the union.
            sample = [tuple(rng.randrange(m) for m in mods) for _ in range(200)]
            sizes = {}
            for place in sample:
                sizes.setdefault(find(index(place)), set()).add(union_size(mods, place))
            if any(len(v) > 1 for v in sizes.values()):
                raise SystemExit("Una simetría no conserva la unión")
            for name, rule, wants_parity in rules:
                got = {find(index(place)) for place in accepted(mods, rule)}
                missing = len(roots - got)
                if wants_parity and not parity:
                    caught += missing > 0
                    continue
                if missing:
                    raise SystemExit(f"{name}: {missing} órbitas sin representante en {mods}")
                if wants_parity == parity and len(accepted(mods, rule)) != len(roots):
                    raise SystemExit(f"{name}: más de un representante por órbita en {mods}")
            count = len(accepted(mods, rules[3 if parity else 0][1]))
            print(f"{mods} paridad={int(parity)} órbitas {len(roots)} aceptadas {count}")
    print(f"control de la regla por paridades en el grupo simple: {caught} núcleos fallan")
    if not caught:
        raise SystemExit("El control negativo no detectó nada")


def check_pruning(core, quick):
    """Mínimo exacto sobre colocaciones normalizadas frente a core.excess."""
    Q = core.Q
    mods = (4, 6, 10, 12, 16, 18, 28, 30, 36)
    extra = (42, 60, 70, 72, 126)
    rng = random.Random(273)
    core.CORE = mods
    core.EXTRA = extra
    mask = lambda m, a: sum(1 << x for x in range(a, Q, m))
    shells = {}
    for x in range(Q):
        shells[gcd(x, Q)] = shells.get(gcd(x, Q), 0) | 1 << x
    values = {
        d: F(rng.randint(1, 400), 10**4) for d in shells if rng.random() < 0.6
    }
    pairs = list(core.masks())
    classes = {m: [mask(m, a) for a in range(m)] for m in mods}
    groups = {}
    for m in extra:
        g = gcd(Q, m)
        groups.setdefault(g, [F(0), [mask(g, j) for j in range(g)]])
        groups[g][0] += F(1, lcm(Q, m))
    best = None
    leaves = 0
    todo = accepted(mods, rule_core(core))
    if quick:
        todo = rng.sample(todo, 20000)
    for place in todo:
        U = 0
        for m, a in zip(mods, place):
            U |= classes[m][a]
        value = sum(F(1, m) for m in mods) - F(U.bit_count(), Q)
        for weight, parts in groups.values():
            value += weight * min((U & part).bit_count() for part in parts)
        C = U
        for part, h in pairs:
            swaps = C & part & ~((C >> h) | (C << (Q - h)))
            C ^= swaps | (((swaps << h) | (swaps >> (Q - h))) & ((1 << Q) - 1))
        value += sum(t * F((C & shells[d]).bit_count(), shells[d].bit_count()) for d, t in values.items())
        leaves += 1
        if best is None or value < best:
            best = value
    found = core.excess(values, target=F(10))
    print(f"hojas {leaves} mínimo exacto {float(best):.12f} búsqueda {float(found):.12f}")
    if quick:
        if found > best:
            raise SystemExit("core.excess supera el mínimo de una muestra de hojas")
    elif not 0 <= best - found < F(1, 10**9):
        raise SystemExit("core.excess no coincide con el mínimo exacto")
    low = core.excess(values, target=found - F(1, 1000))
    if low != found - F(1, 1000):
        raise SystemExit("core.excess no respeta el umbral inicial")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    sys.path.insert(0, ".")
    import core

    saved = core.CORE, core.EXTRA
    check_orbits(core, args.quick)
    check_pruning(core, args.quick)
    core.CORE, core.EXTRA = saved
    print("PASS")


if __name__ == "__main__":
    main()
