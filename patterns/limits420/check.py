"""Replay four unsuccessful comparisons in the half of 28 in R1."""

import gzip
import json
import sys
from pathlib import Path
from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from join420R1 import check as trial

core, n, prev, Q = trial.core, trial.n, trial.prev, trial.Q
names = ("Y0", "YX", "N0", "NX")


def allowed(m, r, code, unused, cut):
    if m == 270:
        return (r % 6 == 0) == code[-1]
    return trial.allowed(m, r, code[:-1], unused, cut)


@cache
def physical(z, q, j, caps, params):
    initial = prev.physical(z, q, j, caps, params[:-1])
    if not (z == 0 and j == 0 and params[-1]):
        return initial[:4] + (Q(),)
    d, e, f = caps
    L = 648 + 40 * (q % 2) + 200 * (q % 4 == 1)
    H = Q(max(0, min(800, L) - d), 1000 - d)
    b = int(q % 2 == 0)
    U, V = initial[1:3]
    outside = Q(400 - 200 * (q % 4 == 1), 1000 - d)
    delta = Q(max(0, 1000 * (b + 1) - 7 * e), 7 * (1000 - e)) - U
    return H, U, V, max(Q(), 1 - H - outside) * delta, Q()


@cache
def factors(z, level, r, caps, code):
    if z >= 3:
        return prev.u.zeros, {}, {}
    assert z == 1 or (len(code) == 15 and type(code[-1]) is bool)
    return n.one(z, level, r, caps, (*code[7:12], z == 0 and code[-1]))[:3]


def request(k, code, cut):
    if k[1] == 1:
        return trial.key(k, code[:-1], cut)
    # The last field selects the ninth of 270 in region zero.
    original, strip, delta = trial.u.request(k, code, cut)
    assert not strip and not delta
    return original, None


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = physical
    core.factors = factors
    core.allowed = allowed
    core.request = request
    print("case tests union margin")
    for tag in names:
        code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1, 0, 1 if tag[0] == "Y" else 2, tag[1] == "0")
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        keys = [core.request(k, code, "555T") for k, v in cert if k[0] == "p"]
        jobs = {r: trial.prices(r) for r in set(keys)}
        tests, margin = core.check(code, "555T", None, cert, B, jobs)
        print(tag, tests, sum(r[1] is not None for r in keys), margin, flush=True)
        assert margin < 0
