"""Two additional diagnostics with B full and the digit at 5 shared."""
import gzip
import json
from functools import cache
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check
from six import check as six
from together.price import price, paired

core = check.core
original_cell = six.cell


@cache
def cell(z, caps, length, b, counters):
    c, extra = counters
    assert extra == z
    group = int(extra and paired(caps[1]))
    return original_cell(group, caps, length, b, c, extra - group, 0)


@cache
def envelope(z, l, u, caps, code):
    if z >= 3:
        return ((six.Q(),) * 4,) * 2, {}, {}, six.Q()
    bands, high, pure, credit = six.one(z, l, u, caps, code[7:], 9)
    if l == 4:
        bands = tuple(row[:2] + (row[3],) * 2 for row in bands)
    return bands, high, pure, credit


def run(tag, bounds):
    code = check.code_for(tag)
    weight_data = json.load(gzip.open(check.here / (tag + ".gz")))
    keys = [(k,v) for k,v in weight_data if k[0] == "p"]
    req = [check.request(k,code,check.cut) for k,v in keys]
    jobs = {r:price(r) for r in set(req)}
    count,val = core.check(code,check.cut,None,weight_data,bounds,jobs)
    weight = sum(v for k,v in keys)
    credit = sum(v*envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    grouped = sum(210 not in missing and paired(job[1][1]) for missing,depth,job in req)
    return tag,count,grouped,val,extra,val+extra


if __name__ == "__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note, update = map(Path,sys.argv[1:3])
    core.tables(note)
    check.install()
    six.positions = check.position
    six.cell = cell
    check.b.envelope = envelope
    core.factors = lambda z,l,u,caps,code:envelope(z,l,u,caps,code)[:3]
    bounds = core.revised(note,update)
    print("case tests grouped base credit margin")
    for tag in ("101-02-0123","111-02-0123"):
        print(*run(tag,bounds),flush=True)
