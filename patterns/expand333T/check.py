"""Paired exact tests for the enlarged target event in geometry 333T."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from q0333T import check as prev

first,end,core,n,Q = prev.first,prev.end,prev.core,prev.n,prev.Q
cases = ("a110","a111C","bS","bQ0","bQ3","aL")


@cache
def physical(z,q,j,caps,params):
    final = len(params)==8
    part = end if final else first
    s,h,p,branch,side,y = params[:6]
    H,U,V,old,extra = part.physical(z,q,j,caps,params[:-1])
    if not params[-1]:
        return H,U,V,old,extra
    d,e,f = caps
    L = (200 + 240*(z==0) + 8*(branch>=2) + 40*(q%2==p) + 200*(q%4==s)
         + 200*z*(q%2==h) + 200*(j==y and (z,side) in ((0,"R"),(1,"L"))))
    assert H==Q(max(0,min(800,L)-d),1000-d)
    b = int(q%2==0)+z*(1+(branch>=3 and j%3==0))
    if final and params[-2].startswith("Q"):
        b += int(q==0)
    assert b+1+z<=6
    assert U==Q(max(0,1000*b-7*e),7*(1000-e))
    delta = Q(max(0,1000*(b+1+z)-7*e),7*(1000-e))-U
    v = Q(200,1000-d)
    w = Q(200-min(160,max(0,d-L)),1000-d)
    joint = old
    if not z or 7*(1000-e)>=2000:
        joint = max(old,min(1-H-v,w)*delta)
    assert 0<=old<=joint<=(1-H-v)*(1-U-Q(1000,7*(1000-e)))
    return H,U,V,joint,extra


def install(case):
    part = end if case[0]=="b" else first

    def allowed(m,r,code,u,cut):
        if m in (108,162,486,96,192,256):
            return prev.nominal(m,r,code[:7],None,cut)
        return part.allowed(m,r,code[:-1],u,cut)

    part.install()
    n.physical = physical
    core.allowed = allowed
    core.factors.cache_clear()
    first.price.cache_clear()


def variants(case):
    tag = case[1:]
    if case[0]=="b":
        yield (1,0,1,1,0,0,0,1,1,1,4,"R",0,tag)
        return
    if tag=="L":
        for branch in (4,5):
            for y in range(3):
                yield (1,0,1,1,0,0,0,1,1,1,branch,tag,y)
    else:
        yield (1,0,1,1,0,0,0,*map(int,tag[:3]),3 if tag=="111C" else 0,tag,0)


@cache
def setup():
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    return core.revised(note,update)


def test(case):
    bounds = setup()
    install(case)
    with gzip.open(here/(case+".gz")) as stream:
        cert = json.load(stream)
    keys = [k for k,v in cert if k[0]=="p"]
    rows = []
    for base in variants(case):
        jobs = {}
        values = []
        for wide in (False,True):
            code = (*base,wide)
            req = {first.request(k,code,"333T") for k in keys}
            if jobs:
                assert req==set(jobs)
            else:
                jobs = {k:first.price(k) for k in req}
            tests,margin = core.check(code,"333T",None,cert,bounds,jobs)
            assert tests==len(keys)
            values.append(margin)
        assert values[0]<=values[1]
        rows.append((case,base[10],base[12],tests,*values))
    return rows


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    assert set(cases)=={p.stem for p in here.glob("*.gz")}
    print("case branch ninth tests ordinary enlarged",flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for lines in pool.map(test,cases):
            for row in lines:
                print(*row,flush=True)
