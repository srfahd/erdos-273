"""Exclude 240 in the progression of 42 using 180 in the other progression."""
from pathlib import Path
from functools import cache
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from high180T.check import prev,core,base,six,cut,halves
from omit240T.check import envelope
tags=("0","10","11","13","30","31","33")


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==0
    if m in (112,280):return r%4==0
    if m==240:return r%6==4 and r%16==2*int(tag[0])
    if m==88 and len(tag)==2:return r%8==2*int(tag[-1])
    if m in (250,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    X=z==0 and t%2==0 and j%3==0
    Y=z==1 and t%8==int(tag[0])
    a=L+8+200*X+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    if len(tag)==2:c+=int(t%4==int(tag[-1]))
    return a,b,c,1+e


@cache
def cell(z,caps,a,b,c,n):
    return halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))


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
