"""Shared digit with 100 and two targets in the half of 28."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
sys.path.insert(0, str(here.parent / "group420"))
from group420 import check as group
from odd270T import check as prev

n, core, Q = prev.n, prev.core, prev.Q


def allowed(m, r, code, unused, cut):
    if m in (198,330,396):
        return r % 6 == 4
    if m == 270:
        return r % 6 == 0
    if m == 112:
        return r % 16 == 0
    return group.allowed(m, r, code, None, cut)


def physical(z, q, j, caps, params):
    L = (
        208
        + 240 * (z == 0)
        + (40 + 200 * z) * (q % 2)
        + 200 * (q % 4 == 1)
        + 200 * (z == 0 and j == 0)
    )
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0)) + (q == 0)
    c = 1 + z
    count = 1 + z + int(z == 0 and q % 2 == 0)
    H, U, V, J, _ = prev.cell(z, q, L, b, c, caps, count)
    d, e, f = caps
    assert b + count <= 6
    credit = Q()
    if q % 2 and L >= d:
        credit = Q(40, 1000 - d) * (Q(max(0, (b + count) * 1000 - 7 * e), 7 * (1000 - e)) - U)
    return H, U, V, J, credit


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == {"Z"}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    prev.install()
    core.request = group.request
    n.physical = physical
    core.allowed = allowed
    print("case tests active base credit total")
    tag = "Z"
    code = (*prev.prev.code[:7], 0, 0)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    jobs = {k: group.prices(k) for k in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    weight = active = 0
    saving = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, level, r, d, e, f, order = k
            weight += v
            value = prev.prev.prev.terms(z, level, r, (d, e, f), code)[3]
            active += value > 0
            saving += v * value
    extra = saving * 10**15 // weight
    print(tag, tests, active, margin, extra, margin + extra)
    assert margin + extra > 0
