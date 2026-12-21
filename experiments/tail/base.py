from math import *
from fractions import Fraction as F
from itertools import product

p = (2, 3, 5, 7)
L = (53, 34, 23, 19)
den = prod(r ** (k + 1) for r, k in zip(p, L))
sc = 2**72
N = 32
M = 31 * N
base = prod(1 + (7 * r * r - 2 * r + 1) / (r - 1) ** 3 for r in p[1:]) * 13
# base profile count via dynamic convolution
Y = prod(k + 1 for k in L)


def run():
    import numpy as np

    shape = tuple(i + 1 for i in L)
    A = np.ones(shape, dtype=np.int64)
    for j, (r, l) in enumerate(zip(p, L)):
        ll = [1] * len(L)
        ll[j] = l + 1
        A = (A * np.array([r**t % 105 for t in range(l + 1)]).reshape(ll)) % 105
    I = np.array([gcd(x + 1, 105) == 1 for x in range(105)])
    B = np.zeros(shape, dtype=np.int64)
    for y in range(1, 105):
        if gcd(y, 105) != 1:
            continue
        V = I[(A * y) % 105]
        V[0, :, :, :] = False
        for j in range(len(p)):
            V = V.cumsum(j)
        B = np.maximum(B, V)
    W = [0] * (M + 1)
    for t in product(*(range(k + 1) for k in L)):
        h = int(B[t])
        if not h:
            continue
        j = (h**N - 1).bit_length()
        W[j] += prod((r - 1) * r ** (k - u) for u, k, r in zip(t, L, p))
    costs = [(t * sc + den - 1) // den for t in W]
    with open("state.h", "w") as f:

        def arr(name, A):
            print(
                "Wide "
                + name
                + "[]={"
                + ",".join(f"(Wide({k >> 48})<<48)+{k % (1 << 48)}" for k in A)
                + "};",
                file=f,
            )

        arr("start", costs)
        # upper estimates with denominator 2**20
        roots = [1 << i for i in range(N)]
        for i in range(N):
            x = roots[i] * (1 << 20)
            for j in range(5):
                x = 1 + isqrt((x << 20) - 1)
            roots[i] = x
        arr("roots", roots)
        arr("shifted", [0] + [(j**N - 1).bit_length() for j in range(1, 100)])
    print(
        float(sum(costs[j] * 2 ** (j / N) for j in range(M + 1)) / sc),
        float(sum(costs[j] * 2 ** (j * 3 / N) for j in range(M + 1)) / sc),
        base,
    )


run()
