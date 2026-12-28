"""Check the distinct-digit prices with the ordinary kernel and direct conditional bounds."""

import gzip
import json
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import lcm

from check import files, here, request, special, weights
from kernel import A, J, experiment, mixed
from row270.sieve import histogram


def alternative(req):
    shape, caps, order, bands = req
    u = Q(200, 1000 - caps[0])
    scale = lcm(u.denominator, *(h.denominator for line in bands for h in line))
    first = (70,) + tuple(m for m in order if m != 70)
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        if not n:
            continue
        H = bands[int(b == 1)][min(a, 4) - 1]
        assert 0 <= H <= 1 - 2 * u
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert active.pop(210) == active[70] == (1, 1, 0)
        # One virtual requirement at 7, always active, enters first.
        active[70] = (0, 1, 0)
        with_target = {m: t for m, t in active.items() if t[0] == 0}
        without_target = {m: t for m, t in with_target.items() if m != 70}
        # In rank zero at 5 replace (1-u)B+ with uB+ + (1-H-2u)B.
        # Events with no positive 5-depth have the same value at every rank.
        events.extend(
            [
                (n * scale, active),
                (-n * int((1 - 2 * u) * scale), with_target),
                (n * int((1 - H - 2 * u) * scale), without_target),
            ]
        )
    values = experiment(caps, 5, 0)(first, events)
    assert min(values.values()) >= 0
    return {m: -(-v // scale) for m, v in values.items()}


@cache
def atom(z, q, y, s, h, p, j, X, caps):
    # Direct lengths and ordinary prices at a physical eighth and ninth.
    v = [200, 8]
    if z == 0:
        v += [200, 40]
    if q % 4 == s:
        v += [200]
    if z == 0 and q % 2 == h:
        v += [200]
    if q % 2 == p:
        v += [40]
    if z == j and y == X:
        v += [200]
    A = Q(sum(v), 1000)
    B = Q((q % 2 == 0) + (z == 1) + (z == 1 and y % 3 == 0), 7)
    C = Q(1 + z, 11)
    G = [Q(1000, 1000 - d) for d in caps]

    def keep(i, prime, total):
        return min(Q(1), G[i] * max(Q(1, prime), 1 - total))

    a, b, c = keep(0, 5, A), keep(1, 7, B), keep(2, 11, C)
    delta = b - keep(1, 7, B + Q(1, 7))
    assert delta >= 0
    outside = min(a, Q(3 - z, 5) * G[0])

    def weight(bits):
        if bits is None:
            return (a * (b - delta) + outside * delta) * c

        def term(k, w, prime):
            return G[k] if bits[k] else (w * prime - G[k]) / (prime - 1)

        cost = term(0, a, 5) * term(1, b - delta, 7)
        if not bits[1]:
            cost += term(0, outside, 5) * Q(7, 6) * delta
        return cost * term(2, c, 11)

    return {bits: weight(bits) for bits in [None] + list(product(range(2), repeat=3))}


def check_weights(z, l, u, key, caps):
    s, h, p, j = map(int, key)
    qs = [q for q in range(8) if q % (1 << (l - 1)) == u]
    high, pure = weights(z, l, u, key, caps, 81)
    alt, fees = {}, {}
    for t in range(9) if z == 1 and j == 1 else [0]:
        data = [[atom(z, q, y, s, h, p, j, t, caps) for q in qs] for y in range(9)]
        for bits in data[0][0]:
            grid = [sorted((v[bits] for v in row), reverse=True) for row in data]
            for a in range(1 if bits is None else l, 5):
                end = min(1 << (4 - a), len(qs))
                start = 0 if bits is None else end // 2
                vals = sorted(sum(row[start:end]) / (end - start) for row in grid)
                tgt, k = (fees, (a,)) if bits is None else (alt, (a, bits))
                outer = vals if bits is None else vals[:-3]
                for flag, val in ((False, max(vals)), (True, sum(outer) / len(outer))):
                    idx = (*k, flag)
                    tgt[idx] = max(tgt.get(idx, Q()), val)
    assert alt == high and fees == pure


if __name__ == "__main__":
    high_jobs, mixed_jobs = set(), set()
    for path in files(here):
        cut, key = path.stem.split("-")
        for record, _ in json.load(gzip.open(path)):
            if record[0] != "p":
                continue
            _, z, l, u, *rest = record
            req, flag = request(cut, record, key)
            if z < 2:
                high_jobs.add((z, l, u, key[:4], req[1]))
            if flag:
                mixed_jobs.add(req)
    for job in sorted(high_jobs):
        check_weights(*job)
    print("weight jobs", len(high_jobs), flush=True)
    for req in sorted(mixed_jobs):
        assert alternative(req) == special(req)
    print("distinct-digit jobs", len(mixed_jobs))
    print("matched prices", len(mixed_jobs) * len(mixed))
    print("PASS")
