"""Restrict 240 on the half of 60 in the progression of 30."""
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
tags=tuple(f"{t}{q}" for t in (1,3) for q in (0,1,3))


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12!=6
    if m==240:return r%6==0 and r%16==2*int(tag[0])
    if m==88:return r%8==2*int(tag[1])
    if m==280 and tag[1]=="3":return r%8==0
    if m in (112,250,280,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    r,q=map(int,params[3])
    Y=z==0 and t%8==r
    a=L+8+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    c+=int(t%4==q)
    n=min(6-b,1+e+int(q==3 and t%4==0))
    return a,b,c,n,40*int(Y and r==3)


@cache
def cell(z,caps,a,b,c,n,saving):
    H,F,P,C=halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if saving:
        assert z==0 and a-saving>=800
        C+=Q(saving-max(0,a-1000),1000-caps[0])
    return H,F,P,C


def install():
    base.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
