"""Round a proposed primal point. Only check.py decides validity."""

from collections import defaultdict
import json
from itertools import product

T = list(product(range(1, 5), range(3), range(2), range(2), range(2)))


def repair(x, corr):
    labels, X, D = x

    def pad(i):
        return corr * (1 + sum(T[i])) ** 2

    for z in X:
        for i in range(96):
            if z not in D or i < 24:
                X[z][i] += pad(i)
            else:
                d = D[z][i - 24]
                for j in range(24, i):
                    if T[j][0] == T[i][0] and all(x <= y for x, y in zip(T[j], T[i])):
                        for h in range(len(d)):
                            d[h] = max(
                                d[h], D[z][j - 24][h] - (pad(j) - pad(j - 24)) // len(d)
                            )
                for h in range(len(d)):
                    d[h] += (pad(i) - pad(i - 24)) // len(d)
                X[z][i] = X[z][i - 24] + sum(d)
    return x


def save(a, fn, member, coords, subidx):
    scale = 10**11
    lo = []
    import math

    for m in a.labels:
        t = math.gcd(m, 48) if type(m) == int else 16 * 3 ** m[0]
        d = {}
        for z, col in a.lv[m].items():
            for u, j in a.assign.get((m, z), {None: col}).items():
                v = max(0, round(a.x[j] * scale))
                if not v:
                    continue
                choices = [
                    x
                    for x in range(48)
                    if 3 * (x % 2) + x % 3 == z
                    and (u is None or member(x // 2 % 8, coords(m)) == u)
                ]
                x = choices[0] % t
                assert x not in d
                d[x] = v
        d[max(d, key=d.get)] += scale - sum(d.values())
        lo.append((m, list(d.items())))
    X = {}
    D = {}

    def nonneg(x):
        return max(0, round(x * scale * 0.9996))

    for z in [0, 1, 3, 5]:
        w = []
        for i in range(96):
            coef = defaultdict(float)
            a.Xv(coef, z, i, 1.0)
            x = sum(k * a.x[j] for j, k in coef.items()) / (a.units * a.mu[i])
            w.append(nonneg(x))
        X[z] = w
    for z in [0, 1]:
        out = []
        for i in range(24, 96):
            ds = a.d[subidx(z, i), i]
            out.append([nonneg(a.x[j] / a.units / a.mu[i]) for h, j in ds.items()])
        D[z] = out
    fn.write_text(json.dumps(repair((lo, X, D), 100), default=int))
