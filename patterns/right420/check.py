"""Testing the second half for 420 in the region of 42."""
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
tags=tuple(f"{bits}-{q}-{j}" for bits in ("101","111") for q in range(4)
           for j in ((0,1) if bits=="101" and q==3 else (3,)))


def code_for(tag):
    bits,q,j=tag.split("-")
    code=original_code(bits+"-"+q)
    return code[:-3]+(int(j),)+code[-3:]


def allowed(m,r,code,u,c):
    if m==420:return r%12==10
    if m==112:return r%2==0
    if m in (240,336,462):return r%6 in (0,4)
    return original_allowed(m,r,code[:-4]+code[-3:],u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,0,params[:3]+params[-2:])
    a=L+8+200*(z==0 and j==0)
    b=h+int(z==1 and j%3==0)+int(z==1 and j==k)
    n=1+e+(t%4==0)+(z==1 and t%2==1)
    c+=int(t%4==params[4])+int(z==1 and j%3==params[3])
    return a,b,c,min(n,6-b)


def install():
    ref.here=here
    ref.position=position
    ref.allowed=allowed
    ref.code_for=code_for
    ref.envelope=envelope
    ref.install()


run=ref.run
cell=ref.cell

@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,1,2)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    assert all(r[0]==rows[0][0] for r in rows)
    bands=rows[0][0]
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)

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
