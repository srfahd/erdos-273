"""Parity tests when the witnesses of 150 lie opposite the half of 28."""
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
labels={"101":(240,280,336,420,462),"111":(112,240,280,336,420)}
split={"101":(112,600),"111":(462,)}
tags=tuple(f"{bits}-{m}-4" for bits in labels for m in labels[bits])+tuple(
    f"{bits}-{m}-{r}" for bits in split for m in split[bits] for r in (0,1,3))


def code_for(tag):
    code=prev.code_for(tag[:3]+"-13-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==int(tag[4:7]):return r%2==1
    i=int(tag[-1])
    if i<4:
        if m==88:return r%8==2*i
        if m in labels[tag[:3]]:return r%6 in (0,4) if m%3==0 else r%2==0
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    assert e==z
    return L,b,c+(t%4==int(params[3][-1])),1+e


def install():
    base.install()
    six.positions=position
    six.cell=halves.cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
