"""Parity of 462 and 600 after testing the location of 88."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from mirror02 import check as first
base,prev,six=first.base,first.prev,first.six
core,cut=first.core,first.cut
tags=tuple(f"{m}-{r}" for m in (462,600) for r in (0,1,3))


def code_for(tag):
    return first.code_for(tag)


def allowed(tag,m,r,code,u,c):
    if m==int(tag[:3]):return r%2==1
    if m==88:return r%8==2*int(tag[-1])
    if m==280 and tag=="600-3":return r%8==0
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params)
    return L,b,c+(t%4==int(params[3][-1])),n


def install():
    first.install()
    six.positions=position


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
