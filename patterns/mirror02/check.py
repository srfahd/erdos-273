"""Parity and half tests for 111 with the first witness set on 0 and 2."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut
labels=(112,240,280,336,420)
tags=tuple("even"+str(m) for m in labels)+("q1","q3","r01")


def code_for(tag):
    code=prev.code_for("111-02-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if tag.startswith("even"):
        if m==int(tag[4:]):return r%2==1
    else:
        if m==280 and tag.startswith("q"):return r%8==2*int(tag[-1])
        if m==420 and tag=="r01":return r%12==6
        if m in (112,280):return r%2==0
        if m in (240,336,420):return r%6 in (0,4)
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    assert e==z
    more=(t%4==int(tag[-1])) if tag.startswith("q") else (tag=="r01" and z==0 and t%2==1)
    return L,b,c,1+e+more


def install():
    base.install()
    six.positions=position
    six.cell=halves.cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
