"""Regional restrictions when 270 is in the progression of 42."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from half420T import check as prev420
from thirds420.check import envelope
base,cut=prev420.base,prev420.cut
prev,cell=prev420.prev,prev420.cell
tags=tuple(f"{q}-{v}-{m}" for q in (0,1,3) for v in ("00","10","11")
           for m in (250,330,198))


def code_for(tag):
    return prev420.code_for(tag[:4])


def allowed(tag,m,r,code,u,c):
    if m==270:return r%6==4
    if m==int(tag[5:]):
        return r%2==1 if m==250 else r%6!=4
    return prev420.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n=prev420.position(z,t,j,k,params)
    return L+200*(z==1 and j==k),b,c,n


def install():
    prev420.install()
    base.six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
