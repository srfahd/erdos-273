"""Refine trial E with the address of 198 outside region 1, without fixing 270."""

from pathlib import Path
from functools import cache
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from join420R1 import check as trial

core, n, prev = trial.core, trial.n, trial.prev
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1, 0, 2)
names = ("330", "396", "112", "378", "462", "336", "198", "396b", "88q", "112q")


def allowed(m, r, params, tag, cut):
    if not trial.allowed(m, r, params, None, cut):
        return False
    z = r % 3 + 3 * (r % 2)
    if tag == "330":
        return m != 330 or z != 1
    if m == 330:
        return z == 1
    if tag == "396":
        return m != 396 or z < 2
    if m == 396:
        return z == 3 if tag == "396b" else z >= 3
    if tag == "112":
        return m != 112 or r % 2 == 1
    if m == 112:
        return r % 4 == 2 if tag == "112q" else r % 2 == 0
    for label in (378, 462, 336):
        if tag == str(label):
            return m != label or z != 1
        if m == label:
            return z == 1
    if tag == "198":
        return m != 198 or z != 5
    if tag == "88q":
        return m != 88 or r % 4 == 2
    return True


@cache
def prices(req):
    return trial.prices(req)


def run(tag, B):
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [trial.key(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {r: prices(r) for r in set(keys)}
    tests, margin = core.check(code, "555T", tag, cert, B, jobs)
    print(tag, tests, sum(r[1] is not None for r in keys), margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = prev.physical
    core.factors = lambda z, l, u, caps, params: prev.terms(z, l, u, caps, params[:-2])[:3]
    core.allowed = allowed
    core.request = trial.key
    print("case tests union margin")
    for tag in names:
        run(tag, B)
