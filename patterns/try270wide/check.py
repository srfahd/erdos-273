"""Replay three unsuccessful comparisons. These weights prove no exclusion."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from demand270 import check as prev

core, first = prev.core,prev.first
cut = "555T"
tags = ("L0","R","R0")


def allowed(m,r,code,u,c):
    tag = code[-1]
    if m==270:
        return r%6==(4 if tag=="L0" else 0)
    if m==112 and tag=="R0":
        return r%16==0
    return prev.prev.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    a,b,c = prev.prev.position(z,t,j,k,params[:-1])
    return (a+200*(params[-1]=="L0" and z==1 and j==0),
            b+int(params[-1]=="R0" and t%8==0),c)


def test(tag,bounds):
    code = (*prev.prev.code_for("X" if tag=="L0" else "R"),tag)
    cert = json.load(gzip.open(here/(tag+".gz")))
    keys = [k for k,v in cert if k[0]=="p"]
    req = [prev.request(k,code,cut) for k in keys]
    jobs = {k:prev.price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,sum(g for z,(k,g) in req),val,flush=True)
    first.price.cache_clear()


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    prev.install()
    prev.six.positions = position
    core.allowed = allowed
    print("case tests grouped margin")
    for tag in tags:
        test(tag,bounds)
