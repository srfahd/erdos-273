"""Quarter of 280 with no half prescribed for 420."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from joint378 import check as ref

core,b,cut=ref.core,ref.b,ref.cut
prev,six,Q=ref.prev,ref.six,ref.Q
original_code,original_allowed=ref.code_for,ref.allowed
tags=tuple(f"{bits}-{q}" for bits in ("101","111") for q in (1,3))


def code_for(tag):
    return original_code(tag)


def allowed(m,r,code,u,c):
    if m==88:return r%2==0
    if m==280:return r%8==2*code[-3]
    if m==112:return r%2==0
    if m in (240,336,420,462):return r%6 in (0,4)
    return original_allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,0,params[:3]+params[-2:])
    a=L+8+200*(z==0 and j==0)
    b=h+int(z==1 and j%3==0)+int(z==1 and j==k)
    n=1+e+(t%4==params[3])
    return a,b,c,min(n,6-b)


def install():
    ref.here=here
    ref.position=position
    ref.allowed=allowed
    ref.code_for=code_for
    ref.install()


run=ref.run
cell=ref.cell

if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    print("case tests base credit margin")
    for tag in tags:
        row=run(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
