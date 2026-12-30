"""Exclude the half of 60 for 180 in the progression of 30."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
from half280T.check import envelope
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=("D","F")


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==6
    if m in (112,240,250,280,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    Y=z==0 and t%2==1 and j%3==0
    a=L+8+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    saving=0
    if Y and params[3]=="D" and t%4==1:saving=160
    if Y and params[3]=="F" and t%4==3:saving=40
    return a,b,c,1+e,saving


@cache
def cell(z,caps,a,b,c,n,saving):
    H,F,P,C=halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if saving:
        assert z==0 and a-saving>=800
        C+=Q(saving-max(0,a-1000),1000-caps[0])
    return H,F,P,C


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
