"""The half of 112 in the comparison with 270 in the progression of 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left112T import check as first
from thirds420.check import envelope
base,prev,six,cut=first.base,first.prev,first.six,first.cut
cell,raw=first.cell,first.raw
tags=("112",)


def code_for(tag):
    return prev.code_for("111-023-0123")


def allowed(tag,m,r,code,u,c):
    if m==112:return r%4==2
    if m in (240,250,280,420):return r%2==0
    if m in (198,330,378,396):return r%6==4
    if m==270:return r%6==0
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params)
    L+=8+200*(z==0 and j==0)
    b+=int(z==1 and j==k)
    return L,b,c,1+e


def install():
    first.install()
    six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
