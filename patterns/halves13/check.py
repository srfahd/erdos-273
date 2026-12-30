"""Two half restrictions and the remaining parity of 600 in the 13 tests."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from parity13 import check as first
base,prev,six=first.base,first.prev,first.six
core,cut=first.core,first.cut
tags=tuple(f"{bits}-{t}" for bits in ("101","111") for t in ("q1","q3","r01"))+(
    "111-e0","111-e1","111-e3")
code_for=first.code_for


def allowed(tag,m,r,code,u,c):
    bits,key=tag.split("-")
    if key.startswith("e"):
        if m==600:return r%2==1
        if m==88:return r%8==2*int(key[-1])
        if key!="e1":
            if m==250:return r%2==0
            if m in (330,378):return r%6==4
    if key.startswith("q") and m==280:return r%8==2*int(key[-1])
    if key=="r01" and m==420:return r%12==6
    if m in first.labels[bits]:return r%6 in (0,4) if m%3==0 else r%2==0
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    key=params[3][4:]
    assert e==z
    more=(t%4==int(key[-1])) if key.startswith("q") else (key=="r01" and z==0 and t%2==1)
    if key.startswith("e"):
        c+=int(t%4==int(key[-1]))
    mark=int(key in ("e0","e3"))
    return L+8*mark,b+mark*int(z and j==k),c,1+e+more,z*mark


def cell(z,caps,a,b,c,n,mark):
    return first.halves.bound(mark,caps,a,b,c,n,z==1 and base.paired(caps[1]))


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((six.Q(),)*4,)*2,{},{},six.Q()
    ks=(0,1) if z==1 and code[10][-2:] in ("e0","e3") else (9,)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in ks]
    bands=rows[0][0]
    assert all(row[0]==bands for row in rows)
    if l==4:bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    first.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
