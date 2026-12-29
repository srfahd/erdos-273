"""Private points of 40 in each large region."""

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
    H, U, V, _, _ = u.physical(z, q, j, caps, (4 if z == omit else s, h, p, 0))
    return H, U, V, Q(), Q()


def key(k, code, cut):
    return u.request(k, code, cut), k[1] == code[-1]


def run(tag, B):
    code = (1, 0, 1, 1, 0, 0, 0, *map(int, tag))
    with gzip.open(here / (tag[-1] + ".gz")) as stream:
        cert = json.load(stream)
    keys = {key(k, code, "555T") for k, v in cert if k[0] == "p"}
    jobs = {}
    for req, omit in keys:
        assert req[1] == 0
        fees = core.evaluate(req)
        jobs[req, omit] = fees | ({40: 0} if omit else {})
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print(tag, tests, margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert {p.stem for p in here.glob("*.gz")} == {"0", "1"}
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
