"""Separate the thirds of 180 and 270 while transporting 126, 198 and 396."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low180T import check as first
base,prev,core,six=first.base,first.prev,first.core,first.six
cut,cell,code_for=first.cut,first.cell,first.code_for
tags=("00","02","10","30-0","30-1")


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==10
    if m==88:return r%8==2*int(tag[0])
    if m==112:return r%16==2*int(tag[1])
    if m==396 and len(tag)>2:return r%12==(4,10)[int(tag[-1])]
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    r,v=map(int,tag[:2])
    h=int(tag[-1]) if len(tag)>2 else 9
    b+=int(t%8==v)+int(z==1)*(int(j%3==k%3)-int(j%3==0))
    c+=int(t%4==r)+int(z==1 and h!=9 and j%3==k//3)*(1+int(t%2==h))
    a=L+8+200*(z==1 and t%2==1 and j%3==0)+200*(z==1 and j==1)
    return a,b,c,1+e,z


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=range(9 if len(code[10])>2 else 3)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    first.install()
    six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
