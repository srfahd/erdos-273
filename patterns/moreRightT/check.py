"""Four additional comparisons with 270 in the progression of 42."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right270T import check as first
from even270T.check import cell
base,cut=first.base,first.cut
prev,code_for=first.prev,first.code_for
tags=tuple(f"{q}-{v}-{m}" for q in (0,1,3) for v in ("00","10","11")
           for m in (112,240,378,396))


def allowed(tag,m,r,code,u,c):
    if m==250:return r%2==0
    if m in (198,330):return r%6==4
    if m in (112,240) and m==int(tag[5:]):return r%2==1
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params)
    return L+8,b,c,n,z


def install():
    first.install()
    base.six.positions=position
    base.six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
