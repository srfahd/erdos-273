"""Force the presence and odd parity of 600 for A meeting both halves."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from close02 import check as prev02

base,prev,core,six=prev02.base,prev02.prev,prev02.core,prev02.six
cut=base.cut
tags=tuple(f"{bits}-{a}" for bits in ("101","111") for a in ("01","03"))
cell=prev02.cell


def code_for(tag):
    return prev.code_for(tag+"-0123")


def allowed(tag,m,r,code,u,c):
    if m==600:return r%2==1
    if m in (112,250,280):return r%2==0
    if m in (240,336,420,462):return r%6 in (0,4)
    if m==270:return r%6==0
    if m in (126,198,330,378,396):return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params)
    return L+8+200*(z==0 and j==0),b+int(z==1 and j==k),c,1+e


def install():
    prev02.install()
    six.positions=position


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
