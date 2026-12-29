"""Test a small-parity 420 in F with the two possibilities at 198."""

import gzip
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev

n, core = prev.n, prev.core
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 3, 1)


def allowed(m, r, params, tag, cut):
    if m == 420:
        return bool(r % 2)
    if m == 198 and tag != "U":
        return (r % 6 == 4) == (tag == "Y")
    return prev.allowed(m, r, params, tag, cut)


def run(tag, B):
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in keys}
    tests, margin = core.check(code, "555T", tag, cert, B, jobs)
    print(tag, tests, margin, flush=True)
    assert (margin > 0) == (tag != "U")


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    assert {p.stem for p in here.glob("*.gz")} == set("UNY")
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = prev.physical
    core.factors = lambda *args: prev.terms(*args)[:3]
    core.allowed = allowed
    print("case tests margin")
    for tag in "UNY":
        run(tag, B)
