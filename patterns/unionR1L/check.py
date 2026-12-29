"""One compulsory condition at seven on the union of two digits at five."""

from copy import copy
from fractions import Fraction as Q
from math import ceil
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from ninth555T import check as n
from row270.sieve import accelerated

core = n.core
request = core.request
names = [f"{i:03b}" for i in range(7)] + ["111" + j for j in "ABCDE"]
zeros = ((Q(),) * 4,) * 2


def allowed(m, r, code, unused, cut):
    s, h, p, branch = code[7:]
    z = r % 3 + 3 * (r % 2)
    if m in (10, 22, 70, 88):
        return r % 2 == 0
    if m == 28:
        return r % 4 == 0
    if m == 40:
        return r % 8 == 2 * s
    if m == 60:
        return z == 1 and r % 4 == 2 * h
    if m == 100:
        return r % 4 == 2 * p
    if m in (30, 150):
        return z == 0
    if m in (42, 66, 210):
        return z == 1
    if m == 250 and branch:
        return r % 2 == (branch == 1)
    if m == 126 and branch >= 2:
        return (z == 1) == (branch >= 3)
    if m == 198 and branch >= 3:
        return (z == 1) == (branch >= 4)
    return True


@cache
def physical(z, q, j, caps, params):
    s, h, p, branch = params
    d, e, f = caps
    L = (
        200
        + 240 * (z == 0)
        + 8 * (branch >= 2)
        + 40 * (q % 2 == p)
        + 200 * (q % 4 == s)
        + 200 * (z == 1 and q % 2 == h)
    )
    b = (q % 2 == 0) + z + (z == 1 and branch >= 3 and j % 3 == 0)
    c = 1 + z + (z == 1 and branch >= 4 and j % 3 == branch - 4)

    def loss(a, t, cap):
        return Q(max(0, 1000 * t - a * cap), a * (1000 - cap))

    H = Q(max(0, min(800, L) - d), 1000 - d)
    U = loss(7, b, e)
    V = loss(11, c, f)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    joint = max(Q(), 1 - H - 2 * v5) * (loss(7, b + 1, e) - U)
    assert 0 <= joint <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, joint, Q()


@cache
def factors(z, level, u, caps, code):
    if z >= 3:
        return zeros, {}, {}
    return n.one(z, level, u, caps, code[7:])[:3]


@cache
def bands(level, u, caps, params):
    v = Q(200, 1000 - caps[0])
    masses = [1 - physical(1, q, 0, caps, params)[0] for q in n.columns(level, u)]
    pair = [min(U, 2 * v) for U in masses]
    first = sorted(1 - T for T in pair)
    second = sorted((U - T for U, T in zip(masses, pair)), reverse=True)

    def rows(values):
        assert all(0 <= t <= 1 - v for t in values)
        return (tuple(core.band(values, a) for a in range(1, 5)),) * 2

    return rows(first), rows(second)


def fast_union(shape, caps, first, plus, plain):
    # The order starts with the compulsory event. Move 5-free labels
    # to the front for each rank-zero correction.
    base = accelerated(shape)
    virtual = copy(base)
    virtual.labels = base.labels | {210: (1, 1, 0, 1, 0)}
    delta = dict(zip(core.P, caps))
    prices = virtual.prices(None, delta, 0, first)
    with_event = sorted(first, key=lambda m: m != 210 and m % 5 == 0)
    without = sorted(first, key=lambda m: m % 5 == 0)
    for row in (0, 1):
        assert plus[row][2] == plus[row][3] and plain[row][2] == plain[row][3]
        for j in range(3):
            subtract = plus[row][j]
            add = plain[row][j]
            if subtract:
                fees = virtual.prices((row, j), delta, 0, with_event)
                for m in first:
                    if m == 210 or m % 5:
                        prices[m] -= int(subtract * max(0, fees[m] - 1))
            if add:
                fees = base.prices((row, j), delta, 0, without)
                for m in first:
                    if m % 5:
                        prices[m] += ceil(add * fees[m])
    prices[70] = 0
    assert min(prices.values()) >= 0
    return prices


def union(req):
    (shape, caps, order, H), strip, delta, extra = req
    assert strip == 0 and not delta
    if extra is None:
        return core.task((shape, caps, order, H))
    plus, plain = extra
    first = (210, *(m for m in order if m not in (70, 210)), 70)
    actual = core.mixed[210]
    assert actual == (1, 1, 1, 1, 0)
    if "--fast" in sys.argv:
        return fast_union(shape, caps, first, plus, plain)

    # The signed kernel reads exponents, including the zero at 5,
    # directly from the shared table and rounds each charge once.
    from all270 import signed

    assert signed.mixed is core.mixed and signed.task is core.task
    try:
        core.mixed[210] = (1, 1, 0, 1, 0)
        price = signed.task((shape, caps, first, plus))
    finally:
        core.mixed[210] = actual
    price[70] = 0
    if plain != zeros:
        full = signed.task((shape, caps, order, zeros))
        reduced = signed.task((shape, caps, order, plain))
        for m in order:
            if m % 5:
                price[m] += full[m] - max(0, reduced[m] - 1)
    return price


def query(k, code, cut):
    _, z, level, u, i, j, h, order = k
    extra = bands(level, u, (i, j, h), code[7:]) if z == 1 else None
    return (*request(k, code, cut), extra)


def run(tag, B):
    code = (1, 0, 1, 1, 0, 0, 0, *map(int, tag[:3]), " ABCDE".index(tag[3:] or " "))
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {query(k, code, "555T") for k, v in cert if k[0] == "p"}
    jobs = {k: union(k) for k in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print(tag, tests, margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = factors
    core.allowed = allowed
    core.request = query
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    assert len(names) == 12 and set(names) == {f.stem for f in here.glob("*.gz")}
    print("case tests margin")
    for tag in names:
        run(tag, B)
