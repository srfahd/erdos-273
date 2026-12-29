"""Two inconclusive comparisons with 150 in R0 and 210 in R1."""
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
from even210 import check as prev

core=prev.core
tags=("101","111")
cut="555T"


def allowed(m,r,code,u,c):
    if m==150:return r%6==0
    if m==210:return r%6==4
    return prev.allowed(m,r,code,u,c)


def marked(z,q,caps,bits):
    a,b,c=prev.positions(z,q,bits)
    # g=1 everywhere. For z=1 mark a second individual event at 7.
    return prev.single(0,caps,a+40*(z==0),b,c,z,0)


@cache
def factors(z,l,u,caps,code):
    if z>=3:
        return prev.factors(z,l,u,caps,code)
    row=[marked(z,q,caps,code[7:]) for q in range(u,8,2**(l-1))]
    H=[core.band(sorted(r[0] for r in row),a) for a in range(1,5)]
    if l==4:
        H[2]=H[3]
    W={}
    for i,bits in enumerate(prev.base.prev.prev.bits3):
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


def certs():
    data=json.load(gzip.open(here/(cut+".gz")))
    assert set(data)==set(tags)
    return data


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    print("geometry case tests margin")
    data=certs()
    for tag in tags:
        tests,margin=prev.verify(cut,tag,data[tag],bounds)
        print(cut,tag,tests,margin,flush=True)
        assert margin<0
