"""Del escape del prefijo a las familias grandes.

Comprueba las piezas de dozen/middle.md, dozen/hinge.md y cut/README.md §2–3.
Los controles negativos no cobran las clases omitidas o duplican la holgura.

1. La cuenta del primer impacto en cubrimientos pequeños con medida exacta:
   escape del prefijo menos omisiones, cola y exceso de potencias altas no
   supera la masa de las fibras buenas, y sobre una fibra buena la familia
   tiene las propiedades enunciadas.
2. Si alpha_{<=d} <= theta entonces g_c(alpha) <= c (beta - delta)_+ con
   c = 1/(1 - theta - delta).
3. La identidad E[prod_i (1 - h_i/q)] = 1 - alpha del camino aleatorio en
   el árbol q-ádico.
4. Las desigualdades enteras de «Reading the fibres» para todo primo q y
   todo par (t, u), y los parámetros de los perfiles de cut/tail.py.
"""

import argparse
import random
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from audit.toy import crt, distort, divisors, hinge, top, union, val


def greedy_cover(rng, n):
    """Cubrimiento voraz de Z/n con módulos distintos que dividen a n."""
    mods = [m for m in divisors(n) if m > 1]
    for _ in range(200):
        rng.shuffle(mods)
        free = set(range(n))
        out = []
        for m in mods:
            count = {}
            for x in free:
                count[x % m] = count.get(x % m, 0) + 1
            best = max(count.values())
            a = rng.choice([r for r, c in count.items() if c == best])
            out.append((m, a))
            free -= set(range(a, n, m))
            if not free:
                return out
    raise SystemExit("No se encontró un cubrimiento voraz")


