"""The remaining five positions of 112 and 88 for 333T."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from octQ0 import check as octets

core, first, prev, Q = octets.core, octets.first, octets.prev, octets.Q
cut = "333T"
profiles = ("H1","H3","Q1","Q3","Q2S","Q20","Q21","Q22","Q23","Q24")


def code_for(tag):
    branch = tag[:2]
    slot = 99 if len(tag)<=2 else 16 if tag[2]=="S" else int(tag[2])
    return (1,0,1,1,0,0,0,1,1,1,4,"R",0,branch,slot,branch)


def positions(z,t,j,k,params):
    slot,branch = params
    q = t%8
    L = octets.positions(z,t,j,k,(slot,))[0]
    eighth = 9 if branch=="S" else int(branch[1]) if branch[0]=="H" else 0
    quarter = int(branch[1]) if branch[0]=="Q" else 9
    b = int(q%2==0) + z*(1+(j%3==0)) + (q==eighth)
    c = 1+z+(q%4==quarter)+(t==slot)
    return L,b,c,0,0


def install():
    octets.install()
    prev.positions = positions


def test(path,code,cut,bounds):
    with gzip.open(path) as stream:
        cert = json.load(stream)
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [first.request(k,code,cut) for k,v in keys]
    jobs = {k:first.price(k) for k in set(req)}
    count,old = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    credit = sum(v*octets.envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    first.price.cache_clear()
    return count,sum(g for k,g in req),old,extra,old+extra


def verify(tag,bounds):
    result = test(here/(tag+".gz"),code_for(tag),cut,bounds)
    print(tag,*result,flush=True)
    assert result[-1]>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    assert set(profiles)=={p.stem for p in here.glob("*.gz")}
    print("case tests grouped base credit margin")
    for tag in profiles:
        verify(tag,bounds)
