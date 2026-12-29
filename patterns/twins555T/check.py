"""Thinning one of the two targets on a single half in region 1."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from unionR1L import check as u

n, core, Q = u.n, u.core, u.Q
names = [f"{i:04b}" for i in range(16)]


def allowed(m, r, code, unused, cut):
    return u.allowed(m, r, (*code[:10], 0), unused, cut)


@cache
def physical(z, q, j, caps, params):
    s, h, p, omit = params
    d, e, f = caps
    H, U, V, _, _ = u.physical(z, q, j, caps, (s, h, p, 0))
    b = int(q % 2 == 0) + z
    count = 1 + int(z == 1 and q % 2 != omit)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    bigger = Q(max(0, 1000 * (b + count) - 7 * e), 7 * (1000 - e))
    joint = max(Q(), 1 - H - (2 + z) * v5) * (bigger - U)
    assert 0 <= joint <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, joint, Q()


def run(tag, B):
    code = (1, 0, 1, 1, 0, 0, 0, *map(int, tag))
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    # Prices can be shared across regions. Give every test its own lookup key.
    def key(k, code, cut):
        original = u.request(k, code, cut)
        _, z, level, r = k[:4]
        return original, z == 1 and level > 1 and r % 2 == code[-1]

    local = {}
    for k, v in cert:
        if k[0] == "p":
            req, omit = key(k, code, "555T")
            local[req, omit] = jobs[req] | ({70: 0} if omit else {})
    try:
        core.request = key
        tests, margin = core.check(code, "555T", None, cert, B, local)
    finally:
        core.request = u.request
    print(tag, tests, margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert set(names) == {p.stem for p in here.glob("*.gz")}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = u.factors
    core.allowed = allowed
    print("case tests margin")
    for tag in names:
        run(tag, B)
