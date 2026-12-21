"""Rational tail certificate for Erdős #273 with an exception for three large primes.

T_p are independent, with P(T_p >= t) = c_p/p^t for positive t.
Write n = 2^T_2 3^T_3 5^T_5 7^T_7 and S = sum(T_p for 11 <= p < q).
Each m = q^e l d has d even and 7-smooth, and l composed of primes 11 <= p < q.
At most 1+S choices of l have at most one distinct prime factor.
At most binom(S,2) have two distinct prime factors. In this case d is a power of 2.
For each fixed q^e l, the respective divisor counts are at most k(n) and h(n).
Summing q^-e over e>=1 bounds the scalar model by Y/(q-1), where
Y = k(n)*(1+S) + h(n)*binom(S,2). All certificate arithmetic uses integers.
"""

from bisect import bisect_right
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod


def primes(N):
    sieve = bytearray(b"\x01") * N
    for p in range(2, isqrt(N - 1) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b"\x00" * len(sieve[p * p :: p])
    return [p for p in range(11, N) if sieve[p]]


def law(bound, bins):
    """Integer prefix sums of mass and first moment for Y_s restricted to product p^T_p <= bound."""
    bases = (2, 3, 5, 7)
    levels = []
    for p in bases:
        a = [1]
        while a[-1] * p <= bound:
            a.append(p * a[-1])
        levels.append(list(enumerate(a)))
    common = prod(a[-1][1] for a in levels)
    denominator = 35 * common
    # At n, the probability of the corresponding tuple is 8/(35*n).
    # If T_2 = 0 both counts vanish, so these atoms can be skipped.
    # Among the powers 2^i for i=1,...,a at most ceil(a/2) survive
    # modulo 3 when the other factors are coprime to 3.
    baseline = {}
    for (a, A), (b, B), (c, C), (d, D) in product(*levels):
        n = A * B * C * D
        if n > bound:
            continue
        h = (a + 1) // 2
        k = (a * b + h) * (1 + c) * (1 + d)
        if a:
            baseline[n] = (k, h, 1 << a)
    ns = sorted(baseline)
    # For n <= bound, enforce primality restrictions modulo 105.
    # r = q^e l is a unit. Summing along the four prime-power directions
    # visits every even divisor d | n exactly once in the final score at n.
    best = dict.fromkeys(ns, 0)
    for r in range(1, 105):
        if gcd(r, 105) != 1:
            continue
        scores = {n: int(gcd(1 + n * r, 105) == 1) for n in ns}
        for p in bases:
            for n in ns:
                if n * p > bound:
                    break
                scores[n * p] += scores[n]
        for n in ns:
            best[n] = max(best[n], scores[n])
    weights = {}
    dk = dh = 0
    for n, (oldk, oldh, two) in baseline.items():
        w = 8 * (common // n)
        k, h = best[n], best[two]
        assert k <= oldk and h <= oldh
        dk += (oldk - k) * w
        dh += (oldh - h) * w
        weights[k, h] = weights.get((k, h), 0) + w
    tables = []
    for s in range(bins):
        dist = sorted(
            (k * (s + 1) + h * (s * (s - 1) // 2), w) for (k, h), w in weights.items()
        )
        keys = []
        mass = [0]
        first = [0]
        for x, w in dist:
            keys.append(x)
            mass.append(mass[-1] + w)
            first.append(first[-1] + w * x)
        tables.append((keys, mass, first))
    # Beyond bound use the mod-3 model. Its exact full expectations
    # are E[h] = 2/3 and E[k] = (1/2+2/3)*(5/4)*(7/6) = 245/144.
    # Subtract exact improvements on n <= bound. Denominator is 144*denominator.
    return (
        denominator,
        tables,
        245 * denominator - 144 * dk,
        96 * denominator - 144 * dh,
    )


def ceildiv(n, d):
    return -(-n // d)


def tail(loaded=False):
    """An optional shift of 1/40 on all tail primes, for the load test."""
    q0, before, after, cutoff, kbound, bins, scale = (
        503,
        2,
        3,
        100000,
        10**14,
        60,
        10**24,
    )
    shift = int(loaded)
    before, after = Fraction(before), Fraction(after)
    assert (
        2 <= after <= 4 and 1 <= before <= 10 and cutoff % 2 == 0 and cutoff > q0 >= 11
    )
    assert kbound >= 2 and bins >= 1 and scale > 0
    C, D = after.numerator, after.denominator
    den, tables, EK, EH = law(kbound, bins)
    probs = [scale] + [0] * (bins - 1)
    mean = 0
    pairs = 0
    mgf = scale
    subtotal = 0
    for p in primes(cutoff):
        if p > q0:
            # E[(cY/(p-1) - b)_+] = c E[Y]/(p-1) - E[min(cY/(p-1),b)] where b=c-1-c*r.
            # E[Y] = E[k]*(1+E[S])+E[h]*E[binom(S,2)] by independence.
            # Truncate ONLY in the subtracted expectation, using lower mass bounds.
            # EK and EH have implicit denominator 144*den. All updates of
            # mean, pairs and mgf round up, probabilities always round down.
            cap = (40 * (C - D) - shift * C) * (p - 1)
            lower = 0
            for z, (keys, mass, first) in zip(probs, tables):
                k = bisect_right(keys, cap // (40 * C))
                lower += z * (40 * C * first[k] + cap * (mass[-1] - mass[k]))
            subtotal += ceildiv(
                40 * C * (EK * (scale + mean) + EH * pairs) - 144 * lower,
                40 * 144 * den * D * (p - 1),
            )
        c = before if p <= q0 else after
        a, b = c.numerator, c.denominator
        # S <- S+T_p. For pairs use E[binom(T_p,2)]=c/(p-1)^2.
        pairs += ceildiv(a * (mean * (p - 1) + scale), b * (p - 1) ** 2)
        mean += ceildiv(scale * a, b * (p - 1))
        mgf += ceildiv(mgf * a, b * (p - 2))
        # Generating function multiplier ((p-c)+(c-1)x)/(p-x)
        prev = new = 0
        for i, old in enumerate(probs):
            new = ((p * b - a) * old + (a - b) * prev + b * new) // (b * p)
            probs[i] = new
            prev = old
    # For 2 <= after <= 4, (after*x - (after-1))_+ <= 2*x**4.
    # Indeed the maximum ratio over x>0 is 27*c^4/(256*(c-1)^3),
    # which decreases on [2,4] and is <=27/16.
    # Since Y <= K*(S+1) + T2*binom(S,2), use (a+b)^4 <= 8(a^4+b^4).
    # (s+1)^4 <= 50*2^s, binom(s,2)^4 <= 5000*2^s for s>=0:
    # check to s=12, after which each successive ratio is <= (13/11)^4/2 <1.
    assert all(
        (s + 1) ** 4 <= 50 * 2**s and (s * (s - 1) // 2) ** 4 <= 5000 * 2**s
        for s in range(13)
    )
    fourth = prod(
        Fraction((p**3 + 11 * p * p + 11 * p + 1) * (1 if p == 2 else p), (p - 1) ** 4)
        for p in (2, 3, 5, 7)
    )
    assert fourth == Fraction(415625, 4)
    # E[T_2^4] = 75. In [N,2N) with even N >= cutoff there are at most
    # N/2 candidate primes, each satisfying q-1 >= N. The mgf growth is
    # at most the product over odd p in [N,2N) of (p/(p-2))^2, which
    # telescopes to ((2*N-1)/(N-1))^2 < 5. The block ratio is at most 5/8.
    factor = 5
    rest = (
        Fraction(factor * 8, 8 - factor)
        * 8
        * (50 * fourth + 5000 * 75)
        * Fraction(mgf, scale * cutoff**3)
    )
    # g_3(z+r) = v g_3(z/v) for v = 1 - 3r/2.
    return Fraction(subtotal, scale), rest * Fraction(80, 80 - 3 * shift) ** 3


if __name__ == "__main__":
    a, b = tail()
    for x in (a, b, a + b):
        print(x)
    assert a + b < Fraction(1026, 10**6)
