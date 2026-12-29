"""Large parity for 270 in 0100100 under the missing-private-point hypothesis."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from other0100 import check as prev

core, first, six, Q = prev.core,prev.t.first,prev.six,prev.Q
cut = "555T"
tags = ("000","001","010","011","100","101","110","C","X")
marked = six.cell


def allowed(m,r,code,u,c):
    if m==270:
        return r%2==1
    return prev.allowed(m,r,code,u,c)


@cache
def cell(z,caps,a,b,c):
    if z==1:
        return marked(z,caps,a,b,c,0,0)
    assert z==0
    return prev.cell(z,caps,a,b,c)


def request(key,code,c):
    return key[1],first.request(key,code,c)


def price(req):
    z,job = req
    costs = first.price(job)
    if z==0:
        return costs | {70:0}
    return costs


def install():
    prev.t.install()
    six.positions = prev.position
    six.cell = cell
    core.allowed = allowed
    core.request = request


def verify(tag,bounds):
    code = prev.code_for(tag)
    cert = json.load(gzip.open(here/(tag+".gz")))
    keys = [k for k,v in cert if k[0]=="p"]
    req = [request(k,code,cut) for k in keys]
    jobs = {k:price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,sum(g for z,(k,g) in req),val,flush=True)
    first.price.cache_clear()
    assert val>0


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    print("case tests grouped margin")
    for tag in tags:
        if "--minimum" not in sys.argv[4:] or tag=="X":
            verify(tag,bounds)
