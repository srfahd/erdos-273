"""Exclude even 180 by transporting all marked thirds and ninths."""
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
tags=("00","01","1","20","21","30","310","311","312A","312B","312C","313","314A","314B","314C")


def allowed(tag,m,r,code,u,c):
    if m==180:return r%2==1
    if m==88:return r%8==2*int(tag[0])
    if m==112:return r%16==0
    if m==396 and len(tag)>1:return r%12==(4,10)[int(tag[1])]
    if m==336 and len(tag)>2:return r%6==4 and r%16==2*int(tag[2])
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    b+=int(t%8==0)
    if z==1 and len(tag)>2:
        b+=int(j==k%9)+int(t%8==int(tag[2]))
    c+=int(t%4==int(tag[0]))
    if z==1 and len(tag)>1 and j%3==k//81:
        c+=1+int(t%2==int(tag[1]))
    a=L+8+200*(z==1 and j==k//9%9)
    return a,min(4,b),c,1+e,z


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    tag=code[10]
    if tag.endswith("A"):ks=(0,3,9)
    elif tag.endswith("B"):ks=(81,84,171)
    elif tag.endswith("C"):ks=(90,)
    else:ks=tuple(81*d+k for d in range(3) for k in (0,3,9))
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
