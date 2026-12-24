"""Constructive verification over the odd slot x=5 modulo 6."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

fixed = ((4, 0), (6, 1), (12, 3), (16, 3), (18, 5), (36, 17), (72, 9))


def cylinder(p, d, left):
    k = p**d * left
    assert k.denominator == 1 and k >= 0 and k < p**d
    value = 0
    for _ in range(d):
        k, v = divmod(int(k), p)
        value = value * p + v
    return value, p**d


def pack5(moduli):
    groups = {}
    for m in moduli:
        n = m
        i, j = 0, 0
        while n % 2 == 0:
            i += 1
            n //= 2
        while n % 3 == 0:
            j += 1
            n //= 3
        assert n == 1 and i >= 1
        d, e = i - 1, max(j - 1, 0)
        if e == 0:
            # 5+6k == 7 mod 8 gives k == 3 mod4.
            name, x, y = "A", F(3, 4), F()
        elif i <= 2:
            # 5+6k == 2 mod9 gives k == 1 mod3. k even selects 1 mod4.
            name, x, y = "B", F(), F(1, 3)
        elif e == 1:
            # 5+6k == 11 mod16 gives k == 1 mod8. Y1 uses k == 2 mod3.
            assert d >= 4
            name, x, y = "C1", F(1, 2), F(2, 3)
        elif e == 2:
            assert d >= 3
            name, x, y = "C2", F(), F(5, 9)
        else:
            name, x, y = (
                f"C3-{e}-{d==2}",
                F(1, 4),
                F(2, 3) - F(3 if d == 2 else 2, 3**e),
            )
        groups.setdefault(name, []).append((e, d, x, y, m))
    out = []
    for name, data in groups.items():
        shift = F()
        for e, d, x, y, m in sorted(data, key=lambda v: v[0] if name == "B" else v[1]):
            if name == "B":
                y += shift
                shift += F(1, 3**e)
            else:
                x += shift
                shift += F(1, 2**d)
            a, h = cylinder(2, d, x)
            b, j = cylinder(3, e, y)
            k = a + h * ((b - a) * pow(h, -1, j) % j)
            out.append((m, (5 + 6 * k) % m, name[0]))
    return out


def inside(m, r):
    n = gcd(m, 144)
    return F(
        sum(
            all(x % a != b for a, b in fixed) and x % 6 == 5
            for x in range(r % n, 144, n)
        ),
        lcm(m, 144),
    )


def check5(moduli):
    out = pack5(moduli)
    gain = F()
    for m, r, t in out:
        value = inside(m, r)
        ideal = (
            F(2, 3) * F(gcd(m, 6), 6 * m)
            if t == "A"
            else F(7, 8 * m) if m % 4 else F(1, m)
        )
        assert value == ideal, (m, r, value, ideal)
        gain += value
    for (m, r, t), (n, s, u) in combinations(out, 2):
        g = gcd(m, n)
        if (s - r) % g:
            continue
        x = r + m * (((s - r) // g) * pow(m // g, -1, n // g) % (n // g))
        v = inside(lcm(m, n), x)
        assert not v or {t, u} == {"A", "B"} and (m % 4 or n % 4)
        gain -= v
    a = sum(F(gcd(m, 6), m) for m, r, t in out if t == "A")
    b = sum(F(6, m) for m, r, t in out if m % 4)
    d = sum(F(12, m) for m, r, t in out if t == "B" and m % 4 == 0)
    c = sum(F(6, m) for m, r, t in out if t == "C")
    assert gain == (F(2, 3) * a + (F(7, 8) - a) * b + d / 2 + c) / 6
    print(len(out), gain)


if __name__ == "__main__":
    from math import isqrt

    moduli = [
        2**i * 3**j
        for i in range(1, 21)
        for j in range(14)
        if 72 < 2**i * 3**j <= 10**6 and 2**i * 3 ** j not in (144, 216, 288)
    ]
    check5(moduli)
    check5([m for m in moduli if all((m + 1) % q for q in range(2, isqrt(m + 1) + 1))])
