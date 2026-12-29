"""One comparison with 210 in R0 and 270 in R1."""

from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from ninth555T import check as nth

core = nth.core
baseline = nth.widths
# Omit physical contributions from 88, 112, 198 and 396.
free = (4, 8, 3, 2, 3)
code = (1, 0, 1, 1, 0, 0, 0, *free)
orbits = [(k, t) for k in range(3) for t in (0, 1, 2, k + 3)]


def allowed(m, r, *args):
    if m == 112:
        return True
    if m == 270:
        return r % 6 == 4
    return nth.allowed(m, r, code, None, "555T")


def widths(z, q, j, params):
    k, t = params
    length, b, c = baseline(z, q, j, (*free, k))
    length -= 200 * (z == 0 and j == 0)
    length += 200 * (z == 1 and j == t)
    return length, b, c


@cache
def envelope(z, level, u, caps, unused):
    if z >= 3:
        return ((Q(),) * 4,) * 2, {}, {}
    choices = [
        nth.one(z, level, u, caps, pair)
        for pair in (orbits if z == 1 else [(0, 0)])
    ]
    assert all(t[0] == choices[0][0] for t in choices)

    def largest(i):
        return {key: max(t[i][key] for t in choices) for key in choices[0][i]}

    # No separate intersection credit.
    return choices[0][0], largest(1), largest(2)


def install():
    nth.widths = widths
    nth.physical.cache_clear()
    core.factors = envelope
    core.allowed = allowed


def run(B):
    install()
    with gzip.open(here / "111.gz") as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    n, margin = core.check(code, "555T", None, cert, B, jobs)
    print("tests", n, "margin", margin)
    assert margin > 0
    print("PASS")


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    run(B)
