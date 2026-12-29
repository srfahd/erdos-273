"""Exclude a small destination at 270 when 420 is in the progression of 30."""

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
    if m == 420:
        return r % 12 == 0
    if m == 270:
        return r % 2 == 1
    return prev.allowed(m, r, params, unused, cut)


def physical(z, q, j, caps, params):
    d, e, f = caps
    H, U, V, J, saving = prev.physical(z, q, j, caps, params)
    if z == 0 and q % 2 == 0:
        v5 = Q(200, 1000 - d)
        v7 = Q(1000, 7 * (1000 - e))
        delta = Q(max(0, 3000 - 7 * e), 7 * (1000 - e)) - U
        J = max(Q(), 1 - H - 2 * v5) * delta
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
    with gzip.open(here / "S.gz") as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print("tests", tests, "margin", margin)
    assert margin > 0
