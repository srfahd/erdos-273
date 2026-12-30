"""The half of 280 with simultaneous ninths of 270 and 378."""
from pathlib import Path
from functools import cache
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from moreRightT import check as first
base,cut=first.base,first.cut
prev,cell=first.prev,first.cell
tags=tuple(f"{q}-{v}-{s}" for q in (0,1,3) for v in ("00","10","11")
           for s in (1,3))
# Encode the ninth of 270 and that of 378 by 9*i+j.
pairs=(0,1,3,9,10,11,13)


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(int(tag[5]),)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==280:return r%8==2*code[13]
    if m in (112,240):return r%2==0
    if m in (378,396):return r%6==4
    return first.allowed(tag,m,r,code[:13]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n,mark=first.position(z,t,j,k//9,params[:6]+params[-2:])
    b+=int(z==1 and j==k%9)
    n+=int(t%4==params[6])
    return L,b,c,min(n,6-b),mark


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    rows=[base.six.one(z,l,u,caps,code[7:],k) for k in (pairs if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    first.install()
    base.six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
