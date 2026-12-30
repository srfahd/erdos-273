"""Six placements with 150 on 02 and 210 throughout region 1."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from fourTwo import check as base
from six import check as six
from together.price import paired, price

core, b, cut, Q = base.core, base.b, base.cut, six.Q
initial = (250, 270, 378, 330)
later = (198, 396)
tags = tuple("omit-" + str(m) for m in initial + later)
original_cell = six.cell


def code_for(tag):
    code = base.code_for("111-02-0123")
    return code[:-2] + (int(tag.split("-")[1]),) + code[-2:]


def allowed(m, r, code, u, c):
    label = code[-3]
    if m == label:
        return r % 2 == 1 if label in (250, 270) else r % 6 != 4
    if label in (330,378)+later:
        if m == 250:
            return r % 2 == 0
        if m == 270:
            return r % 6 in (0, 4)
        if label in later and m == 330:
            return r % 6 == 4
    return base.allowed(m, r, code[:-3] + code[-2:], u, c)


def position(z, q, j, k, params):
    marked = params[3] in later
    length, h, (c, e) = base.position(z, q, j, k, params[:3] + params[-2:])
    assert e == z
    return length + 8*int(params[3] in (330,378)+later), h, c, int(z and marked)


@cache
def cell(z, caps, length, h, c, r):
    grouped = int(z and paired(caps[1]))
    return original_cell(grouped, caps, length, h, c, z-grouped, r)


@cache
def envelope(z, l, u, caps, code):
    if z >= 3:
        return ((Q(),)*4,)*2, {}, {}, Q()
    bands, high, pure, credit = six.one(z, l, u, caps, code[7:], 9)
    if l == 4:
        bands = tuple(row[:2] + (row[3],)*2 for row in bands)
    return bands, high, pure, credit


def install():
    base.install()
    six.positions = position
    six.cell = cell
    b.envelope = envelope
    core.factors = lambda z,l,u,caps,code: envelope(z,l,u,caps,code)[:3]
    core.allowed = allowed


def run(tag, bounds):
    code = code_for(tag)
    cert = json.load(gzip.open(here / (tag + ".gz")))
    keys = [(k, v) for k, v in cert if k[0] == "p"]
    req = [base.request(k, code, cut) for k, v in keys]
    jobs = {r:price(r) for r in set(req)}
    count, val = core.check(code, cut, None, cert, bounds, jobs)
    weight = sum(v for k, v in keys)
    credit = sum(v * envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    grouped = sum(210 not in absent and paired(job[1][1]) for absent,depths,job in req)
    price.cache_clear()
    base.prev.price.cache_clear()
    return tag, count, grouped, val, extra, val+extra


def verify(setup=install):
    assert sys.argv[3:] in (["--fast"], ["--signed"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    setup()
    bounds = core.revised(note, update)
    assert {p.stem for p in here.glob("*.gz")} == set(tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        result = run(tag, bounds)
        print(*result, flush=True)
        assert result[-1] > 0


if __name__ == "__main__":
    verify()
