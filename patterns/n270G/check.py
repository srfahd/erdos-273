"""Locations of 198, 330 and 396 when 420 is on the half of 28 in R0."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev
from group420.bundle import special

n, core, Q = prev.n, prev.core, prev.Q
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1)


def allowed(m, r, params, unused, cut):
    if m == 420:
        return r % 12 == 0
    if m == 270:
        return r % 6 == 0
    if m == 198:
        return (r % 6 == 4) == (params[-1] != "N")
    if m == 330 and params[-1] != "N":
        return (r % 6 == 4) == (params[-1] == "C")
    if m == 396 and params[-1] == "C":
        return r % 6 != 4
    if m == 112:
        return r % 16 == 0
    return prev.allowed(m, r, params[:-1], unused, cut)


@cache
def physical(z, q, j, caps, params):
    d, e, f = caps
    L = 208 + 240*(z == 0) + (40 + 200*z)*(q % 2) + 200*(q % 4 == 1) + 200*(z == 0 and j == 0)
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0)) + int(q == 0)
    c = 1 + z
    H = Q(max(0, min(800,L)-d), 1000-d)
    U = Q(max(0, 1000*b-7*e), 7*(1000-e))
    V = Q(max(0, 1000*c-11*f), 11*(1000-f))
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    count = 1 + z + int(not z and q % 2 == 0)
    assert b + count <= 6
    off = 2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)
    bigger = Q(max(0, 1000*(b+count)-7*e), 7*(1000-e))
    J = max(Q(), 1 - H - off*v5) * (bigger - U)
    assert 0 <= J <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, J, Q()


def request(key, params, cut):
    _, z, level, r, d, e, f, order = key
    original, strip, delta = prev.u.request(key, params, cut)
    assert not strip and not delta
    group = ()
    if e <= 714:
        if z == 1:
            group = (70, 210)
        if z == 0 and level >= 2 and r % 2 == 0:
            group = (70, 420)
    return original, group


def evaluate(req):
    original, group = req
    if group:
        return special(original, group)
    return core.evaluate((original, 0, Q()))


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = lambda *args: prev.terms(*args)[:3]
    core.allowed = allowed
    core.request = request
    assert {p.stem for p in here.glob("*.gz")} == {"N", "A", "C"}
    for tag in ("N", "A", "C"):
        c = (*code, tag)
        with gzip.open(here / (tag+".gz")) as stream:
            cert = json.load(stream)
        keys = [request(k, c, "555T") for k, v in cert if k[0] == "p"]
        jobs = {k: evaluate(k) for k in set(keys)}
        tests, margin = core.check(c, "555T", None, cert, B, jobs)
        print(tag, "tests", tests, "double", sum(bool(g) for k,g in keys), "margin", margin)
        assert margin > 0
