"""Reprice two unsuccessful trials. This is not a feasibility certificate."""

from pathlib import Path
from functools import cache
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from ninth555T import check as n

core = n.core
Q = n.Q
base_factors = core.factors
base_request = core.request


def allowed(m, r, code, unused, cut):
    z = r % 3 + 3 * (r % 2)
    if m in (10, 22, 70, 88, 250):
        return r % 2 == 0
    if m in (30, 150):
        return z == 0
    if m in (42, 66, 126, 198, 210, 330, 378, 396, 420, 462):
        return z == 1
    if m == 270:
        return z == code[4]
    if m == 28:
        return r % 4 == 0
    if m == 40:
        return r % 8 == 2
    if m == 60:
        return z == 0 and r % 4 == 2
    if m == 100:
        return r % 4 == 2
    if m == 180:
        return z == 0 and r % 4 == 0
    return True


@cache
def lengths(z, q, j, code):
    L = (
        208
        + 240 * (z == 0)
        + 40 * (q % 2)
        + 200 * (q % 4 == 1)
        + 200 * (z == 0 and q % 2 == 1)
    )
    L += 200 * (z == 0 and q % 2 == 0 and j % 3 == 0) + 200 * (z == code[4] and j == 0)
    b = (q % 2 == 0) + (z == 1) * (1 + (j % 3 == 0) + (j == 0))
    c = 1 + (z == 1) * (1 + (j % 3 == 0))
    return L, b, c


def widths(z, q, j, code):
    L, b, c = lengths(z, q, j, code)
    return Q(L, 1000), Q(b, 7), Q(c, 11)


@cache
def physical(z, q, j, caps, code):
    L, b, c = lengths(z, q, j, code)
    d, e, f = caps

    def loss(p, s, t):
        return Q(max(0, 1000 * s - p * t), p * (1000 - t))

    H = Q(max(0, min(800, L) - d), 1000 - d)
    U = loss(7, b, e)
    V = loss(11, c, f)
    v = Q(200, 1000 - d)
    joint = A = C = Q()
    if z == 1:
        delta = loss(7, b + 1, e) - U
        joint = delta * max(Q(), min(2 * (1 - H - 3 * v), 1 - H - 2 * v))
        A = delta * Q(200 - min(160, max(0, d - L)), 1000 - d)
        C = v * (loss(11, c + 1, f) - V)
    saving = (1 - H) * U * V + V * A + U * C
    return H, U, V, joint, saving


@cache
def rectangle(z, l, u, caps, code):
    if z >= 3:
        return (*base_factors(z, l, u, caps, code), Q())
    val = n.one(z, l, u, caps, code)
    if z == 1:
        return val
    # In region 0 include the approach with overlap if 270 is here,
    # and otherwise the previous rank-one correction.
    return (*base_factors(z, l, u, caps, code), val[3])


def request(k, code, cut):
    return k[1], base_request(k, code, cut)


def evaluate(k):
    z, job = k
    prices = dict(core.evaluate(job))
    if z == 0:
        prices[70] = 0
    return prices


def run(r, B):
    code = (1, 1, 1, 1, r, 0, 0)
    cert = json.load(gzip.open(here / f"{r}.gz"))
    jobs = {}
    weight = 0
    total = Q()
    for k, v in cert:
        if k[0] != "p":
            continue
        key = request(k, code, "555T")
        if key not in jobs:
            jobs[key] = evaluate(key)
        _, z, l, u, d, e, f, order = k
        total += v * rectangle(z, l, u, (d, e, f), code)[3]
        weight += v
    tests, base = core.check(code, "555T", None, cert, B, jobs)
    credit = total * 10**15 // weight
    print(r, tests, base, credit, base + credit)
    assert base + credit < 0


if __name__ == "__main__":
    core.allowed = allowed
    core.factors = lambda *args: rectangle(*args)[:3]
    core.widths = widths
    core.request = request
    n.physical = physical
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    print("region270 tests base credit total")
    for r in range(2):
        run(r, B)
