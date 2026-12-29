"""Two ordinary targets at 7 in region 0. No relation at 5 is imposed."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even210 import check as base

core=base.core
cuts=base.cuts
tags=tuple(letter+bits for letter in ("O","P") for bits in base.tags)


def code_for(tag):
    return (*base.code_for(tag[1:]),tag[0])


def allowed(m,r,code,u,c):
    if m==210:
        return r%6==0
    if m==126 and code[-1]=="O":
        return r%6!=4
    if m==150 and code[-1]=="P":
        return r%6==4
    return base.allowed(m,r,code[:-1],u,c)


def positions(z,q,params):
    L,b,c=base.positions(z,q,params[:3])
    return L+40*(z==1 and params[3]=="P"),b,c


@cache
def factors(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{}
    row=[base.single(0,caps,*positions(z,q,code[7:]),1-z,0)
         for q in range(u,8,2**(l-1))]
    H=[core.band(sorted(r[0] for r in row),a) for a in range(1,5)]
    if l==4:
        H[2]=H[3]
    W={}
    for i,bits in enumerate(base.base.prev.prev.bits3):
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


def verify(cut,tag,cert,bounds):
    code=code_for(tag)
    req={core.request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:base.price(k) for k in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    return cut,tag,count,val


@cache
def setup():
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    return core.revised(note,update)


def source(cut):
    return here/(cut+".gz")


def replay(cut):
    bounds=setup()
    certs=json.load(gzip.open(source(cut)))
    assert set(certs)==set(tags)
    return [verify(cut,tag,certs[tag],bounds) for tag in tags]


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    assert {source(c) for c in cuts}==set(here.glob("*.gz"))
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        print("geometry case tests margin")
        for rows in pool.map(replay,cuts):
            for row in rows:
                print(*row,flush=True)
                assert row[-1]>0
