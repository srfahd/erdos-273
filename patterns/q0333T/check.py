"""Test Q0 of 333T before and after restoring 198 and fixing the parity of 352."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from finish555D import check as end
from common555D.audit import from_classes

core, first, n, Q = end.core, end.prev, end.n, end.Q
nominal = core.allowed
cases = ("base", "D3", "E3", "D0", "E0")


def allowed(m, r, code, u, cut):
    if m in (108,162,486,96,192,256):
        return nominal(m,r,code[:7],None,cut)
    if m==352 and code[-1]!="base":
        return r%2==int(code[-1][1])//3
    return end.allowed(m,r,code[:-1],u,cut)


@cache
def physical(z,q,j,caps,params):
    H,U,V,joint,extra = end.physical(z,q,j,caps,params[:-1])
    if z==1 and params[-1]!="base" and j%3==params[3]-4:
        c = 3 + int(q%4==0)
        V = Q(max(0,1000*c-11*caps[2]),11*(1000-caps[2]))
    return H,U,V,joint,extra


def verify(tag, bounds):
    branch = 5 if tag.startswith("E") else 4
    code = (1,0,1,1,0,0,0,1,1,1,branch,"R",0,"Q0",tag)
    with gzip.open(here / (tag+".gz")) as stream:
        cert = json.load(stream)
    keys = [k for k,v in cert if k[0]=="p"]
    coords = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),60:(2,1),
              66:(0,1),70:(0,0),100:(2,0),126:(0,1),150:(0,0),210:(0,1),
              250:(0,0),270:(0,0),112:(0,0),88:(0,0)}
    if tag!="base":
        coords[198] = (0,1+3*(branch-4))
    cells = {(z,q,j,(d,e,f)) for _,z,l,r,d,e,f,order in keys if z<2
             for q in n.columns(l,r) for j in range(9)}
    for z,q,j,caps in cells:
        from_classes(z,q,j,caps,code[7:],coords)
    requests = {first.request(k,code,"333T") for k in keys}
    jobs = {k:first.price(k) for k in requests}
    tests,margin = core.check(code,"333T",None,cert,bounds,jobs)
    print(tag,tests,len(cells),margin,flush=True)
    first.price.cache_clear()


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    end.install()
    core.allowed = allowed
    n.physical = physical
    print("case tests cells margin",flush=True)
    for tag in cases:
        verify(tag,bounds)
