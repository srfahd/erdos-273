"""Exclude the digit of 150 at 180 in the progression of 30."""
from pathlib import Path
from functools import cache
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from high180T.check import prev,core,base,six,cut,halves,envelope
tags=("180",)


def code_for(tag):
    return prev.code_for("111-023-0123")


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==0
    if m in (112,240,250,280,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params)
    Y=z==0 and t%2==0 and j%3==0
    a=L+8+160*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    return a,b,c,1+e,Y


@cache
def cell(z,caps,a,b,c,n,shared):
    H,F,P,C=halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if shared:
        assert z==0 and a==608
        d=caps[0]
        C+=Q(max(0,a+40-d)-max(0,a-d),1000-d)
    return H,F,P,C


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
