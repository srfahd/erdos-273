"""Omit the trace in one progression, including its whole physical discount."""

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


@cache
def physical(z, q, j, caps, params):
    m, missing = params[-2:]
    d, e, f = caps
    quarter = missing >= 2
    deleted = (q % 4 == missing - 2) if quarter else (z == missing)
    L = (
        200
        + 240 * (z == 0)
        + 200 * (q % 4 == 1)
        + 200 * (z == 1 and q % 2 == 1)
        + 40 * (q % 2 == 1 and not (deleted and m == 100))
    )
    b = z + int(q % 2 == 0 and not (z == missing and m == 28))
    c = 1 + z
    H = Q(max(0, min(800, L) - d), 1000 - d)
    seven = lambda count: Q(max(0, 1000 * count - 7 * e), 7 * (1000 - e))
    U = seven(b)
    V = Q(max(0, 1000 * c - 11 * f), 11 * (1000 - f))
    off = 2 + int(z == 1 and q % 2 == 0) - int(quarter and q % 4 == 1)
    joint = max(Q(), 1 - H - off * Q(200, 1000 - d)) * (seven(b + 1 + z) - U)
    return H, U, V, joint, Q()


def key(k, code, cut):
    missing = code[-1]
    if missing >= 2:
        _, z, level, r = k[:4]
        omit = z < 2 and level == 3 and r == missing - 2
    else:
        omit = k[1] == missing
    return u.request(k, code, cut), omit


def allowed(m, r, code, unused, cut):
    return u.allowed(m, r, code[:-2], unused, cut)


def run(tag, B):
    m, suffix = tag.split("-")
    m = int(m)
    missing = int(suffix[1]) + 2 if suffix.startswith("Q") else int(suffix)
    code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, m, missing)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {key(k, code, "555T") for k, v in cert if k[0] == "p"}
    prices = {}
    for req, omit in keys:
        assert req[1] == 0
        fees = core.evaluate(req)
        prices[req, omit] = fees | ({m: 0} if omit else {})
    tests, margin = core.check(code, "555T", None, cert, B, prices)
    print(tag, tests, margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    names = [f"{m}-{z}" for m in (28, 100) for z in range(2)]
    names += ["100-Q1", "100-Q3"]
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
