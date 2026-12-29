"""One compulsory target on the common digit of 70 in each large region."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache,lru_cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from lostBO import check as base
from loss0100.confirm import key

core=base.core
geometry=base.geometry
single=base.prev.prev.cell
sites=(0,1,3,5)
tags=tuple(f"{n:03b}" for n in range(8))


def geometry_for(a,b,c,u,v,p):
    return key(a,b,c,u,v,p) or f"{a}{b}{c}"+("T" if p else "D")


counts=Counter(geometry_for(*t,p) for t in product(sites,repeat=5) for p in (0,3))
cuts=tuple(sorted(counts))


def code_for(tag):
    # Disable all overlap and secondary corrections in the legacy checker.
    return (1,0,1,1,0,0,0,*map(int,tag))


def allowed(m,r,code,u,c):
    if m in (108,162,486,96,192,256):
        return base.prev.prev.prev.nominal(m,r,code[:7],None,c)
    s,h,p=code[7:]
    if m in (10,22,70,88):return r%2==0
    if m==28:return r%4==0
    if m==40:return r%8==2*s
    if m==60:return r%4==2*h and r%6==0
    if m==100:return r%4==2*p
    if m==30:return r%6==0
    if m in (42,66):return r%6==4
    if m==210:return r%2==1
    return True


def positions(z,q,bits):
    s,h,p=bits
    L=200+200*(z==0)+40*(q%2==p)+200*(q%4==s)+200*(z==0 and q%2==h)
    return L,int(q%2==0)+z,1+z


@cache
def factors(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{}
    # g=1 in both regions, with neither an extra target nor a credit.
    row=[single(0,caps,*positions(z,q,code[7:]),0,0) for q in range(u,8,2**(l-1))]
    H=[core.band(sorted(r[0] for r in row),a) for a in range(1,5)]
    if l==4:
        H[2]=H[3]
    W={}
    for i,bits in enumerate(base.prev.prev.bits3):
        work=sorted((r[1][i] for r in row),reverse=True)
        for a in range(l,5):
            W[bits,a,False]=W[bits,a,True]=core.band(work,a)
    pure={}
    values=sorted((r[2] for r in row),reverse=True)
    for a in range(1,5):
        n=2**(4-max(a,l))
        pure[a,False]=pure[a,True]=sum(values[:n],Q())/n
    return (tuple(H),)*2,W,pure


core.allowed=allowed
core.factors=factors
core.request=base.first.prev.request


@lru_cache(maxsize=2048)
def price(req):
    assert not req[1] and not req[2]
    return core.evaluate(req)


def verify(cut,tag,cert,bounds):
    code=code_for(tag)
    req={core.request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:price(k) for k in req}
    return core.check(code,cut,None,cert,bounds,jobs)


def source(cut):
    return here/(("555T" if cut=="553T" else cut)+".gz")


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    assert {source(c) for c in cuts}==set(here.glob("*.gz"))
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    print("geometry case tests margin")
    for cut in cuts:
        certs=json.load(gzip.open(source(cut)))
        assert set(certs)==set(tags)
        for tag in tags:
            tests,margin=verify(cut,tag,certs[tag],bounds)
            print(cut,tag,tests,margin,flush=True)
            assert margin>0
