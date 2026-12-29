"""Compare positions for 198, 112 and other labels when 270 lies in R1 and 420 in R0."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev

n, core = prev.n, prev.core
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1)


Q = prev.Q


def allowed(m, r, params, unused, cut):
    tag = params[-2]
    z = r % 3 + 3*(r % 2)
    if m == 112 and tag != "N":
        return r % 2 == 1 if tag == "112-0" else r % 4 == 2 if tag == "112-7" else r % 2 == 0
    if tag not in ("N", "112-0", "112-7"):
        order = ["336-1", "330-1", "396-1"]
        if str(m)+"-1" in order[:order.index(tag)+1]:
            return (z == 1) == (str(m)+"-1" != tag)
    if m == 420:
        return r % 12 == 0
    if m == 270:
        return r % 6 == 4
    if m == 198:
        return (r % 6 == 4) == (tag != "N")
    return prev.allowed(m, r, params[:-2], unused, cut)


def physical(z, q, j, caps, params):
    d, e, f = caps
    y = params[-1]
    L = 208 + 240*(z == 0) + (40 + 200*z)*(q % 2) + 200*(q % 4 == 1) + 200*(z == 1 and j == y)
    b = (q % 2 == 0) + z + int(z == 1 and j % 3 == 0)
    H = Q(max(0, min(800, L)-d), 1000-d)
    U = Q(max(0, 1000*b - 7*e), 7*(1000-e))
    V = Q(max(0, 1000*(1+z) - 11*f), 11*(1000-f))
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    n = 1 + z + int(not z and q % 2 == 0)
    delta = Q(max(0, 1000*(b+n) - 7*e), 7*(1000-e)) - U
    off = 2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)
    J = max(Q(), 1 - H - off*v5) * delta
    assert 0 <= J <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, J, Q()


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = lambda *args: prev.terms(*args)[:3]
    core.allowed = allowed
    for tag in ("N", "112-0", "112-7", "336-1", "330-1", "396-1"):
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        for y in range(2):
            c = (*code, tag, y)
            keys = {core.request(k, c, "555T") for k, v in cert if k[0] == "p"}
            assert all(strip == 0 for _, strip, _ in keys)
            jobs = {k: core.evaluate(k) for k in keys}
            tests, margin = core.check(c, "555T", None, cert, B, jobs)
            print(tag, y, tests, margin)
            assert margin > 0
