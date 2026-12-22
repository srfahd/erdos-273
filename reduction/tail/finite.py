"""Tail certificate for the unlimited shifted-prime cover scalar model."""

from itertools import product
from math import gcd, isqrt, prod
from fractions import Fraction as F
from bisect import bisect_right

S = 10**30
GRID = 64
C = 32 * GRID
N = 10**8
K = 36
CAPS = (28, 18, 12, 10)


# Profile 1 covered by the same evaluation as the uniform 20/13.
def ceil(a, b):
    return (a + b - 1) // b


def b0():
    ps = (2, 3, 5, 7)
    levels = [range(k + 1) for k in CAPS]
    # Keep profiles with a>=1, use mixed-radix encoding indexed by a-1,b,d,f.
    states = list(product(range(1, CAPS[0] + 1), *levels[1:]))
    strides = [prod(k + 1 for k in CAPS[i + 1 :]) for i in range(4)]
    nh = [prod(pow(p, k, 105) for k, p in zip(t, ps)) % 105 for t in states]
    best = [0] * len(states)
    for r in range(1, 105):
        if gcd(r, 105) != 1:
            continue
        vals = [int(gcd(1 + r * i, 105) == 1) for i in range(105)]
        row = [vals[h] for h in nh]
        for j, h in enumerate(strides):
            for i, t in enumerate(states):
                if t[j] > (j == 0):
                    row[i] += row[i - h]
        for i, k in enumerate(row):
            if k > best[i]:
                best[i] = k
    den = prod(p ** (k + 1) for k, p in zip(CAPS, ps))
    masses = [0] * (C + 1)
    first, third = (
        F(35, 16) * den,
        F(13) * prod(1 + F(7 * p * p - 2 * p + 1, (p - 1) ** 3) for p in ps[1:]) * den,
    )
    for (a, b, d, f), v in zip(states, best):
        w = prod((p - 1) * p ** (k - j) for p, k, j in zip(ps, CAPS, (a, b, d, f)))
        raw = a * (1 + b) * (1 + d) * (1 + f)
        first -= w * raw
        third -= w * (raw**3 - v**3)
        masses[(v**GRID - 1).bit_length()] += w * v
    assert first >= 0 and first.denominator == 1 and third.denominator == 1
    masses[C] = int(first)
    return [ceil(w * S, den) for w in masses], ceil(int(third) * S, den)


def root(i):
    # Upper bound in S units on 2^(i/GRID)
    x = 2**i * S
    for _ in range(6):
        x = isqrt(S * x - 1) + 1
    return x


def cum_mass(weights):
    A = [0] * (C + 1)
    B = A[:]
    z = [root(i) for i in range(GRID)]
    x = [z[i % GRID] << (i // GRID) for i in range(C)]
    A[C] = weights[C]
    for i in range(C - 1, -1, -1):
        A[i] = A[i + 1] + weights[i]
        B[i] = B[i + 1] + weights[i] * S // x[i]
    return A, B, x


def step_small(v, p, a, b):
    # c_p=a/b. Update E[M ; bin]. Send powers >20 to overflow.
    w = [0] * (C + 1)
    base = b * p**21
    for t in range(21):
        factor = (
            (b * p - a) * (base // (b * p))
            if t == 0
            else a * (p - 1) * (t + 1) * (base // (b * p ** (t + 1)))
        )
        jump = ((t + 1) ** GRID - 1).bit_length()
        for i, z in enumerate(v):
            w[min(C, i + jump)] += z * factor
    # tail sum of (t+1)*Pr(T=t) = a/(b*p^21) * (22+1/(p-1))
    w[C] += 23 * a * sum(v)
    return [ceil(z, base) for z in w]


def times(u, v):
    y = [0] * (K + 1)
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                y[min(i + j, K)] += a * b
    return [ceil(z, S) for z in y]


def update_s(u, n, t):
    # E[2^S_q 1_{S_q=i}], clip at K.
    p = [ceil(S * (13 * n - 20), 13 * n)]
    x, y = 40 * S * (n - 1), 13 * n * n
    for i in range(1, K):
        p.append(ceil(x, y))
        x *= 2
        y *= n
    p.append(ceil(x * n, y * (n - 2)))
    while t:
        if t & 1:
            u = times(u, p)
        t //= 2
        if t:
            p = times(p, p)
    return u


def cost(q, mom, table):
    A, B, x = table
    total = 20 * mom[K] * A[0]
    for j, w in enumerate(mom[:K]):
        i = bisect_right(x, 7 * S * (q - 1) // (20 << j))
        total += w * (20 * A[i] - 7 * (q - 1) * B[i] // (1 << j))
    return ceil(total, S * 13 * (q - 1))


def inflate(E, n, t):
    # Upper bound on the growth of E[(M*2^S)^3].
    factor = S + ceil(140 * S, 13 * (n - 8))
    while t:
        if t & 1:
            E = ceil(E * factor, S)
        t //= 2
        if t:
            factor = ceil(factor * factor, S)
    return E


def run():
    prime = bytearray([1]) * N
    for p in range(2, isqrt(N - 1) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (N - 1 - p * p) // p)
    v, E = b0()
    print("base first and third", sum(v) / S, E / S, flush=True)
    for p in range(11, 500):
        if not prime[p]:
            continue
        a, b = {23: (161, 100), 29: (159, 100), 31: (157, 100), 37: (160, 100)}.get(
            p, (20, 13)
        )
        v = step_small(v, p, a, b)
        E += ceil(E * a * (7 * p * p - 2 * p + 1), b * (p - 1) ** 3)
    print("small factors first and third", sum(v) / S, E / S, flush=True)
    table = cum_mass(v)
    n = 500
    mom = [S] + [0] * K
    finite = 0
    cuts = [
        4300,
        10000,
        30000,
        50000,
        100000,
        120000,
        140000,
        160000,
        180000,
        200000,
        250000,
        300000,
        500000,
        1000000,
        2000000,
        5000000,
        10000000,
        N,
    ]
    values = {}
    for cut in cuts:
        while n <= min(cut, N - 1):
            m = min(cut + 1, N, n + max(1, n // 128))
            t = prime.count(1, n, m)
            if t:
                mom = update_s(mom, n, t)
                E = inflate(E, n, t)
                if n > 4300:
                    finite += t * cost(n, mom, table)
            n = m
        values[cut] = finite
        print("cut", cut, finite / S, E / S, flush=True)
    # Elementary numerical comparisons used only for the final analytic bound.
    assert 4**13 < N and N % 2 == 0
    assert (1 + F(11, 13 * 10**5 - 11)) ** (10**5) < F(7, 3)
    # prime count in [N,2N) <= N log4/log N < N/13 if N>=10^8
    # third moment growth < exp(11/13) < 7/3
    # sum 2*(N/13)*(7/3)*E/N^3 times 1/(1-7/12) < E/N^2
    tail = ceil(E, N * N)
    for cut, z in values.items():
        print(cut, (finite - z + tail) / S)
    for cut, v in ((140000, 1406), (200000, 977), (500000, 382), (1000000, 195)):
        if (finite - values[cut] + tail) * 10**6 >= v * S:
            raise ArithmeticError("insufficient bound")
    return values, tail


if __name__ == "__main__":
    run()
