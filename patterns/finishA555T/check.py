"""Exclude NG-A using physical eighths, ninths and the product correction."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from need126L import check as prev

n, core, Q = prev.n, prev.core, prev.Q
preliminary = {"P": "48323", "X1": "18323", "X3": "38323"}
names = [*preliminary, "41323", "43323"]
for e in "02":
    names.append(e + "0313")
    names.extend(f"{e}0{a}0{t}" for a in range(2) for t in range(3))


def code_for(tag):
    return (*prev.base[:7], *map(int, preliminary.get(tag, tag)))


def widths(z, q, j, params):
    e, o, a, h, t, k = params
    L = (
        200
        + 240 * (z == 0)
        + 40 * (q % 2 == 1)
        + 200 * (q % 4 == 1)
        + 200 * (z == 1 and q % 2 == 1)
        + 200 * (o < 8 and z == 0 and j == 0)
    )
    b = int(q % 2 == 0) + (q == o) + z * (1 + (j % 3 == 0) + (j == k))
    c = 1 + (q % 4 == e) + z * (1 + (j % 3 == a) + (q % 2 == h and j % 3 == t))
    assert 0 <= b <= 5 and 1 <= c <= 6
    return L, b, c


def allowed(m, r, code, unused, cut):
    z = r % 3 + 3 * (r % 2)
    q = r // 2
    e, o, a, h, t = code[7:]
    if m == 88:
        return r % 2 == 0 and (e == 4 or q % 4 == e)
    if m == 112:
        return r % 2 == 0 and (o == 8 or q % 8 == o)
    if m == 270:
        if o < 8:
            return z == 0
        return z != 0 if e == 4 else True
    if m == 396:
        return z == 1 and (h == 2 or q % 2 == h)
    if m in (126, 198, 330, 336, 378, 462):
        return z == 1
    return prev.prev.allowed(m, r, prev.base, None, cut)


@cache
def physical(z, q, j, caps, params):
    L, b, c = widths(z, q, j, params)
    d, e, f = caps

    def loss(p, count, cap):
        return Q(max(0, 1000 * count - p * cap), p * (1000 - cap))

    H = Q(max(0, min(800, L) - d), 1000 - d)
    U = loss(7, b, e)
    V = loss(11, c, f)
    v5 = Q(200, 1000 - d)
    quota = 400 + 200 * (z == 1 and q % 2 == 0) - 200 * (q % 4 == 1) - 40 * (q % 4 == 3)
    delta = loss(7, min(6, b + 1 + z), e) - U
    J = max(Q(), 1 - H - Q(quota, 1000 - d)) * delta
    assert 0 <= J <= (1 - H - v5) * (1 - U - Q(1000, 7 * (1000 - e)))
    if params[1] == 8:
        return H, U, V, J, Q()
    budget = max(0, d - L)
    A = Q()
    for i in range(1 + z, 0, -1):
        shorten = min(budget, 160)
        budget -= shorten
        A += Q(200 - shorten, 1000 - d) * (loss(7, b + i, e) - loss(7, b + i - 1, e))
    C = z * v5 * (loss(11, c + 1, f) - V)
    return H, U, V, J, (1 - H) * U * V + V * A + U * C


def run(tag, B):
    code = code_for(tag)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    weight = 0
    credit = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, level, r, d, e, f, order = k
            weight += v
            credit += v * n.envelope(z, level, r, (d, e, f), code)[3]
    extra = credit * 10**15 // weight
    print(tag, tests, margin, extra, margin + extra, flush=True)
    assert margin + extra > 0
    n.envelope.cache_clear()
    physical.cache_clear()


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = lambda *args: n.envelope(*args)[:3]
    core.allowed = allowed
    print("case tests base credit total")
    for tag in names:
        run(tag, B)
