"""The digit at 330 when 420 is with 30 and 100 differs from G."""

from pathlib import Path
from functools import cache
from collections import Counter
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from product420 import check as prod
from finishNG.combined import special
from group420.bundle import special as pair

core, n, Q = prod.core, prod.n, prod.Q
prev = prod.trial.prev
names = ("G", "A", "B", "X0", "X1", "X2", "X3")


def allowed(m, r, code, unused, cut):
    tag = code[7]
    if m == 420:
        return r % 12 == 0
    if m == 330:
        return r % 6 == 4
    if m == 270:
        return r % 6 == 0
    if m == 112:
        return r % 16 == 0
    if m in (198, 396):
        return r % 6 == 4
    if m == 88 and tag.startswith("X"):
        return r % 8 == 2 * int(tag[-1])
    return prev.allowed(m, r, prod.base[:12], None, cut)


@cache
def physical(z, q, j, caps, params):
    d, e, f = caps
    tag = params
    L = (
        208
        + 240 * (z == 0)
        + (40 + 200 * z) * (q % 2)
        + 200 * (q % 4 == 1)
        + 200 * (z == 0 and j == 0)
    )
    H = Q(max(0, min(800, L) - d), 1000 - d)
    c = 1 + z + int(tag.startswith("X") and q % 4 == int(tag[-1]))
    V = Q(max(0, 1000 * c - 11 * f), 11 * (1000 - f))
    b = int(q % 2 == 0) + (q == 0) + z * (1 + (j % 3 == 0))
    U = Q(max(0, 1000 * b - 7 * e), 7 * (1000 - e))
    targets = 1 + z + int(z == 0 and q % 2 == 0)
    off = 2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1) - Q(q % 4 == 3, 5)
    v = Q(200, 1000 - d)
    bigger = Q(max(0, 1000 * min(6, b + targets) - 7 * e), 7 * (1000 - e))
    J = max(Q(), 1 - H - off * v) * (bigger - U)
    assert 0 <= J <= (1 - H - v) * (1 - U - Q(1000, 7 * (1000 - e)))
    return H, U, V, J, Q()


@cache
def factors(z, level, r, caps, code):
    if z >= 3:
        return prev.u.zeros, {}, {}
    return n.one(z, level, r, caps, code[7])[:3]


def group_for(z, level, r, e, f, tag):
    if z == 0 and level >= 2 and r % 2 == 0 and 2000 <= 7 * (1000 - e):
        return (70, 420)
    if z != 1:
        return ()
    g = (70, 210)
    while len(g) >= 2:
        if tag == "G" and Q(1000 * len(g), 7 * (1000 - e)) + Q(1000, 11 * (1000 - f)) <= 1:
            return g + (330,)
        if 1000 * len(g) <= 7 * (1000 - e):
            return g
        g = g[:-1]
    return ()


def request(key, code, cut):
    _, z, level, r, d, e, f, order = key
    original, strip, delta = prod.trial.u.request(key, code, cut)
    assert not strip and not delta
    tag = code[7]
    omit = z == 1 and (
        (tag == "A" and level >= 2 and r % 2 == 1)
        or (tag.startswith("B") and level == 3 and r == 1)
    )
    if tag.startswith("X") and z == 1 and level >= 2 and r % 2 == 1:
        labels = (10, 250, 100, 60) + ((40,) if level == 3 and r == 1 else ())
        from math import gcd

        if d <= sum(1000 // gcd(m, 125) for m in labels):
            assert tuple(order[: len(labels)]) == labels
            return original, (), False, True
    return original, group_for(z, level, r, e, f, tag), omit, False


@cache
def prices(req):
    original, group, omit, strip = req
    if strip:
        return shorten(original)
    if group == (70, 420):
        assert not omit
        return pair(original, group)
    raw = special(original, group) if group else core.evaluate((original, 0, Q()))
    assert not (omit and 330 in group)
    return raw | {330: 0} if omit else raw


def shorten(req):
    from row270.sieve import activities, strips, experiment
    from math import lcm

    shape, caps, order, D = req
    scale = lcm(*(x.denominator for line in D for x in line))
    events = []
    for mass, active in activities(shape):
        assert mass > 0 and active[330] == (1, 0, 1)
        events.append((mass * scale, active | {330: (2, 0, 1)}))
    for b, a, mass, active in strips(shape):
        if D[b][a]:
            events.append((-mass * int(D[b][a] * scale), active))
    altered = experiment(caps, 5, 0)(order, events)
    full = core.evaluate((req, 0, Q()))
    assert all(v >= 0 for v in altered.values())
    return {m: (3 * full[m] * scale + altered[m] + 4 * scale - 1) // (4 * scale) for m in full}


def install():
    core.allowed = allowed
    core.factors = factors
    core.request = request
    n.physical = physical


def run(tag, B):
    code = (*prod.base[:7], tag)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [request(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print(
        tag,
        tests,
        sum(bool(g) for k, g, u, s in keys),
        sum(330 in g for k, g, u, s in keys),
        sum(u for k, g, u, s in keys),
        sum(s for k, g, u, s in keys),
        margin,
        flush=True,
    )
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests grouped with330 deleted shortened margin")
    for tag in names:
        run(tag, B)
