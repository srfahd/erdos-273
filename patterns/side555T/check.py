"""The quarter of 40 and the remaining relative binary orientations."""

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
collision = ["Q" + f"{i:03b}" for i in range(7)] + ["Q111" + j for j in "ABF"]
other = ["S" + f"{i:03b}" for i in range(6)] + [
    "S110" + j for j in ("A", "B", "C", "D0", "D7", "E0", "E7")
]
trials = ["T111" + j for j in "ABF"]


def allowed(m, r, code, unused, cut):
    if m == 270 and code[12] != 9:
        return (r % 6 == 0) == (code[12] == 0)
    if m == 198 and code[10] == 6:
        return True
    return u.allowed(m, r, (*code[:10], min(5, code[10])), unused, cut)


@cache
def physical(z, q, j, caps, params):
    s, h, p, branch, collide, location = params
    d, e, f = caps
    H, U, V, _, _ = u.physical(z, q, j, caps, (s, h, p, 3 if branch == 6 else branch))
    if location == z == 0 and j == 0:
        L = 448 + 40 * (q % 2 == p) + 200 * (q % 4 == s) + 200
        H = Q(max(0, min(800, L) - d), 1000 - d)
    b = int(q % 2 == 0) + z + int(z == 1 and branch >= 3 and j % 3 == 0)
    v5 = Q(200, 1000 - d)
    v7 = Q(1000, 7 * (1000 - e))
    bigger = Q(max(0, 1000 * (b + 1 + z) - 7 * e), 7 * (1000 - e))
    off = 2 + int(z == 1 and q % 2 != h and (collide or q % 4 != s))
    joint = max(Q(), 1 - H - off * v5) * (bigger - U)
    if collide and q % 4 == s:
        assert joint == 0
    assert 0 <= joint <= (1 - H - v5) * (1 - U - v7)
    return H, U, V, joint, Q()


def key(k, code, cut):
    _, z, level, r = k[:4]
    omit = bool(code[11]) and z < 2 and level == 3 and r == code[7]
    return u.request(k, code, cut), omit


def run(tag, B):
    branch = " ABCDEF".index(tag[4:5] or " ")
    code = (
        1,
        0,
        1,
        1,
        0,
        0,
        0,
        *map(int, tag[1:4]),
        branch,
        int(tag[0] == "Q"),
        int(tag[5:] or "9"),
    )
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {key(k, code, "555T") for k, v in cert if k[0] == "p"}
    jobs = {}
    for req, omit in keys:
        assert req[1] == 0
        fees = core.evaluate(req)
        jobs[req, omit] = fees | ({70: 0, 210: 0} if omit else {})
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print(tag, tests, margin, flush=True)
    assert (margin > 0) == (tag not in trials), tag


if __name__ == "__main__":
    names = collision + other + trials
    assert set(names) == {p.stem for p in here.glob("*.gz")}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = u.factors
    core.allowed = allowed
    core.request = key
    print("case tests margin")
    for tag in names:
        run(tag, B)