def first_hit(rng, stats):
    """Un cubrimiento con módulos distintos, prefijo {2,3} y primos 5 y 7."""
    coords = rng.choice(
        [
            [(2, 2), (3, 1), (5, 2), (7, 1)],
            [(2, 1), (3, 1), (5, 3), (7, 1)],
            [(2, 2), (3, 1), (5, 1), (7, 2)],
            [(2, 1), (3, 2), (5, 2), (7, 1)],
        ]
    )
    primes = [p for p, _ in coords]
    exps = dict(coords)
    n = prod(p**e for p, e in coords)
    classes = greedy_cover(rng, n)
    q0 = 2 ** exps[2] * 3 ** exps[3]
    prefix = union(q0, [c for c in classes if top(c[0], primes) <= 3])
    escape = F(q0 - sum(prefix), q0)
    middle = rng.choice([(5,), (5, 7)])
    limit = rng.choice([n + 1, n // 2, n // 5, 60])
    depth = rng.randint(1, 2)
    mu = [F(1, q0)] * q0
    size = q0
    charges = F(0)
    omitted = F(0)
    good = F(0)
    earlier = list(prefix)
    for q in (5, 7):
        e = exps[q]
        here = [c for c in classes if top(c[0], primes) == q]
        if q in middle:
            kept = [c for c in here if c[0] < limit]
            theta = F(rng.randint(1, 95), 100)
            delta = (1 - theta) * F(rng.randint(1, 95), 100)
            c = 1 / (1 - theta - delta)
        else:
            kept = here
            c = F(2)
        new, alpha = distort(mu, size, q, e, kept, c)
        block = q**e
        if q not in middle:
            # Above the cutoff every class is charged with multiplier two.
            charges += sum(mu[y] * hinge(c, alpha[y]) for y in range(size))
        else:
            # Omitted classes are charged by their full measure.
            lost = union(size * block, [x for x in here if x not in kept])
            omitted += sum(new[w] for w in range(size * block) if lost[w])
            for y in range(size):
                if not mu[y]:
                    continue
                low = [False] * block
                beta = F(0)
                for m, a in kept:
                    v = val(m, q)
                    if (y - a) % (m // q**v):
                        continue
                    if v <= depth:
                        for z in range(a % q**v, block, q**v):
                            low[z] = True
                    else:
                        beta += F(1, q**v)
                small = F(sum(low), block)
                if small <= theta:
                    if hinge(c, alpha[y]) > c * max(F(0), beta - delta):
                        raise SystemExit("Falla la cota del exceso de potencias altas")
                    stats["doble"] += hinge(c, alpha[y]) > c * max(F(0), beta - 2 * delta)
                    charges += mu[y] * c * max(F(0), beta - delta)
                elif not earlier[y]:
                    good += mu[y] * hinge(c, alpha[y])
                    family(rng, q, y, size, kept, classes, primes, depth, theta, stats)
        hit = union(size * block, here)
        earlier = [earlier[w % size] or hit[w] for w in range(size * block)]
        mu, size = new, size * block
    if not all(earlier):
        raise SystemExit("El sistema voraz no cubre")
    if escape - charges - omitted > good:
        raise SystemExit("Falla la cuenta del primer impacto")
    stats["covers"] += 1
    stats["forced"] += escape - charges - omitted > 0
    stats["omisiones"] += escape - charges > good


def family(rng, q, y, size, kept, classes, primes, depth, theta, stats):
    """Propiedades de la familia leída en una fibra buena, por enumeración."""
    active = [(m, a) for m, a in kept if (y - a) % (m // q ** val(m, q)) == 0]
    ones = {}
    for m, a in active:
        if val(m, q) == 1:
            ones.setdefault(a % q, (m, a))
    twos = {}
    for m, a in active:
        if val(m, q) == 2 and a % q not in ones:
            twos.setdefault(a % q, {}).setdefault(a % q**2, (m, a))
    t = len(ones)
    group = {}
    if depth == 1:
        if not t > theta * q:
            raise SystemExit("La fibra buena no da bastantes primeros dígitos")
    else:
        n2 = sum(len(g) for g in twos.values())
        u = max((len(g) for g in twos.values()), default=0)
        # Uncovered leaves of the depth-two tree.
        if (q - t) * (q - u) > q * (q - t) - n2:
            raise SystemExit("Falla (q-t)(q-u) <= q(q-t)-n2")
        if not q * (q - t) - n2 < (1 - theta) * q * q:
            raise SystemExit("La fibra buena no da bastantes hojas cubiertas")
        group = max(twos.values(), key=len, default={})
    chosen = list(ones.values()) + list(group.values())
    # Pairwise disjoint, with a common point after dividing each modulus by q.
    for i, (m, a) in enumerate(chosen):
        for k, b in chosen[i + 1 :]:
            if (a - b) % gcd(m, k) == 0:
                raise SystemExit("Dos clases de la familia se cortan")
    digit = next(iter(group)) % q if group else 0
    point = crt(y, size, digit, q)
    for m, a in chosen:
        if (point - a) % (m // q):
            raise SystemExit("Las clases reducidas no tienen punto común")
    for m, a in classes:
        if top(m, primes) < q and (y - a) % m == 0:
            raise SystemExit("El punto común no evita las clases anteriores")
    stats["families"] += 1


def hinge_bound(rng):
    theta = F(rng.randint(0, 99), 100)
    delta = (1 - theta) * F(rng.randint(1, 99), 100)
    c = 1 / (1 - theta - delta)
    low = theta * F(rng.randint(0, 100), 100)
    beta = F(rng.randint(0, 150), 100)
    alpha = min(F(1), low + beta) * F(rng.randint(50, 100), 100)
    if hinge(c, alpha) > c * max(F(0), beta - delta):
        raise SystemExit("Falla g_c(alpha) <= c (beta - delta)_+")


def path(rng):
    """Camino aleatorio entre hijos no terminales, profundidad d."""
    q = rng.choice([2, 3, 5])
    d = rng.randint(1, 3)
    density = rng.random()
    terminal = set()
    for level in range(1, d + 1):
        for node in product(range(q), repeat=level):
            if rng.random() < density and not any(node[:i] in terminal for i in range(1, level)):
                terminal.add(node)
    covered = sum(
        1 for leaf in product(range(q), repeat=d) if any(leaf[:i] in terminal for i in range(1, d + 1))
    )

    def walk(node, level):
        if level == d:
            return F(1)
        kids = [node + (z,) for z in range(q)]
        h = sum(k in terminal for k in kids)
        if h == q:
            return F(0)
        rest = [k for k in kids if k not in terminal]
        return (1 - F(h, q)) * sum(walk(k, level + 1) for k in rest) / len(rest)

    if walk((), 0) != 1 - F(covered, q**d):
        raise SystemExit("Falla la identidad del camino")


def reading():
    """Las desigualdades enteras de cut/README.md §3 para q < 4000."""
    sieve = bytearray([1]) * 4000
    sieve[0] = sieve[1] = 0
    for p in range(2, 64):
        if sieve[p]:
            sieve[p * p :: p] = bytes(len(sieve[p * p :: p]))
    pairs = 0
    for q in (p for p in range(127, 4000) if sieve[p]):
        cap = min(100 * (q - 124) ** 2, 100 * (q - 126) * (q - 120), 79 * q * q)
        for t in range(q + 1):
            if t <= 126:
                # Here n2 > q(q-t) - cap/100.
                floor = F(100 * q * (q - t) - cap, 100)
                assert floor >= max(120 * (q - 126), 122 * q - 15376)
                assert q < 131 or max(120 * (q - 126), 122 * q - 15376) >= 606
            # Least u with (q-t)(q-u) < cap/100; larger u are admissible too.
            u = 0
            if t < q:
                u = max(0, q - (cap - 1) // (100 * (q - t)))
                while u and 100 * (q - t) * (q - u + 1) < cap:
                    u -= 1
                assert 100 * (q - t) * (q - u) < cap
                assert not u or 100 * (q - t) * (q - u + 1) >= cap
            assert max(t, u) >= 125 or t == q
            assert 100 * (t + u) > 21 * q and t + u >= 127
            for v in range(u, max(u, 127)):
                pairs += 1
                if t <= 126 and v <= 126:
                    a, b = 126 - t, 126 - v
                    assert a + b <= 5 and min(t, v) >= 121 and t + v >= 247 and q < 1134
                    if q >= 131:
                        assert a + b <= 4 and min(t, v) >= 122 and t + v >= 248
    # One-level profiles: more than max(k, q/5) first digits.
    for k, size in ((117, 118), (105, 106)):
        for q in (p for p in range(127, 4000) if sieve[p]):
            least = min(h for h in range(q + 1) if h > max(F(k), F(q, 5)))
            assert least >= size and 5 * least > q
    return pairs


def profiles():
    """Los parámetros de cut/tail.py: umbrales, holguras y multiplicadores."""
    sys.path.insert(0, ".")
    from cut.tail import ROWS, spare, threshold

    sieve = bytearray([1]) * 1300
    sieve[0] = sieve[1] = 0
    for p in range(2, 40):
        if sieve[p]:
            sieve[p * p :: p] = bytes(len(sieve[p * p :: p]))
    checked = 0
    for d, k, r, cutoff, exponent in ROWS:
        bound = 1250 if d == 2 else 700
        for q in (p for p in range(127, bound + 1) if sieve[p]):
            theta = threshold(q, d, k, r)
            if d == 2:
                least = min(F((q - 124) ** 2), F((q - 126) * (q - 120)), F(79 * q * q, 100))
                text = 1 - least / (q * q)
                assert theta == text
            gap = (1 - theta) * spare(q, d)
            mult = 1 / (1 - theta - gap)
            assert 0 < theta < 1 and 0 < gap and theta + gap < 1 and 1 <= mult <= q * q
            checked += 1
        floor = F(1, 5) if d == 1 else F(21, 100)
        for q in range(bound + 1, 5000):
            assert threshold(q, d, k, r) == floor
        for c in ((F(2), F(13, 10)) if d == 1 else (F(127, 100),)):
            assert 1 - 1 / c - floor > 0
    return checked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=300)
    parser.add_argument("--seed", type=int, default=273)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    stats = {"covers": 0, "forced": 0, "families": 0, "omisiones": 0, "doble": 0}
    for _ in range(args.cases):
        first_hit(rng, stats)
    print(f"cubrimientos {stats['covers']} con escape forzado {stats['forced']} familias leídas {stats['families']}")
    print(f"control sin cobrar omisiones: {stats['omisiones']} cubrimientos fallan")
    print(f"control con holgura doble: {stats['doble']} fibras fallan")
    if not stats["omisiones"] or not stats["doble"]:
        raise SystemExit("Un control negativo no detectó nada")
    for _ in range(100 * args.cases):
        hinge_bound(rng)
        path(rng)
    print(f"bisagra y camino: {100 * args.cases} casos cada uno")
    print(f"lectura de fibras: {reading()} pares (t, u) admisibles")
    print(f"perfiles: {profiles()} primos intermedios comprobados")
    print("PASS")


if __name__ == "__main__":
    main()
