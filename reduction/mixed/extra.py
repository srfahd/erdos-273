"""Charge distinct exceptions in the original 28-class placement."""

from array import array
from fractions import Fraction as F
from math import gcd, isqrt
from reduction.twelve.prices import classes, B
from reduction.test.test_rows import wts, cs, ceil

LIMIT = 20000000
S = 10**16
OUT = ceil(S, 1800000)


def phase():
    live = bytearray([1]) * B
    for m, j in classes:
        live[j::m] = bytes(B // m)
    # First sum over gcd cells for the full placement. Counts use the
    # actual, uncompressed survivor set and the weights on rows modulo 6.
    weights = [wts[i % 6] * a for i, a in enumerate(live)]
    ans = {}
    for g in range(2, B + 1, 2):
        if B % g == 0:
            ans[g] = max(sum(weights[j::g]) for j in range(g)) * g
    return ans


def large():
    c = F(161, 100)
    # The largest prime is at least 101. Six large primes force five others.
    a = c**5 / LIMIT
    b = c**6 / (2 * 11 * 13 * 17 * 19 * 23 * 101)
    assert max(a, b) <= F(1, 1800000)
    return max(a, b)


def charges():
    large()
    counts = phase()
    isp = bytearray([1]) * (LIMIT + 2)
    for p in range(2, isqrt(LIMIT + 1) + 1):
        if isp[p]:
            isp[p * p :: p] = bytes(1 + (LIMIT + 1 - p * p) // p)
    # m=2*j. Mark each odd prime once, going upwards.
    q = array("I", [0]) * (LIMIT // 2 + 1)
    k = bytearray(len(q))
    for p in range(11, 200001, 2):
        if isp[p]:
            for j in range(p, len(q), p):
                q[j] = p
                k[j] += 1
    small = list(zip((11, 13, 17, 19, 23, 29, 31, 37), cs))
    ans = []
    for j in range(2, len(q)):
        m = 2 * j
        if k[j] < 3 or q[j] < 101 or not isp[m + 1]:
            continue
        # A prime above 200000 would force m>=2*11*13*101*200001.
        assert 2 * 11 * 13 * 101 * 200001 > LIMIT
        a = S * counts[gcd(m, B)]
        b = B * 10000 * m
        r = k[j]
        for p, c in small:
            if j % p == 0:
                a *= c
                b *= 100
                r -= 1
        e = ceil(a * 20**r, b * 13**r)
        if e > OUT:
            ans.append(e)
    return sorted(ans, reverse=True)


def penalty(values, count):
    return sum(values[:count]) + max(0, count - len(values)) * OUT


if __name__ == "__main__":
    v = charges()
    print("outside", large(), "retained", len(v))
    for n in (1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000):
        print(n, penalty(v, n), "/", S, penalty(v, n) / S)
