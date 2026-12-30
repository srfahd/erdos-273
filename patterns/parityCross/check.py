"""Parity tests for the two witness quarters meeting both halves."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves13 import check as prev13
base,prev,six=prev13.base,prev13.prev,prev13.six
core,cut,cell=prev13.core,prev13.cut,prev13.cell
cases=tuple((b,s) for b in ("101","111") for s in ("01","03"))
labels=(112,240,280,336,420,462)
tags=tuple(f"{bits}-{s}-{m}" for bits,s in cases for m in labels)


def uses_extra(tag):
    return tag[7:]==("112" if tag[:3]=="101" else "462")


def code_for(tag):
    code=prev.code_for(tag[:6]+"-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==int(tag[7:]):return r%2==1
    if uses_extra(tag):
        if m==250:return r%2==0
        if m in (330,378):return r%6==4
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    assert e==z
    mark=int(uses_extra(params[3]))
    return L+8*mark,b+mark*int(z and j==k),c,1+e,z*mark


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((six.Q(),)*4,)*2,{},{},six.Q()
    ks=(0,1) if z==1 and uses_extra(code[10]) else (9,)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in ks]
    bands=rows[0][0]
    assert all(row[0]==bands for row in rows)
    if l==4:bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    prev13.install()
    six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
