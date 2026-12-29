"""Separate the two possibilities for 100 at the common digit in 555T."""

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
names = [a + "-" + b for b in "BAF" for a in ("GT", "NG")]


def allowed(m, r, code, unused, cut):
    if m == 198:
        return True
    return u.allowed(m, r, code[:-1], unused, cut)


@cache
def physical(z, q, j, caps, params):
    s, h, p, branch, match = params
    d, e, f = caps
    H, U, V, _, _ = u.physical(z, q, j, caps, (s, h, p, branch))
    L = (
        200
        + 240 * (z == 0)
        + 8 * (branch >= 2)
        + 40 * (q % 2 == 1)
        + 200 * (q % 4 == 1)
        + 200 * (z == 1 and q % 2 == 1)
    )
    assert H == Q(max(0, L - d), 1000 - d)
    b = int(q % 2 == 0) + z + int(z == 1 and branch == 3 and j % 3 == 0)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    bigger = Q(max(0, 1000 * (b + 1 + z) - 7 * e), 7 * (1000 - e))
    outside = (2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)) * v5
    if not match and q % 4 == 3:
        outside -= v5 / 5
    assert v5 <= outside
    joint = max(Q(), 1 - H - outside) * (bigger - U)
    assert 0 <= joint <= (1 - H - v5) * (1 - U - v7)
    saving = v5 / 5 * (bigger - U) if match and q % 2 and L >= d else Q()
    return H, U, V, joint, saving


@cache
def terms(z, level, r, caps, code):
    if z >= 3:
        return u.zeros, {}, {}, Q()
    return n.one(z, level, r, caps, code[7:])


def run(tag, B):
    branch = " ABF".index(tag[-1])
    code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, branch, int(tag.startswith("GT")))
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, base = core.check(code, "555T", None, cert, B, jobs)
    weight = active = 0
    saving = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, level, r, d, e, f, order = k
            weight += v
            credit = terms(z, level, r, (d, e, f), code)[3]
            active += credit > 0
            saving += v * credit
    extra = saving * 10**15 // weight
    print(tag, tests, active, base, extra, base + extra, flush=True)
    assert (base + extra > 0) == tag.endswith("B")


if __name__ == "__main__":
    assert set(names) == {p.stem for p in here.glob("*.gz")}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = lambda *args: terms(*args)[:3]
    core.allowed = allowed
    print("case tests active base credit total")
    for tag in names:
        run(tag, B)
