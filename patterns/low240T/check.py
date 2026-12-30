"""Restrict 240 on the half of 28 in the progression of 30."""
from pathlib import Path
from functools import cache
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from high180T.check import prev,core,base,six,cut,halves,envelope
tags=("D","L0","L1","L2","L3")


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==0
    if m in (112,280):return r%4==0
    if m==240:return r%48==0
    if m==88 and tag!="D":return r%8==2*int(tag[-1])
    if m in (250,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    X=z==0 and t%2==0 and j%3==0
    Y=z==0 and t%8==0
    a=L+8+200*X+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    if tag!="D":c+=int(t%4==int(tag[-1]))
    s=200*(X and Y) if tag=="D" else 40*Y
    return a-s,b,c,1+e,s


@cache
def cell(z,caps,a,b,c,n,s):
    H,F,P,C=halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if s:
        assert z==0 and (s,a) in ((40,608),(40,808),(200,648))
        d=caps[0]
        C+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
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
