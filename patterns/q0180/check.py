"""Physical comparison for Q0 at 180 and enlargement of the target event."""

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

end,core,first,n,Q = prev.end,prev.core,prev.first,prev.n,prev.Q
cases = ("99","00","10","01","11")


def allowed(m,r,code,u,cut):
    if m==180:
        if code[-2]=="99":
            return r%6!=0
        return r%6==0 and r%4==2*int(code[-2][0])
    if m in (108,162,486,96,192,256):
        return prev.nominal(m,r,code[:7],None,cut)
    return end.allowed(m,r,code[:-2],u,cut)


@cache
def physical(z,q,j,caps,params):
    tag,wide = params[-2:]
    d,e,f = caps
    h,t = map(int,tag)
    L = (208 + 240*(z==0) + (40+200*z)*(q%2) + 200*(q%4==1)
         + 200*(z==0 and j==0) + 200*(z==0 and q%2==h and j%3==t))
    b = int(q%2==0)+z*(1+(j%3==0))+(q==0)
    H = Q(max(0,min(800,L)-d),1000-d)

    def W(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    U = W(0)
    V = Q(max(0,1000*(1+z+(q%4==0))-11*f),11*(1000-f))
    v = Q(200,1000-d)
    D = max(Q(),1-H-(2+z)*v)
    if wide and (not z or 7*(1000-e)>=2000):
        w = Q(200-min(160,max(0,d-L)),1000-d)
        D = max(D,min(1-H-v,w))
    joint = D*(W(1+z)-U)
    assert 0<=joint<=(1-H-v)*(1-U-Q(1000,7*(1000-e)))
    return H,U,V,joint,Q()


def install():
    end.install()
    n.physical = physical
    core.allowed = allowed


def verify(tag, bounds):
    with gzip.open(here / (tag+".gz")) as stream:
        cert = json.load(stream)
    keys = [k for k,v in cert if k[0]=="p"]
    codes = [(1,0,1,1,0,0,0,1,1,1,4,"R",0,"Q0",tag,wide) for wide in (False,True)]
    jobs = {}
    results = []
    for code in codes:
        req = [first.request(k,code,"333T") for k in keys]
        if jobs:
            assert set(req)==set(jobs)
        else:
            jobs = {k:first.price(k) for k in set(req)}
        tests,margin = core.check(code,"333T",None,cert,bounds,jobs)
        assert tests==len(keys)
        results.append(margin)
    assert results[1]>=results[0]
    print(tag,tests,*results,flush=True)
    first.price.cache_clear()


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    assert set(cases)=={p.stem for p in here.glob("*.gz")}
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    print("case tests ordinary enlarged",flush=True)
    for tag in cases:
        verify(tag,bounds)
