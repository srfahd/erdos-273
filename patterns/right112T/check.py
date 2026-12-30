"""Locate 112 when 270 lies in the progression of 42."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from high180T.check import prev,core,base,six,cut,halves,envelope,cell
tags=("112",)


def code_for(tag):
    return prev.code_for("111-023-0123")


def allowed(tag,m,r,code,u,c):
    if m==112:return r%4==2
    if m in (240,250,280,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params)
    a=L+8+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    return a,b,c,1+e,0


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
