"""A union over the half of 420 within region 1."""

from fractions import Fraction as Q
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from caseB555T import check as prev
from join420R0.check import prices

n, core, u = prev.n, prev.core, prev.u
names = ("E", "O", "N", "Y")


def allowed(m, r, code, unused, cut):
    if m == 420:
        return r % 6 == 4 and r // 2 % 2 == code[-2]
    if m == 198 and code[-1]:
        return (r % 6 == 4) == (code[-1] == 1)
    return prev.allowed(m, r, code[:-2], unused, cut)


def key(k, code, cut):
    _, z, level, r, d, e, f, order = k
    original, strip, delta = u.request(k, code, cut)
    assert not strip and not delta
    if z == 1 and level >= 2 and r % 2 == code[-2]:
        v = Q(200, 1000 - d)
        U = [
            1 - prev.physical(z, q, 0, (d, e, f), code[7:-2])[0]
            for q in n.columns(level, r)
        ]

        def rows(values):
            return (tuple(core.band(values, a) for a in range(1, 5)),) * 2

        plus = rows(sorted(1 - min(x, 2 * v) for x in U))
        plain = rows(sorted((max(0, x - 2 * v) for x in U), reverse=True))
        return original, (plus, plain)
    return original, None


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    n.physical = prev.physical
    core.factors = lambda z, l, u, caps, code: prev.terms(z, l, u, caps, code[:-2])[:3]
    core.allowed = allowed
    core.request = key
    print("case tests union margin")
    for tag in names:
        code = (
            1,
            0,
            1,
            1,
            0,
            0,
            0,
            1,
            1,
            1,
            3,
            1,
            int(tag != "E"),
            {"N": 2, "Y": 1}.get(tag, 0),
        )
        with gzip.open(here / (tag + ".gz")) as stream:
            cert = json.load(stream)
        keys = [key(k, code, "555T") for k, v in cert if k[0] == "p"]
        jobs = {r: prices(r) for r in set(keys)}
        tests, margin = core.check(code, "555T", None, cert, B, jobs)
        print(tag, tests, sum(r[1] is not None for r in keys), margin, flush=True)
        assert (margin > 0) == (tag in ("N", "Y"))
