"""Solapamiento obligatorio de las clases pequeñas en Erdős 273."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm

CORE = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)
Q = lcm(*CORE)


def allowed(m):
    t = m
    for p in (2, 3, 5, 7):
        while t % p == 0:
            t //= p
    return t == 1 and m >= 4 and all((m + 1) % p for p in range(2, isqrt(m + 1) + 1))


EXTRA = tuple(m for m in range(4, 10001, 2) if m not in CORE and allowed(m))
D = lcm(Q, *EXTRA)


@lru_cache(None)
def classes(n, g):
    word = ((1 << n) - 1) // ((1 << g) - 1)
    return tuple(word << j for j in range(g))


def equivalent(a, m, trail):
    for p in (2, 3, 5, 7):
        h = p
        while m % h == 0 and any(b % h == 0 for b in CORE[: len(trail)]):
            used = {u % h for u, b in zip(trail, CORE) if b % h == 0}
            if a % h not in used and any(
                j not in used for j in range(a % (h // p), a % h, h // p)
            ):
                return True
            h *= p
    return False


D *= 10**13


def masks():
    for p, r in [(2, 2), (2, 4), (2, 8), (3, 3), (3, 1), (5, 1), (7, 1), (2, 1)]:
        b = {2: 16, 3: 9, 5: 5, 7: 7}[p]
        h = next(i for i in range(Q) if i % b == r and i % (Q // b) == 0)
        for k in range(p - 1, 0, -1):
            for i in range(k):
                mask = sum(1 << j for j in range(Q) if (j // r) % p == i)
                yield mask, h


def excess(values=None, target=Fraction(159, 1000), penalty=None, leaf_bonus=None):
    """Lower bound on overlap plus savings less a nonincreasing penalty, capped at target."""
    pairs = list(masks())
    shells = []
    for d, t in (values or {}).items():
        if t == 0:
            continue
        m = sum(1 << j for j in range(Q) if gcd(j, Q) == d)
        shells.append((m, t * D // (m.bit_count())))

    def saving(U, p):
        U *= classes(Q, p)[0]
        for mask, h in pairs:
            swaps = U & mask & ~((U >> h) | (U << (Q - h)))
            U ^= swaps | (((swaps << h) | (swaps >> (Q - h))) & ((1 << Q) - 1))
        return sum((U & mask).bit_count() * w for mask, w in shells)

    if len(set(CORE)) != len(CORE) or not all(map(allowed, CORE)):
        raise ValueError("Núcleo no válido")
    periods = [1]
    charges = []
    for i in range(len(CORE) + 1):
        p = periods[i]
        grouped = {}
        for m in CORE[i:] + EXTRA:
            g = gcd(p, m)
            grouped[g] = grouped.get(g, 0) + D // lcm(p, m)
        charges.append(
            [(weight, classes(p, g)) for g, weight in sorted(grouped.items())]
        )
        if i < len(CORE):
            periods.append(lcm(p, CORE[i]))

    best = target * D // 1

    def search(i, U, loss, trail):
        nonlocal best
        p = periods[i]
        bound = loss
        if penalty is not None:
            bound -= penalty(U * classes(Q, p)[0])
        for weight, parts in charges[i]:
            low = p
            for part in parts:
                low = min(low, (U & part).bit_count())
                if not low:
                    break
            bound += weight * low
            if bound >= best:
                return
        if shells and i >= 9:
            bound += saving(U, p)
            if bound >= best:
                return
        if i == len(CORE):
            if leaf_bonus is not None:
                bound += leaf_bonus(U)
            best = min(best, bound)
            return
        n = periods[i + 1]
        m = CORE[i]
        V = U * classes(n, p)[0]
        parts = classes(n, m)[: gcd(m, p)]
        options = sorted(((V & part).bit_count() * (D // n), part) for part in parts)
        for cost, part in options:
            if bound + cost - options[0][0] >= best:
                break
            a = (part & -part).bit_length() - 1
            if equivalent(a, m, trail):
                continue
            search(i + 1, V | part, loss + cost, trail + (a,))

    search(0, 0, 0, ())
    return Fraction(best, D)


if __name__ == "__main__":
    print(excess())
