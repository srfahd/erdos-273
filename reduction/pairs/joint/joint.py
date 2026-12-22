"""Scalar tail certificate by integration over the 13-smooth component."""

from pathlib import Path
from bisect import bisect_right
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tail"))
from finite import ceil, cum_mass, step_small, times, S, C, GRID, K
from fractions import Fraction as F
from math import prod, isqrt

N = 300000000


def b0(prime):
    tables = {
        p: Path(f"tbl{p}").read_text().splitlines() for p in (13, 17, 19, 113, 117, 119)
    }
    ps = [2, 3, 5, 7, 11, 13]
    c = [F(1)] * 4 + [F(148, 100), F(149, 100)]
    mu = prod(int(p != 2) + a / (p - 1) for p, a in zip(ps, c))
    third = F(13) * prod(
        1 + a * F(7 * p * p - 2 * p + 1, (p - 1) ** 3) for p, a in zip(ps[1:], c[1:])
    )
    E = ceil(third.numerator * S, third.denominator)
    # Omitted 13-smooth states
    t = 10**14

    def preserved(i, n, P, power=1):
        if i == len(ps):
            return P
        p = ps[i]
        a = c[i].numerator
        b = c[i].denominator
        k = 0
        total = 0
        if p != 2:
            total += preserved(i + 1, n, P * (b * p - a) // (b * p), power)
        while n <= t // p:
            n *= p
            k += 1
            total += preserved(
                i + 1,
                n,
                P * a * (p - 1) * (k + (p != 2)) ** power // (b * p ** (k + 1)),
                power,
            )
        return total

    tail = ceil(mu.numerator * S, mu.denominator) - preserved(0, 1, S)
    E -= preserved(0, 1, S, 3)
    E += sum(ceil(int(tables[p][0].split()[2]) * S, 10**18) for p in (13, 113))
    allv = [S] + [0] * C
    pure = [S] + [0] * 32
    for p in range(17, 500):
        if not prime[p]:
            continue
        a, b = {
            17: (152, 100),
            19: (147, 100),
            23: (161, 100),
            29: (159, 100),
            31: (157, 100),
            37: (160, 100),
        }.get(p, (20, 13))
        if p <= 19:
            E += ceil(E * a * (7 * p * p - 2 * p + 1), b * (p - 1) ** 3)
            continue
        allv = step_small(allv, p, a, b)
        pure = [
            (z * p * (b * p - a) + 2 * y * a * (p - 1)) // (b * p * p)
            for y, z in zip([0] + pure, pure)
        ]
        E += ceil(E * a * (7 * p * p - 2 * p + 1), b * (p - 1) ** 3)
    # Remove the squarefree part with at most 32 prime factors using lower masses.
    omitted = ceil(tail * sum(allv), S)
    for k, z in enumerate(pure):
        allv[k * GRID] -= z
    assert min(allv) >= 0

    def curves(lines):
        v = [0] * (C + 1)
        curves = [0] * (C + 1)
        for line in lines:
            k, j, w = map(int, line.split())
            if k == -2:
                continue
            h = (j**GRID - 1).bit_length()
            if k < 0:
                curves[h] += j * w
            else:
                v[min(C, k * GRID + h)] += ceil(j * w * S, 10**36)
        for i, x in enumerate(curves):
            if x:
                for j, y in enumerate(allv):
                    v[min(C, i + j)] += ceil(x * y, 10**36)
        return v

    def merge(a, b):
        return [x + y for x, y in zip(a, b)]

    def insert(nodiv, div, p, a, b):
        v = [0] * (C + 1)
        for k in range(21):
            jump = ((k + 1) ** GRID - 1).bit_length()
            num, den = (b * p - a, b * p) if k == 0 else (a * (p - 1), b * p ** (k + 1))
            for i in range(C + 1):
                v[min(C, i + jump)] += ceil(num * (k * div[i] + nodiv[i]), den)
        v[C] += ceil(23 * a * sum(div), b * p**21)
        return v

    bands = {p: curves(table) for p, table in tables.items()}
    for p in (13, 17):
        bands[p][C] += omitted
    # If the divisor omits the 17 factor use 17 and, when possible, 19.
    # Otherwise use only the 19 sieve when available.
    nodiv17 = insert(
        merge(bands[17], bands[19]), merge(bands[17], bands[117]), 19, 147, 100
    )
    div17 = insert(
        merge(bands[13], bands[119]), merge(bands[13], bands[113]), 19, 147, 100
    )
    v = insert(nodiv17, div17, 17, 152, 100)
    return v, E


def data():
    prime = bytearray([1]) * N
    for p in range(2, isqrt(N - 1) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (N - 1 - p * p) // p)
    v, E = b0(prime)
    table = cum_mass(v)
    n = 500
    cuts = [
        500,
        1000,
        2000,
        3000,
        4300,
        5000,
        10000,
        20000,
        30000,
        50000,
        70000,
        100000,
        140000,
        200000,
        300000,
        500000,
        1000000,
        2000000,
        5000000,
        10000000,
        100000000,
        N,
    ]
    B = []
    for cut in cuts:
        while n <= min(cut, N - 1):
            m = min(cut + 1, N, n + max(1, n // 512))
            t = prime.count(1, n, m)
            if t:
                B.append((n, t))
            n = m
    print("base first and third", sum(v) / S, E / S)
    return table, E, B, cuts


def update(u, n, t, a, b):
    # E[2^S_q 1_{S_q=i}], clip at K.
    p = [ceil(S * (b * n - a), b * n)]
    x, y = 2 * a * S * (n - 1), b * n * n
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


def cost(q, mom, table, a, b):
    A, B, x = table
    total = a * mom[K] * A[0]
    for j, w in enumerate(mom[:K]):
        i = bisect_right(x, (a - b) * S * (q - 1) // (a << j))
        total += w * (a * A[i] - (a - b) * (q - 1) * B[i] // (1 << j))
    return ceil(total, S * b * (q - 1))


def inflate(E, n, t, a, b):
    factor = S + ceil(7 * a * S, b * (n - 8))
    while t:
        if t & 1:
            E = ceil(E * factor, S)
        t //= 2
        if t:
            factor = ceil(factor * factor, S)
    return E


def backward(q, table, a, b):
    # Upper coefficients in units S of block payment at each initial bin.
    A, B, x = table
    costs = []
    for j in range(K):
        i = bisect_right(x, (a - b) * S * (q - 1) // (a << j))
        costs.append(ceil(a * A[i] - (a - b) * (q - 1) * B[i] // (1 << j), b * (q - 1)))
    costs.append(ceil(a * A[0], b * (q - 1)))
    assert min(costs) >= 0
    return costs


def run():
    assert 4**13 < N and N % 2 == 0
    assert (1 + F(11, 13 * 10**5 - 11)) ** (10**5) < F(7, 3)
    table, E, B, cuts = data()
    mom = [S] + [0] * K
    values = {cut: 0 for cut in cuts}
    checkpoints = {}
    j = 0
    blocks = []
    for n, t in B:
        while n > cuts[j]:
            checkpoints[cuts[j]] = (mom, E)
            j += 1
        a, b = 20, 13
        mom = update(mom, n, t, a, b)
        E = inflate(E, n, t, a, b)
        z = t * cost(n, mom, table, a, b)
        values[cuts[j]] += z
        blocks.append((cuts[j], n, t))
    checkpoints[N] = (mom, E)
    tail = ceil(E, N * N)
    amounts = {}
    for cut in reversed(cuts):
        amounts[cut] = tail
        tail += values[cut]
    for cut in cuts:
        print("base", cut, amounts[cut], flush=True)

    def alternative(cut):
        h, e = checkpoints[cut]
        return ceil(sum(u * v for u, v in zip(h, coef)), S) + ceil(
            e * growth, S * N * N
        )

    coef = [0] * (K + 1)
    growth = S
    j = len(cuts) - 1
    for end, n, t in reversed(blocks):
        while j >= 0 and cuts[j] >= end:
            print("change", cuts[j], alternative(cuts[j]), flush=True)
            j -= 1
        a, b = (17, 10) if n <= 1000000 else (20, 13)
        m = update([S] + [0] * K, n, t, a, b)
        v = backward(n, table, a, b)
        vals = [x + t * y for x, y in zip(coef, v)]
        coef = [
            ceil(sum(m[k] * vals[min(K, i + k)] for k in range(K + 1)), S)
            for i in range(K + 1)
        ]
        growth = inflate(growth, n, t, a, b)
    while j >= 0:
        print("change", cuts[j], alternative(cuts[j]), flush=True)
        j -= 1


if __name__ == "__main__":
    run()
