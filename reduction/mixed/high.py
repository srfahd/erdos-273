"""Deterministic high stages with at most one other distinct prime above 7."""

from bisect import bisect_right
from itertools import product, accumulate
from math import gcd, prod
from pathlib import Path
import sys
from reduction.test.test_rows import Table, S, R, ceil, caps, small, cs


def sieve():
    # An even smooth cofactor is 2*h or 6*h. A uses the first, with 3 not dividing h.
    # B uses the second. Combining them counts the divisors of 3*x.
    width = tuple(k + 1 for k in caps)
    states = list(product(*(range(k) for k in width)))
    base = [(2 * prod(pow(p, e, 105) for p, e in zip(small, t))) % 105 for t in states]
    first = [t[1] == 0 for t in states]
    n = len(states)
    full = [0] * n
    single = full.copy()
    for r in range(1, 105):
        if gcd(r, 105) != 1:
            continue
        ok = [int(gcd(1 + r * b, 105) == 1) for b in range(105)]
        a = [ok[b] * f for b, f in zip(base, first)]
        both = [v + ok[3 * b % 105] for v, b in zip(a, base)]
        for j, k in enumerate(width):
            stride = prod(width[j + 1 :])
            for lo in range(0, n, k * stride):
                for i in range(lo + stride, lo + k * stride):
                    a[i] += a[i - stride]
                    both[i] += both[i - stride]
        for j in range(n):
            full[j] = max(full[j], both[j])
            single[j] = max(single[j], a[j])
    return dict(zip(states, zip(full, single)))


def stage_sums():
    table = Table(Path(__file__).resolve().parents[1] / "test/prices.txt")
    counts = sieve()
    grouped = {}
    for n, kind, x, w in table.items:
        k = counts[x][kind]
        assert 0 <= k <= n
        grouped[k] = grouped.get(k, 0) + w
    key = sorted(grouped)
    w = list(accumulate((grouped[k] for k in key), initial=0))
    kw = list(accumulate((k * grouped[k] for k in key), initial=0))
    zero = S
    totals = {}
    for i, q in enumerate(table.pr):
        if q >= 101:
            raw = 0
            for r, prob in enumerate(table.H[i]):
                a = 20 * (1 + r)
                b = 7 * (q - 1)
                j = bisect_right(key, b // a)
                raw += prob * (a * (kw[-1] - kw[j]) - b * (w[-1] - w[j]))
            totals[q] = ceil(zero * raw, 13 * (q - 1) * S * S)
        u, d = (cs[i], 100) if i < len(cs) else (20, 13)
        zero = ceil(zero * (q * d - u), q * d)
    return totals, table.error


if __name__ == "__main__":
    costs, error = stage_sums()
    for start in [397, 499, 601, 701, 797, 997]:
        value = error + sum(v for q, v in costs.items() if q > start)
        print("above", start, value, "/", S, float(value / S))
