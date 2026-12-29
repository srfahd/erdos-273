"""Fix the quarter of 88 and eighth of 112 when 420 is in R0 and 270 in R1."""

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

n, core, Q = prev.n, prev.core, prev.Q
base = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1)


def allowed(m, r, code, unused, cut):
    if m == 420:
        return r % 12 == 0
    if m in (198, 270, 330, 336, 396):
        return r % 6 == 4
    if m == 112:
        return r % 16 == 0
    if m == 88:
        return r % 8 == 2*code[-2]
    return prev.allowed(m, r, code[:-2], unused, cut)


@cache
def physical(z, q, j, caps, params):
    d, e, f = caps
    u, y = params[-2:]
    L = 208 + 240*(z == 0) + (40 + 200*z)*(q % 2) + 200*(q % 4 == 1) + 200*(z == 1 and j == y)
    b = (q % 2 == 0) + z + int(z == 1 and j % 3 == 0) + (q == 0)
    c = 1 + z + int(q % 4 == u)

    def W(i):
        return Q(max(0, 1000*(b+i) - 7*e), 7*(1000-e))

    def Z(i):
        return Q(max(0, 1000*(c+i) - 11*f), 11*(1000-f))

    H = Q(max(0, min(800,L)-d), 1000-d)
    U, V = W(0), Z(0)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    count = 1 + z + int(not z and q % 2 == 0)
    assert b + count <= 6
    off = 2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)
    J = max(Q(), 1 - H - off*v5) * (W(count) - U)
    assert 0 <= J <= (1 - H - v5) * (1 - U - v7)
    budget = max(0, d - L)
    A = Q()
    for i in range(count,0,-1):
        shorten = min(160, budget)
        budget -= shorten
        A += Q(200-shorten, 1000-d) * (W(i)-W(i-1))
    C = z * v5 * (Z(1)-V)
    saving = (1-H)*U*V + A*V + C*U
    return H, U, V, J, saving


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = lambda *args: prev.terms(*args)[:3]
    core.allowed = allowed
    print("quarter ninth tests active base credit total")
    assert {path.stem for path in here.glob("*.gz")} == set("0123")
    for path in sorted(here.glob("*.gz")):
        u = int(path.stem)
        with gzip.open(path) as stream:
            cert = json.load(stream)
        for y in range(2):
            c = (*base, u, y)
            keys = {core.request(k, c, "555T") for k, v in cert if k[0] == "p"}
            assert all(strip == 0 for _, strip, _ in keys)
            jobs = {k: core.evaluate(k) for k in keys}
            tests, margin = core.check(c, "555T", None, cert, B, jobs)
            credit = Q()
            weight = active = 0
            for k, v in cert:
                if k[0] == "p":
                    _, z, level, r, d, e, f, order = k
                    saving = prev.terms(z, level, r, (d,e,f), c)[3]
                    credit += v * saving
                    weight += v
                    active += saving > 0
            extra = credit * 10**15 // weight
            print(u, y, tests, active, margin, extra, margin+extra)
            assert margin+extra > 0
