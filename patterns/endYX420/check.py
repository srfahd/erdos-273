"""The two binary quarters against the two locations of the ninth of 270."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from product420 import check as prod
from yxfixed import check as prev

n, core, Q = prev.n, prev.core, prev.Q
names = ("00", "02", "10", "12")


def allowed(m, r, code, unused, cut):
    if m == 112:
        return r % 16 == 0
    if m == 88:
        return r % 8 == 2 * code[-2]
    return prev.allowed(m, r, code, len(prev.chain), cut)


def physical(z, q, j, caps, params):
    e, y, k, union = params
    L, b, c = prod.lengths(z, q, j, "N" + str(e) + "q", k)
    L += 200 * int(z == 1 and j == y)
    return prod.cell(z, q % 2 == 0, L, b, c, caps, union, True, q % 4 == 1)


@cache
def envelope(z, level, r, caps, code):
    if z >= 3:
        return prev.trial.u.zeros, {}, {}, Q()
    e, y = code[-2:]
    ks = (0, 1, 2, y + 3) if z == 1 else (0,)
    union = prod.refined(z, level, r)
    options = [n.one(z, level, r, caps, (e, y, k, union)) for k in ks]
    assert all(t[0] == options[0][0] for t in options)

    def largest(i):
        return {key: max(t[i][key] for t in options) for key in options[0][i]}

    return options[0][0], largest(1), largest(2), min(t[3] for t in options)


def run(tag, B):
    y, e = map(int, tag)
    code = (*prev.base, e, y)
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [prev.request(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: prod.prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    weight = active = 0
    credit = Q()
    for k, v in cert:
        if k[0] == "p":
            _, z, level, r, d, a, f, order = k
            weight += v
            saving = envelope(z, level, r, (d, a, f), code)[3]
            credit += v * saving
            active += saving > 0
    extra = credit * 10**15 // weight
    print(tag, tests, sum(r[1] is not None for r in keys), active, margin, extra, margin + extra, flush=True)
    assert margin + extra > 0


def install():
    core.allowed = allowed
    core.request = prev.request
    core.factors = lambda *args: envelope(*args)[:3]
    n.physical = physical


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests union active base credit total")
    for tag in names:
        run(tag, B)
