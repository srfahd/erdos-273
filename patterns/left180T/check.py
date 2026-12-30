"""An exclusion in the progression of 30 with both 180 and 270."""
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
raw=first.raw
tags=("S","D","FD0","FF0","FD1","FF1","FD3","FF3")


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==6
    if m==112:return r%(16 if tag=="FF3" else 4)==0
    if m==280:return r%4==0
    if m==88 and len(tag)>1:return r%8==2*int(tag[-1])
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    X=z==0 and t%2==1 and j%3==int(tag!="S")
    Y=z==0 and t%2==1 and j==0
    L+=200*X
    if len(tag)>1:c+=int(t%4==int(tag[-1]))
    b=min(4,b+int(tag=="FF3" and t%8==0))
    kind=tag[0] if X else tag[1:2] if Y else ""
    saving=160*int(kind=="D" and t%4==1)+40*int(kind=="F" and t%4==3)
    return L,b,c,n,saving


@cache
def cell(z,caps,a,b,c,n,saving):
    u=a-saving
    if saving:assert u>=800
    H,F,P,C=raw(z,caps,u,b,c,n)
    if u>800:
        assert z==0 and n==1 and b==0
        if u>=1000:
            F,P=(Q(),)*8,Q()
        else:
            P*=Q(1000-u,200)
    return H,F,P,C+Q(saving,1000-caps[0])


def install():
    first.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
