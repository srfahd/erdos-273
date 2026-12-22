"""Comprobaciones aritméticas sueltas con un cálculo independiente.

* La suma de 1/m sobre los módulos admisibles 7-lisos queda por debajo de
  1,066208, con otro corte (10^24) y primalidad por Miller–Rabin determinista.
* Las identidades de momentos de PROOF.md §4, las cotas cúbicas de la bisagra
  y la cota tau(n) <= 4 n^(1/3) de SMOOTH.md §2.
* Las 29 parejas (q, D) de checks/weights-local.txt: recuentos, mcm y las
  desigualdades de weights/README.md §4 y cut/README.md §3.
* Los dieciocho cofactores del ejemplo final de SMOOTH.md y las cotas de
  desbordamiento citadas en los textos.

No se repite aquí la enumeración completa de los 45 242 periodos candidatos.
"""

from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
LIMIT = 3317044064679887385961981


def is_prime(n):
    """Miller–Rabin con trece bases: una demostración por debajo de LIMIT."""
    assert n < LIMIT
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def smooth_sum():
    bound = 10**24
    values = [1]
    for p in (2, 3, 5, 7):
        out = []
        for v in values:
            while v <= bound:
                out.append(v)
                v *= p
        values = out
    even = [m for m in values if m % 2 == 0]
    scale = lcm(*even)
    everything = sum(scale // m for m in even)
    admissible = sum(scale // m for m in even if m >= 4 and is_prime(m + 1))
    lower = F(admissible, scale)
    # All even 7-smooth numbers have reciprocal sum 35/16.
    upper = lower + F(35, 16) - F(everything, scale)
    assert lower <= upper < F(1066208, 10**6)
    count = sum(1 for m in even if m >= 4 and is_prime(m + 1))
    print(f"módulos 7-lisos admisibles hasta 10^24: {count}")
    print(f"suma de inversos entre {float(lower):.12f} y {float(upper):.12f} < 1.066208")


def moments():
    # E[T_2^3] = 13 and E[(T_p + 1)^3] = 1 + c (7p^2 - 2p + 1)/(p - 1)^3.
    cube = sum(F(j**3 - (j - 1) ** 3, 2**j) for j in range(1, 400))
    assert 0 < 13 - cube < F(1, 10**100)
    for p in (3, 5, 7, 11, 13, 17, 19):
        series = sum(F((j + 1) ** 3 - j**3, p**j) for j in range(1, 300))
        closed = F(7 * p * p - 2 * p + 1, (p - 1) ** 3)
        assert 0 < closed - series < F(1, 10**100)
    # (3z - 2)_+ <= z^3 and (2z - 1)_+ <= (32/27) z^3, with contact points.
    for k in range(0, 4001):
        z = F(k, 400)
        assert max(0, 3 * z - 2) <= z**3 and max(0, 2 * z - 1) <= F(32, 27) * z**3
    assert 3 * 1 - 2 == 1**3 and 2 * F(3, 4) - 1 == F(32, 27) * F(3, 4) ** 3
    # The far tail of PROOF.md §4: odd q >= 10001 against the integral.
    head = sum(F(1, (q - 1) ** 3) for q in range(10001, 200001, 2))
    assert head + F(1, 16 * 99999**2) < F(1, 16 * 4999**2)
    print("momentos y cotas cúbicas: correctos")


def divisor_bound():
    n = 2 * 10**6
    tau = [0] * (n + 1)
    for a in range(1, n + 1):
        for b in range(a, n + 1, a):
            tau[b] += 1
    assert all(tau[k] ** 3 <= 64 * k for k in range(1, n + 1))
    # Prime by prime: the product of the local maxima of (e+1)/p^(e/3).
    best = F(1)
    for p in (2, 3, 5, 7):
        e = max(range(1, 40), key=lambda e: F((e + 1) ** 3, p**e))
        assert e == {2: 3, 3: 2, 5: 1, 7: 1}[p]
        best *= F((e + 1) ** 3, p**e)
    assert all((e + 1) ** 3 <= p**e for p in (11, 13) for e in range(1, 40))
    assert best < 64 and 64 * 4 * 10**11 < 30000**3
    print("tau(n) <= 4 n^(1/3): comprobado hasta 2·10^6 y primo a primo")


def local_pairs():
    text = Path("checks/weights-local.txt").read_text().splitlines()
    pairs = [tuple(int(t.split("=")[1]) for t in s.split()) for s in text[:-1]]
    assert len(pairs) == 29

    def even_divisors(d):
        out = [1]
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            k = 1
            grown = list(out)
            while d % (p * k) == 0:
                k *= p
                grown += [f * k for f in out]
            out = grown
        assert len(set(out)) == len(out) and lcm(*out) == d
        return [f for f in out if f % 2 == 0]

    def count(q, d, power=1):
        return [f for f in even_divisors(d) if is_prime(1 + q**power * f)]

    largest = 0
    for q, d, x, y, common in pairs:
        need = max(106, q // 10 + 1)
        first = count(q, d)
        second = count(q, d, 2)
        assert (len(first), len(second)) == (x, y) and max(x, y) >= need
        assert lcm(*first) == common == d
        assert y < need and d // 2 >= 4 * 10**6
        factors = [p for p in range(2, 100) if d % p == 0 and is_prime(p)]
        assert max(factors) <= 19 and all(d % (p * p) for p in factors if p > 7)
        for p in factors:
            if p > 2:
                assert len(count(q, d // p)) < 2 * need - x
        if d % 4 == 0:
            assert len(count(q, d // 4)) < 2 * need - x
        largest = max(largest, x)
    assert largest == 118
    assert [(q, d) for q, d, x, y, c in pairs if x >= 118] == [(541, 14414400)]
    assert F(157 * 162 * 170 * 174, 10**8) < 8 and 29 * F(8, 4 * 10**6) == F(58, 10**6)
    assert F(157 * 162, 10**4 * 14414400) < F(176448552, 10**15)
    print("las 29 parejas de periodo pequeño: recuentos y desigualdades correctos")


def details():
    cof = (2, 6, 8, 18, 30, 32, 36, 42, 56, 60, 80, 90, 120, 128, 162, 192, 210, 216)
    assert len(set(cof)) == 18 and all(is_prime(11 * d + 1) for d in cof)
    assert 2 * max(0, 1 - 2 + 2 * F(9, 11)) == F(14, 11)
    # Overflow bounds quoted in SMOOTH.md, dozen, weights and cut.
    assert (5300 + 268) * 268 * 3 * 10**12 < 45 * 10**17 < 2**63
    assert (10900 + 268) * 268 * 3 * 10**12 < 9 * 10**18 < 2**63
    assert 113**3 == 1442897 <= 10**8 < 113**4
    assert (11300 + 268) * 268 * 30000 * 113**3 < 2**63
    assert 113 * 109 * 4 * 10**11 + 1 < 2**53
    assert 29 + (4 * 10**11).bit_length() - 1 + 1 < 70
    assert 10**4 * 166 * 30000 * 10**8 < 2**63
    print("ejemplo de SMOOTH.md y cotas de desbordamiento: correctos")


def main():
    smooth_sum()
    moments()
    divisor_bound()
    local_pairs()
    details()
    print("PASS")


if __name__ == "__main__":
    main()
