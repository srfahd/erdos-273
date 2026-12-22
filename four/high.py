import functools

"""Tail for triples with the pair contribution restricted to cofactors not divisible by 15.
The pair count excludes multiples of 15. Both columns use the
same mod-3 upper bound on n above the cutoff.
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


@functools.lru_cache(None)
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
    # modulo 3 when the other factors are not divisible by 3.
    baseline = {}
    for (a, A), (b, B), (c, C), (d, D) in product(*levels):
        n = A * B * C * D
        if n > bound:
            continue
        h = (a + 1) // 2
        k = (a * b + h) * (1 + c) * (1 + d)
        if a:
            baseline[n] = (k, k, n)
    ns = sorted(baseline)
    # For n <= bound, enforce primality restrictions modulo 105.
    # r = q^e l is a unit. Summing along the four prime-power directions
    # visits every even divisor d | n exactly once in the final score at n.
    best = dict.fromkeys(ns, 0)
    narrow = dict.fromkeys(ns, 0)
    for r in range(1, 105):
        if gcd(r, 105) != 1:
            continue
        scores = {n: int(gcd(1 + n * r, 105) == 1) for n in ns}
        block = {n: scores[n] if n % 15 else 0 for n in ns}
        for p in bases:
            for n in ns:
                if n * p > bound:
                    break
                scores[n * p] += scores[n]
                block[n * p] += block[n]
        for n in ns:
            best[n] = max(best[n], scores[n])
            narrow[n] = max(narrow[n], block[n])
    weights = {}
    dk = dh = 0
    for n, (oldk, oldh, two) in baseline.items():
        w = 8 * (common // n)
        k, h = best[n], narrow[two]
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
    # are E[h] = E[k] = (1/2+2/3)*(5/4)*(7/6) = 245/144.
    # Subtract exact improvements on n <= bound. Denominator is 144*denominator.
    return (
        denominator,
        tables,
        245 * denominator - 144 * dk,
        245 * denominator - 144 * dh,
    )


def ceildiv(n, d):
    return -(-n // d)


def tail(q0=1301):

    before, after, cutoff, kbound, bins, scale = (
        2,
        3,
        300000,
        10**14,
        60,
        10**24,
    )
    shift = 0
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
        c = mult(p) if p <= q0 else after
        b2 = other(p)
        a, b = c.numerator, c.denominator
        # S <- S+T_p. For pairs use E[binom(T_p,2)]=c*b2/(p-1)^2.
        t = c / p * (1 + b2 / (p - 1))
        v = c * b2 / (p - 1) ** 2
        pairs += ceildiv(
            (t * mean + v * scale).numerator, (t * mean + v * scale).denominator
        )
        mean += ceildiv(t.numerator * scale, t.denominator)
        g = c / p * (1 + 2 * b2 / (p - 2))
        mgf += ceildiv(mgf * g.numerator, g.denominator)
        prev = prev2 = new = 0
        # F(X)=(1-c/p)+c/p*((1-b2/p)X+(p-1)*b2*X^2/(p*(p-X)))
        # = ((p-c) + (c-1+c*(1-b2)/p) X + c*(b2-1) X^2/p)/(p-X)
        E = int(10**4 * c * (b2 - 1))
        for i, old in enumerate(probs):
            new = (
                (p * b - a) * 10000 * p * old
                + ((a - b) * 10000 * p - b * E) * prev
                + b * E * prev2
                + b * 10000 * p * new
            ) // (b * 10000 * p * p)
            probs[i] = new
            prev2, prev = prev, old
    # For 2 <= after <= 4, (after*x - (after-1))_+ <= 2*x**4.
    # Indeed the maximum ratio over x>0 is 27*c^4/(256*(c-1)^3),
    # which decreases on [2,4] and is <=27/16.
    # For larger s the ratio of successive D_s^4/2^s is below
    # ((s+2)/s)^4/2 < 1 where D_s=1+s*(s+1)/2.
    assert all((1 + s * (s + 1) // 2) ** 4 <= 13000 * 2**s for s in range(25))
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
        * 1
        * (13000 * fourth)
        * Fraction(mgf, scale * cutoff**3)
    )
    # g_3(z+r) = v g_3(z/v) for v = 1 - 3r/2.
    return Fraction(subtotal, scale), rest * Fraction(80, 80 - 3 * shift) ** 3


def mult(p):
    for bound, n in [
        (11, 157),
        (13, 162),
        (17, 170),
        (19, 174),
        (23, 191),
        (29, 193),
        (31, 194),
        (41, 212),
        (53, 230),
        (89, 239),
        (127, 230),
        (1301, 200),
    ]:
        if p <= bound:
            return Fraction(n, 100)
    return Fraction(3)


def other(p):
    for bound, n in [(11, 158), (13, 164), (17, 157), (19, 152), (23, 166), (29, 193)]:
        if p <= bound:
            return Fraction(n, 100)
    return mult(p) if p <= 53 else Fraction(1)


def errors(q0=1301, H=10**6, N=10**9):
    missing = Fraction(245, 144)
    for a in range(1, 36):
        for b in range(24):
            for c in range(17):
                for d in range(14):
                    n = 2**a * 3**b * 5**c * 7**d
                    if n <= N:
                        missing -= Fraction(
                            8 * (a * b + (a + 1) // 2) * (1 + c) * (1 + d), 35 * n
                        )
    mean = pairs = omitted = 0
    mgf = 1
    large = high = many = 0
    for p in primes(q0 + 1):
        a, b = mult(p), other(p)
        t = a / p * (1 + b / (p - 1))
        v = a * b / (p - 1) ** 2
        if p >= 31:
            large += t * missing * (1 + mean + pairs)
            high += t * Fraction(245, 144) * omitted * (1 + mean)
            many += t * Fraction(245, 144) * mgf * Fraction(326, 3**25)
        h = p
        while h * p <= H:
            h *= p
        omitted += a * b / (h * (p - 1))
        mgf *= 1 + a / p * (1 + 3 * b / (p - 3)) * 2
        pairs += mean * t + v
        mean += t
    return large, high, many
