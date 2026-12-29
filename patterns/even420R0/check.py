"""Exclude an odd q at 420 in the progression of 30."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev

n, core = prev.n, prev.core
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1)


def allowed(m, r, params, unused, cut):
    if m == 420:
        return r % 12 == 6
    return prev.allowed(m, r, params, unused, cut)


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = prev.physical
    core.factors = lambda *args: prev.terms(*args)[:3]
    core.allowed = allowed
    with gzip.open(here / "O.gz") as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    print("tests", tests, "margin", margin)
    assert margin > 0
