"""Distinguish the rows of 270 and 60 in the progression of 30."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
base,prev,six,cut=first.base,first.prev,first.six,first.cut
from left180T.check import code_for
raw=first.raw
tags=("0","1","30","31")


def allowed(tag,m,r,code,u,c):
    if m==112:return r%(16 if tag[0]=="3" else 4)==0
    if m==280:return r%4==0
    if m==88:return r%8==2*int(tag[0])
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    c+=int(t%4==int(tag[0]))
    if tag[0]=="3":
        c+=int(z==1 and j%3==int(tag[1]))
        b=min(4,b+int(t%8==0))
    s=(0,160,0,200)[t%4] if z==0 and j==0 else 0
    return L,b,c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    u=a-s
    d=caps[0]
    H,F,P,C=first.cell(z,caps,u,b,c,n)
    return H,F,P,C+Q(max(0,a-d)-max(0,u-d),1000-d)


def install():
    first.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
