"""Test direct reuse of the 555T distinct-digit weights on full large regions."""

from functools import cache
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from unionR1L import check as prev
from agree.confirm import cuts

core = prev.core
original = core.allowed
tags = ("111E", "111D")


def allowed(m, r, code, unused, cut):
    if m in (108, 162, 486, 96, 192, 256):
        return original(m, r, code[:7], None, cut)
    return prev.allowed(m, r, code, None, cut)


@cache
def price(k):
    return prev.union(k)


def verify(tag, cut, B):
    code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, " ABCDE".index(tag[3]))
    with gzip.open(prev.here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = {prev.query(k, code, cut) for k, v in cert if k[0] == "p"}
    jobs = {k: price(k) for k in keys}
    return core.check(code, cut, None, cert, B, jobs)


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    prev.n.physical = prev.physical
    core.factors = prev.factors
    core.allowed = allowed
    core.request = prev.query
    full = sorted(c for c in cuts() if all(core.domain(c)[z][0] == core.domain("555T")[z][0]
                                           for z in (0, 1)))
    print("full", len(full), "skipped", sorted(cuts() - set(full)), flush=True)
    print("geometry suffix tests floor", flush=True)
    for cut in full:
        for tag in tags:
            print(cut, tag, *verify(tag, cut, B), flush=True)
