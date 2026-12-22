"""Independent core search at constant period 5040. Reuses the arithmetic of bounds.py."""

from math import gcd, isqrt, lcm

import bounds

C = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)


def admissible(n):
    return (
        n >= 4
        and n % 2 == 0
        and 5040**16 % n == 0
        and all((n + 1) % j for j in range(2, isqrt(n + 1) + 1))
    )


allmods = [n for n in range(4, 10001, 2) if admissible(n)]
L = 5040
H = 10**14 * lcm(*allmods)


def cols(g):
    return [sum(1 << j for j in range(i, L, g)) for i in range(g)]


groups = {}
for i in range(len(C) + 1):
    w = {}
    for m in allmods:
        if m not in C[:i]:
            g = gcd(m, L)
            w[g] = w.get(g, 0) + H // lcm(m, L)
    groups[i] = [(a, cols(g)) for g, a in sorted(w.items())]
steps = {m: cols(m) for m in C}
mask = (1 << L) - 1
swaps = []
for p, r in [(2, 2), (2, 4), (2, 8), (3, 3), (3, 1), (5, 1), (7, 1), (2, 1)]:
    e = next(k for k in range(1, 10) if L % p**k)
    v = p ** (e - 1)
    up = (L // v) * pow(L // v, -1, v) * r % L
    for k in range(1, p):
        for j in range(k, 0, -1):
            bigger = sum(1 << b for b in range(L) if b // r % p == j)
            swaps.append((bigger, up))


def sortedU(U):
    for higher, rt in swaps:
        a = higher & (U << rt | U >> (L - rt)) & ~U
        U ^= a | ((a >> rt | a << (L - rt)) & mask)
    return U


def canon(m, prior, eligible):
    g = gcd(m, lcm(*C[: len(prior)]))
    for a in eligible:
        ok = True
        for p in (2, 3, 5, 7):
            v = p
            while g % v == 0:
                j = a % v
                seen = {x % v for x, n in zip(prior, C) if n % v == 0}
                if j not in seen and any(
                    k not in seen for k in range(j - v // p, -1, -v // p)
                ):
                    ok = False
                    break
                v *= p
            if not ok:
                break
        if ok:
            yield a


def check(W, t, charge=None, leaf_test=None):
    sh = []
    for b, u in W.items():
        if u:
            m = sum(1 << j for j in range(L) if gcd(j, L) == b)
            sh.append((m, H * u // m.bit_count()))
    nodes = 0

    def search(U, trail, lost):
        nonlocal nodes
        nodes += 1
        i = len(trail)
        left = lim - lost
        if charge is not None:
            left += charge(U)
        for w, g in groups[i]:
            v = L
            for m in g:
                z = (m & U).bit_count()
                if z < v:
                    v = z
                if not v:
                    break
            left -= v * w
            if left <= 0:
                return
        if i >= 9:
            z = sortedU(U)
            left -= sum(w * (z & m).bit_count() for m, w in sh)
            if left <= 0:
                return
        if i == len(C):
            if leaf_test is not None and leaf_test(U, left):
                return
            raise ArithmeticError((trail, left))
        m = C[i]
        costs = [(x & U).bit_count() for x in steps[m][: gcd(m, lcm(*C[:i]))]]
        base = min(costs)
        eligible = [a for a, w in enumerate(costs) if (w - base) * (H // L) < left]
        for a in canon(m, trail, eligible):
            cell = steps[m][a]
            search(U | cell, trail + (a,), lost + (U & cell).bit_count() * (H // L))

    lim = t * H // 1
    search(0, (), 0)
    print("pass", t, nodes, flush=True)
    return t


if __name__ == "__main__":
    bounds.excess = check
    bounds.run(False)
    bounds.run(True)
