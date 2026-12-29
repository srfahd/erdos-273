"""An envelope over ninths in R1, with 210 in R0."""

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
from pair555T.check import columns


def widths(z, q, j, code):
    e, o, a, h, y, k = code[-6:]
    L = (
        208
        + 240 * (z == 0)
        + 40 * (q % 2 == 1)
        + 200 * (q % 4 == 1)
        + 200 * (z == 1 and q % 2 == 1)
        + 200 * (z == 0 and j == 0)
    )
    b = (
        (z == 1)
        + (q % 2 == 0)
        + (z == 1 and j % 3 == 0)
        + (q == o)
        + (z == 1 and j == k)
    )
    c = (
        1
        + (z == 1)
        + (z == 1 and j % 3 == a)
        + (z == 1 and q % 2 == h and j % 3 == y)
        + (q % 4 == e)
    )
    assert b + 2 - z <= 6 and c + z <= 10
    return L, b, c


def allowed(m, r, code, unused, cut):
    z = r % 3 + 3 * (r % 2)
    q = r // 2
    e, o, a, b, c = code[7:]
    if m == 112 and o == 9:
        return r % 2 == 1
    if m in (10, 22, 28, 40, 70, 88, 100, 112, 250) and r % 2:
        return False
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == 1
    if m == 60:
        return z == 1 and q % 2 == 1
    if m == 88:
        return e == 4 or (e == 6 and q % 2 == 1) or q % 4 == e
    if m == 100:
        return q % 2 == 1
    if m == 112:
        return q % 8 == o
    if m in (30, 150, 210, 270):
        return z == 0
    if m in (42, 66, 126, 198, 330, 378, 462):
        return z == 1
    if m == 396:
        return z == 1 and (b == 2 or q % 2 == b)
    if m == 420:
        return z in (0, 1)
    return True


def outside_digits(z, q):
    return 2 + int(z == 1 and q % 2 == 0)


@cache
def physical(z, q, j, caps, params):
    L, b, c = widths(z, q, j, params)
    d, e, f = caps

    def loss(p, n, v):
        return Q(max(0, 1000 * n - p * v), p * (1000 - v))

    H = Q(max(0, min(800, L) - d), 1000 - d)
    U = loss(7, b, e)
    V = loss(11, c, f)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    delta = loss(7, b + 2 - z, e) - U
    outside = outside_digits(z, q)
    joint = delta * max(Q(), 1 - H - outside * v5)
    assert 0 <= joint <= (1 - H - v5) * (1 - U - v7)
    n = 2 - z
    budget = max(0, d - L)
    A = Q()
    for i in range(n, 0, -1):
        shorten = min(budget, 160)
        budget -= shorten
        A += Q(200 - shorten, 1000 - d) * (loss(7, b + i, e) - loss(7, b + i - 1, e))
    C = z * v5 * (loss(11, c + 1, f) - V)
    saving = (1 - H) * U * V + V * A + U * C
    return H, U, V, joint, saving


def one(z, level, u, caps, params, lost=0):
    assert 0 <= lost <= 4
    aa = [1 - Q(1000, p * (1000 - v)) for p, v in zip(core.P, caps)]
    rows = [
        [physical(z, q, j, caps, params) for q in columns(level, u)] for j in range(9)
    ]
    H = []
    for a in range(1, 5):
        seq = sorted(core.band(sorted(v[0] for v in row), a) for row in rows)
        assert seq[0] == seq[2]
        H.append((seq[0], (9 * sum(seq[3:]) - lost * seq[-1]) / (54 - lost)))

    def high(bits, r):
        F = [1 - v / a if a and not bit else Q(1) for v, a, bit in zip(r, aa, bits)]
        g = F[0] * F[1]
        if not any(bits[:2]) and r[3]:
            g -= r[3] / (aa[0] * aa[1])
        assert 0 <= g <= 1
        return g * F[2]

    W = {}
    for bits in product(range(2), repeat=3):
        work = [sorted((high(bits, r) for r in row), reverse=True) for row in rows]
        for a in range(level, 5):
            values = sorted(core.band(row, a) for row in work)
            W[bits, a, False] = values[-1]
            W[bits, a, True] = (9 * sum(values[:6]) - lost * values[0]) / (54 - lost)
    pure = {}
    for a in range(1, 5):
        size = 2 ** (4 - max(level, a))
        values = [
            sum(
                sorted(
                    (((1 - h) * (1 - b) - g) * (1 - c) for h, b, c, g, s in row),
                    reverse=True,
                )[:size],
                Q(),
            )
            / size
            for row in rows
        ]
        pure[a, False] = max(values)
        pure[a, True] = (9 * sum(values) - lost * min(values)) / (81 - lost)
    credits = [sum((r[4] for r in row), Q()) for row in rows]
    return tuple(zip(*H)), W, pure, (9 * sum(credits) - lost * max(credits)) / 3888


@cache
def envelope(z, level, u, caps, code):
    if z >= 3:
        return ((Q(),) * 4,) * 2, {}, {}, Q()
    choices = [
        one(z, level, u, caps, (*code[7:], k)) for k in (range(3) if z == 1 else (0,))
    ]
    assert all(t[0] == choices[0][0] for t in choices)

    def largest(i):
        return {key: max(t[i][key] for t in choices) for key in choices[0][i]}

    return choices[0][0], largest(1), largest(2), min(t[3] for t in choices)


def run(tag, B, source=None, display=None):
    para = tuple(map(int, tag))
    code = (1, 0, 1, 1, 0, 0, 0, *para)
    core.factors = lambda z, l, u, caps, code: envelope(z, l, u, caps, code)[:3]
    core.allowed = allowed
    with gzip.open(here / ((source or tag) + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    n, old = core.check(code, "555T", None, cert, B, jobs)
    weight = 0
    credit = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, l, u, d, e, f, order = k
            weight += v
            credit += v * envelope(z, l, u, (d, e, f), code)[3]
    extra = credit * 10**15 // weight
    print(display or tag, n, old, extra, old + extra, flush=True)
    assert old + extra > 0
    envelope.cache_clear()
    physical.cache_clear()


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    print("case tests base credit total")

    suffixes = ["".join(t) for t in product("01", "01", "012")]
    manifest = {label: label for label in ("41323", "43323", "49323", "60323")}
    for suffix in suffixes:
        manifest["00" + suffix] = "00102"
        manifest["20" + suffix] = "20" + suffix
    assert len(manifest) == 28 and {p.stem for p in here.glob("*.gz")} == set(
        manifest.values()
    )
    for tag in sorted(manifest):
        run(tag, B, manifest[tag])
