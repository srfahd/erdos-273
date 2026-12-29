"""Final addresses when 420 is on the half of 60 and 270 is in R1."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd270T import check as prev

n, core = prev.n, prev.core
names = ("A", "0", "1", "2", "3")


def allowed(m, r, code, unused, cut):
    tag = code[7]
    if m == 330:
        return (r % 6 == 4) == (tag != "A")
    if tag != "A":
        if m == 112:
            return r % 16 == 0
        if m == 88:
            return r % 8 == 2*int(tag)
    return prev.allowed(m, r, (*code[:7], "10Y"), None, cut)


def physical(z, q, j, caps, params):
    tag, y = params
    L = 208 + 240*(z == 0) + (40 + 200*z)*(q % 2) + 200*(q % 4 == 1) + 200*(z == 1 and j == y)
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0))
    c = 1 + z
    if tag != "A":
        b += int(q == 0)
        c += int(q % 4 == int(tag))
    count = 1 + z + z*(q % 2)
    assert b + count <= 6
    return prev.cell(z, q, L, b, c, caps, count)


def install():
    prev.install()
    core.allowed = allowed
    n.physical = physical


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case ninth tests margin")
    for tag in names:
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        for y in range(2):
            code = (*prev.prev.code[:7], tag, y)
            keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
            assert all(strip == 0 for _, strip, _ in keys)
            jobs = {k: core.evaluate(k) for k in keys}
            tests, margin = core.check(code, "555T", None, cert, B, jobs)
            print(tag, y, tests, margin, flush=True)
            assert margin > 0
