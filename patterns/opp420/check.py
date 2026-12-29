"""Binary locations of 112 given the digit and half of 420."""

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
names = tuple(s + t for s in ("00", "10", "11") for t in "SH")


def allowed(m, r, code, unused, cut):
    z, h, tag = code[-3:]
    if m == 420:
        return r % 6 == 4 * z and r % 4 == 2 * h
    if m == 112:
        if tag == "S":
            return r % 2 == 1
        assert tag == "H"
        return r % 4 == 2
    return prev.allowed(m, r, base, None, cut)


def physical(z, q, j, caps, params):
    s, h, tag = params
    d, e, f = caps
    H, U, V, _, _ = prev.physical(z, q, j, caps, base[7:])
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0))
    a = 1 + z + int(z == s and q % 2 == h)
    w = Q(max(0, 1000 * min(6, a + b) - 7 * e), 7 * (1000 - e))
    off = (2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)) * v5
    J = max(Q(), 1 - H - off) * (w - U)
    assert 0 <= J <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, J, Q()


def factors(z, level, r, caps, code):
    if z >= 3:
        return prev.u.zeros, {}, {}
    return n.one(z, level, r, caps, code[-3:])[:3]


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = factors
    core.allowed = allowed
    print("case tests margin")
    for tag in names:
        code = (*base, int(tag[0]), int(tag[1]), tag[2])
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
        assert all(strip == 0 for _, strip, _ in keys)
        jobs = {k: core.evaluate(k) for k in keys}
        tests, margin = core.check(code, "555T", None, cert, B, jobs)
        print(tag, tests, margin, flush=True)
        assert margin > 0
