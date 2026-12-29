"""The common digit of 70, 210 and 420 with ordinary rank-zero discounts."""

from pathlib import Path
from functools import cache
from collections import Counter
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from product420 import check as prod
from bundle import special

core, n, Q = prod.core, prod.n, prod.Q
prev = prod.trial.prev
names = ("10",)


def allowed(m, r, code, unused, cut):
    z, h = code[-2:]
    if m == 420:
        return r % 6 == 4*z and r // 2 % 2 == h
    return prev.allowed(m, r, prod.base[:12], None, cut)


@cache
def physical(z, q, j, caps, params):
    location, half = params
    d, e, f = caps
    H, U, V = prev.physical(z, q, j, caps, prod.base[7:12])[:3]
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0))
    targets = 1 + z + int(z == location and q % 2 == half)
    off = 2 + int(z == 1 and q % 2 == 0) - int(q % 4 == 1)
    v = Q(200, 1000 - d)
    bigger = Q(max(0, 1000*min(6, b+targets) - 7*e), 7*(1000-e))
    J = max(Q(), 1 - H - off*v) * (bigger-U)
    assert 0 <= J <= (1-H-v) * (1-U-Q(1000,7*(1000-e)))
    return H, U, V, J, Q()


@cache
def factors(z, level, r, caps, code):
    if z >= 3:
        return prev.u.zeros, {}, {}
    return n.one(z, level, r, caps, code[-2:])[:3]


def group_for(z, level, r, e, location, half):
    if z >= 3 or 7*(1000-e) < 2000:
        return ()
    active = (70, 210) if z else (70,)
    if (z == location and level >= 2 and r % 2 == half
        and 7*(1000-e) >= (len(active)+1)*1000):
        return active+(420,)
    return active if z else ()


def request(key, code, cut):
    _, z, level, r, d, e, f, order = key
    original, strip, delta = prod.trial.u.request(key, code, cut)
    assert not strip and not delta
    return original, group_for(z, level, r, e, *code[-2:])


@cache
def prices(req):
    original, group = req
    if group:
        return special(original, group)
    return core.evaluate((original, 0, Q()))


def install():
    core.allowed = allowed
    core.factors = factors
    core.request = request
    n.physical = physical


def run(tag, B):
    code = (*prod.base[:7], *map(int, tag))
    with gzip.open(here / (tag + ".gz")) as stream:
        cert = json.load(stream)
    keys = [request(k, code, "555T") for k, v in cert if k[0] == "p"]
    jobs = {k: prices(k) for k in set(keys)}
    tests, margin = core.check(code, "555T", None, cert, B, jobs)
    groups = Counter(len(g) for k, g in keys)
    print(tag, tests, groups[2], groups[3], margin, flush=True)
    assert margin > 0


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests double triple margin")
    for tag in names:
        run(tag, B)
