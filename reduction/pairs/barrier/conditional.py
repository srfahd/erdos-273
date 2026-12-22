"""A local test of exact conditional divisor counts in the unrestricted Jensen bound.
Each output interval is conditional and excludes the common multiplier 20/(13*101)
and both the smooth point mass and the divisibility probability.
"""

from collections import defaultdict
from fractions import Fraction as F
from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


ps = [p for p in range(11, 101) if prime(p)]
caps = dict(zip(ps, [F(i, 100) for i in [148, 149, 152, 147, 161, 159, 157, 160]]))


def valuations(v):
    vals = {}
    for p in ps:
        vals[p] = 0
        while v % p == 0:
            v //= p
            vals[p] += 1
    assert v == 1
    return vals


def local(p, i, j):
    def tail(u):
        if not u:
            return F(1)
        return (F(1) if i else caps.get(p, F(20, 13))) / p**u

    return tail(j) - tail(j + 1)


def law(v, old, N=38):
    # Aggregate the product at values up to 35, keeping its reciprocal moment separately.
    vals = valuations(v)
    small = {1: F(1)}
    rec_lo = rec_hi = F(1)
    for p, i in vals.items():
        pmf = defaultdict(F)
        for j in range(N):
            pmf[2 ** (j + i) if old else j + i + 1] += local(p, 0 if old else i, j)
        t = sum(w / d for d, w in pmf.items())
        rec_lo *= t
        rec_hi *= t + 1 - sum(pmf.values())
        new = defaultdict(F)
        for d, w in small.items():
            for e, z in pmf.items():
                if d * e <= 35:
                    new[d * e] += w * z
        small = new
    assert 0 < rec_lo <= rec_hi <= 1
    return small, rec_lo, rec_hi


def value(info, j):
    if j == 0:
        return F(0), F(0)
    small, lo, hi = info
    plus = sum(w * max(F(0), F(35, d) - j) for d, w in small.items())
    return j - 35 * hi + plus, j - 35 * lo + plus


def show(pair):
    lo, hi = pair
    assert lo >= 0 and 0 <= hi - lo < F(1, 10**33)
    return f"[{lo * 10**12 // 1},{-((-hi * 10**12) // 1)}]"


print("v x count  conditional_tau  dominated_power  (units 1e-12)")
for v in [1, 11, 121, 11 * 13, 11 * 13 * 17, 11**2 * 13 * 17]:
    new = law(v, False)
    old = law(v, True)
    for x in [60, 420, 5040]:
        j = sum(prime(h * v * 101 + 1) for h in range(2, x + 1, 2) if x % h == 0)
        a, b = value(new, j), value(old, j)
        assert a[1] <= b[0]
        print(v, x, j, show(a), show(b))
