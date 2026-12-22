"""Modelo pequeño y exacto de las medidas de PROOF.md §2 y SMOOTH.md §1.

No importa nada del resto del repositorio. Todo se calcula con fracciones
sobre grupos cíclicos pequeños, donde la verdad se obtiene por enumeración.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def val(m, p):
    k = 0
    while m % p == 0:
        m //= p
        k += 1
    return k


def top(m, primes):
    """Mayor primo de la lista que divide a m."""
    return max(p for p in primes if m % p == 0)


def crt(y, n, z, m):
    """El único w módulo nm con w≡y (mód n) y w≡z (mód m)."""
    return (y + n * ((z - y) * pow(n, -1, m) % m)) % (n * m)


def hinge(c, z):
    return max(F(0), 1 - c + c * z)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def union(n, classes):
    """Indicador módulo n de la unión de las clases (m, a), con m | n."""
    hit = [False] * n
    for m, a in classes:
        for x in range(a % m, n, m):
            hit[x] = True
    return hit


def distort(prev, n, q, e, classes, c):
    """Una etapa de PROOF.md §2 sobre la coordenada q^e.

    prev es la medida sobre Z/n. Las clases (m, a) tienen mayor primo q.
    Devuelve la medida sobre Z/(n q^e) y la fracción cubierta de cada fibra.
    """
    size = q**e
    new = [F(0)] * (n * size)
    alpha = []
    for y in range(n):
        hit = [False] * size
        for m, a in classes:
            step = q ** val(m, q)
            if (y - a) % (m // step) == 0:
                for z in range(a % step, size, step):
                    hit[z] = True
        k = sum(hit)
        al = F(k, size)
        alpha.append(al)
        out = min(F(1), c * (1 - al))
        for z in range(size):
            w = crt(y, n, z, size)
            if hit[z]:
                new[w] = prev[y] * (1 - out) / k
            else:
                new[w] = prev[y] * out / (size - k)
    return new, alpha


def distort_split(prev, n, q, e, classes, a, b):
    """Las dos subetapas de SMOOTH.md §1 sobre la coordenada q^e.

    Devuelve la medida, la fracción alpha1(y) de primeros dígitos cubiertos
    por valoración uno y alpha2(y, z0) del bloque restante por valoración
    mayor.
    """
    size = q**e
    rest = size // q
    new = [F(0)] * (n * size)
    alpha1 = []
    alpha2 = {}
    for y in range(n):
        active = [
            (val(m, q), r % q ** val(m, q))
            for m, r in classes
            if (y - r) % (m // q ** val(m, q)) == 0
        ]
        hit1 = [False] * q
        for v, r in active:
            if v == 1:
                hit1[r] = True
        k1 = sum(hit1)
        al1 = F(k1, q)
        alpha1.append(al1)
        out1 = min(F(1), a * (1 - al1))
        for z0 in range(q):
            mass0 = prev[y] * ((1 - out1) / k1 if hit1[z0] else out1 / (q - k1))
            hit2 = [False] * rest
            for v, r in active:
                if v >= 2 and r % q == z0:
                    step = q ** (v - 1)
                    for t in range((r // q) % step, rest, step):
                        hit2[t] = True
            k2 = sum(hit2)
            al2 = F(k2, rest)
            alpha2[y, z0] = al2
            out2 = min(F(1), b * (1 - al2))
            for t in range(rest):
                w = crt(y, n, z0 + q * t, size)
                if hit2[t]:
                    new[w] = mass0 * (1 - out2) / k2
                else:
                    new[w] = mass0 * out2 / (rest - k2)
    return new, alpha1, alpha2


def digits(coords):
    """Lista de dígitos (p, j) de un grupo con coordenadas [(p, e), ...]."""
    return [(p, j) for p, e in coords for j in range(e)]


def digit(x, p, j):
    return x // p**j % p


def compress(s, coords, order):
    """Compresión de PROOF.md §3: en cada dígito los unos van primero.

    s es una lista 0/1 módulo el producto de las coordenadas. order es una
    lista de dígitos (p, j). Se fijan los demás dígitos y los k supervivientes
    de cada recta pasan a los valores 0, ..., k-1 del dígito.
    """
    n = prod(p**e for p, e in coords)
    s = list(s)
    for p, j in order:
        e = dict(coords)[p]
        # x -> x + shift incrementa el dígito j de p y no toca los demás.
        shift = crt(0, n // p**e, p**j, p**e)
        done = [False] * n
        for x in range(n):
            if done[x] or digit(x % p**e, p, j) != 0:
                continue
            line = [(x + t * shift) % n for t in range(p)]
            k = sum(s[w] for w in line)
            for t, w in enumerate(line):
                s[w] = 1 if t < k else 0
                done[w] = True
    return s


def shells(s, n):
    """Fracción superviviente u_b en cada capa H_b = {x : mcd(x, n) = b}."""
    size = {}
    alive = {}
    for x in range(n):
        b = gcd(x, n)
        size[b] = size.get(b, 0) + 1
        alive[b] = alive.get(b, 0) + s[x]
    return {b: F(alive[b], size[b]) for b in size}


def states(coords, tails):
    """Ley conjunta de las valoraciones independientes T_p, truncadas en e_p.

    tails[p](j) = Pr(T_p >= j) para 1 <= j <= e_p. Produce pares
    (probabilidad, {p: T_p}).
    """
    laws = []
    for p, e in coords:
        t = [F(1)] + [tails[p](j) for j in range(1, e + 1)] + [F(0)]
        laws.append([(t[j] - t[j + 1], j) for j in range(e + 1)])
    for combo in product(*laws):
        w = prod(pr for pr, _ in combo)
        if w:
            yield w, {p: j for (p, _), (_, j) in zip(coords, combo)}
