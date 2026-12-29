"""Locate 126 and test single omissions when 250 is not on the large parity."""

import gzip
import json
import sys
from functools import cache
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev

n, u, core, Q = prev.n, prev.u, prev.core, prev.Q
targets = (126, 198, 112, 330, 336, 378, 396, 462)
base = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0)


def allowed(m, r, code, target, cut):
    z = r % 3 + 3 * (r % 2)
    if m == target:
        return bool(r % 2) if target == 112 else z != 1
    if m == 126 or (m == 198 and target != 126):
        return z == 1
    return prev.allowed(m, r, base, None, cut)


@cache
def physical(z, q, j, caps, use126):
    H, _, V, _, _ = prev.physical(z, q, j, caps, base[7:])
    d, e, f = caps
    b = int(q % 2 == 0) + z + int(use126 and z == 1 and j % 3 == 0)
    loss = lambda a: Q(max(0, 1000 * a - 7 * e), 7 * (1000 - e))
    U = loss(b)
    outside = 400 + 200 * (z == 1 and q % 2 == 0) - 200 * (q % 4 == 1) - 40 * (q % 4 == 3)
    J = max(Q(), 1 - H - Q(outside, 1000 - d)) * (loss(b + 1 + z) - U)
    assert 0 <= J <= (1 - H - Q(200, 1000 - d)) * (1 - U - Q(1000, 7 * (1000 - e)))
    return H, U, V, J, Q()


@cache
def factors(z, level, r, caps, code):
    if z >= 3:
        return u.zeros, {}, {}
    return n.one(z, level, r, caps, code[-1])[:3]


def run(target, B):
    code = (*base, target != 126)
    with gzip.open(here / f"{target}.gz") as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, margin = core.check(code, "555T", target, cert, B, jobs)
    print(target, tests, margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    assert {p.stem for p in here.glob("*.gz")} == set(map(str, targets))
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = factors
    core.allowed = allowed
    print("target tests margin")
    for t in targets:
        run(t, B)
