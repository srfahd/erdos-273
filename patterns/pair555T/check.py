"""Remove the address assumption on 112 in the second thinning test."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from more198Z import check as core
from row270 import sieve

include112 = False


def thin100():
    assert core.mixed is sieve.mixed and 200 not in core.mixed
    assert core.mixed.pop(100) == (2, 0, 2, 0, 0)
    core.mixed[200] = (3, 0, 2, 0, 0)


assert core.P == (5, 7, 11)
for z in (0, 1):
    assert core.geometry(z, 1, 0, "555T")[0] == ((128,) * 81, 5)


def columns(level, u):
    return range(u, 8, 2 ** (level - 1))


def lengths(z, q, j):
    length = (
        208
        + 240 * (z == 0)
        + 40 * (q % 4 == 3)
        + 200 * (q % 4 == 1)
        + 200 * (z == 1 and q % 2 == 1)
        + 200 * (z == 0 and j == 0)
    )
    seven = (z == 1) + (q % 2 == 0) + (z == 1 and j % 3 == 0)
    eleven = 1 + (z == 1) + (q % 4 == at88)
    return length, seven, eleven


@cache
def factors(z, level, u, caps, code):
    if z >= 3:
        return ((Q(),) * 4,) * 2, {}, {}
    xx = columns(level, u)
    alpha = [1 - Q(1000, p * (1000 - d)) for p, d in zip(core.P, caps)]

    def physical(q, j):
        w, g, h = lengths(z, q, j)
        g += include112 and not small and q == 0
        h += z == 1 and j % 3 == at198
        lengths3 = Q(w, 1000), Q(g, 7), Q(h, 11)
        return tuple(
            min(a, max(Q(), (1000 * r - d) / (1000 - d)))
            for a, r, d in zip(alpha, lengths3, caps)
        )

    rows = [[physical(q, j) for q in xx] for j in range(9)]
    H = []
    for a in range(1, 5):
        seq = sorted(core.band(sorted(v[0] for v in row), a) for row in rows)
        assert seq[0] == seq[2]
        H.append((seq[0], sum(seq[3:], Q()) / 6))

    W = {}
    for bits in product(range(2), repeat=3):
        work = [
            sorted(
                (
                    core.prod(
                        1 - v / a if a and not bit else 1
                        for v, a, bit in zip(r, alpha, bits)
                    )
                    for r in row
                ),
                reverse=True,
            )
            for row in rows
        ]
        for a in range(level, 5):
            values = sorted(core.band(row, a) for row in work)
            W[bits, a, False] = values[-1]
            W[bits, a, True] = sum(values[:6], Q()) / 6
    pure = {}
    for a in range(1, 5):
        size = 2 ** (4 - max(level, a))
        values = [
            sum(
                sorted((core.prod(1 - v for v in r) for r in row), reverse=True)[:size],
                Q(),
            )
            / size
            for row in rows
        ]
        pure[a, False] = max(values)
        pure[a, True] = sum(values, Q()) / 9
    return tuple(zip(*H)), W, pure


def allowed(m, r, code, unused, cut):
    q = r // 2
    z = r % 3 + 3 * (r % 2)
    if m == 112:
        return bool(r % 2) if small else r % 2 == 0 and q % 8 == 0
    if m in (10, 22, 28, 40, 70, 88, 200, 250) and r % 2:
        return False
    if m == 88:
        return at88 == 4 or q % 4 == at88
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == 1
    if m == 60:
        return z == 1 and q % 2 == 1
    if m == 200:
        return q % 4 == 3
    if m in (30, 150, 270):
        return z == 0
    if m in (42, 66, 126, 198, 210, 330):
        return z == 1
    return True


@cache
def local(z, q, j, y, caps):
    w, g, h = lengths(z, q, j)
    g += not small and q == 0
    h += z == 1 and j % 3 == y
    d, e, f = caps
    H = Q(max(0, min(w, 800) - d), 1000 - d)

    def loss(p, count, cap):
        assert count <= p - 1
        return Q(max(0, 1000 * count - p * cap), p * (1000 - cap))

    U, V = loss(7, g, e), loss(11, h, f)
    n = 1 + z
    # Shorten the most expensive of the n target intervals first.
    budget = max(0, d - w)
    A = Q()
    for i in range(n, 0, -1):
        shortening = min(budget, 160)
        budget -= shortening
        step = loss(7, g + i, e) - loss(7, g + i - 1, e)
        A += Q(200 - shortening, 1000 - d) * step
    increment = loss(11, h + 1, f) - V
    C = Q(200 * z, 1000 - d) * increment
    return (
        (1 - H) * U * V + A * V + C * U,
        ((1 - H) * U + A) * increment,
        ((1 - H) * V + C) * (loss(7, g + 1, e) - U),
    )


@cache
def credits(z, level, u, caps):
    xx = columns(level, u)
    choices = (0, 1) if at198 == 3 else (at198,)
    regular = (
        min(
            sum(local(z, q, j, y, caps)[0] for q in xx for j in range(9))
            for y in choices
        )
        / 432
    )
    bonus = {}
    for quarter in {q % 4 for q in xx}:
        bonus[quarter] = min(
            sum(local(z, q, j, y, caps)[1] for j in range(9))
            for q in xx
            if q % 4 == quarter
            for y in choices
        ) / (9 * 96)
    return regular, bonus


def adjustment(cert, jobs, code, use352):
    weight = 0
    ordinary = Q()
    before = Counter({r: Q() for r in range(16)})
    after = before.copy()
    for k, v in cert:
        if k[0] != "p":
            continue
        _, z, level, u, d, e, f, order = k
        weight += v
        save, extra = credits(z, level, u, (d, e, f)) if z < 2 else (Q(), {})
        ordinary += v * save
        price = Q(jobs[core.request(k, code, "555T")][352], core.S)
        for r in core.residues(z, level, u, 16):
            before[r] += v * price
            after[r] += v * (price - extra.get(r // 2 % 4, Q()))
    bonus = max(before.values()) - max(after.values()) if use352 else Q()
    assert bonus >= 0
    return tuple(v * 10**15 // weight for v in (ordinary, bonus))


def run(B):
    global small, at88, at198
    core.factors, core.allowed = factors, allowed
    code = (1, 0, 1, 1, 0, 0, 0)
    print("case tests old_floor pair_floor extra352_floor final_floor")
    for tag in ("s", "0", "1", "20", "21", "3"):
        small = tag == "s"
        at88 = 4 if small else int(tag[0])
        at198 = 3 if len(tag) == 1 else int(tag[1])
        for fun in (local, factors, credits):
            fun.cache_clear()
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        for k, v in cert:
            if k[0] == "p":
                assert 200 not in k[-1] and k[-1].count(100) == 1
                k[-1][k[-1].index(100)] = 200
        keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
        assert all(strip == 0 for _, strip, _ in keys)
        jobs = {k: core.evaluate(k) for k in sorted(keys)}
        n, old = core.check(code, "555T", None, cert, B, jobs)
        pair, extra = adjustment(cert, jobs, code, tag in ("0", "21"))
        print(tag, n, old, pair, extra, old + pair + extra, flush=True)
        assert old + pair + extra > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    thin100()
    core.tables(note)
    run(core.revised(note, update))
