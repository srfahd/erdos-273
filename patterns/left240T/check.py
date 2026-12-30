"""Exclude the quarter of 40 for 240 in the progression of 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
base,prev,six,cut=first.base,first.prev,first.six,first.cut
from left180T.check import cell
raw=first.raw
tags=("0","1","3")


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==240:return r%6==0 and r%16==2
    if m==88:return r%8==2*int(tag)
    if m==112:return r%(16 if tag=="3" else 4)==0
    if m==280:return r%4==0
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    L+=200*(z==0 and t%8==1)
    c+=int(t%4==int(tag))
    b=min(4,b+int(tag=="3" and t%8==0))
    return L,b,c,n,0


def install():
    first.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        base.core.task=accelerate
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
