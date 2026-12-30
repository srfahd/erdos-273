"""Testing 270 in the region of 42 in the remaining pairs of triples."""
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
from thirds33.check import cases
tags=tuple(f"{bits}-{x}-{y}-{i}" for bits in ("101","111") for x,y in cases()
           if x!="012" or y!="012" for i in (0,1))


def code_for(tag):
    name,i=tag.rsplit("-",1)
    code=prev.code_for(name)
    return code[:-2]+(int(i),)+code[-2:]


def allowed(m,r,code,u,c):
    if m in (250,280):return r%2==0
    if m==420:return r%6 in (0,4)
    if m in (126,198,270,330,378):return r%6==4
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,0,params[:3]+params[-2:])
    a=L+8+200*(z==1 and j==params[3])
    b=h+int(z==1 and j%3==0)+int(z==1 and j==k)
    return a,b,c,1+e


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
    ks=(0,1,2,3,4)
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
