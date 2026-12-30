"""The half of 280 and the half of 420 if it lies with 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from parityCross import check as first
base,prev,six=first.base,first.prev,first.six
core,cut,cell=first.core,first.cut,first.cell
tags=tuple(f"{bits}-{s}-{label}" for bits,s in first.cases for label in ("q1","q3","r01"))
code_for=first.code_for


def uses_extra(tag):
    return tag[:3]=="111" and tag[7:]=="q1"


def allowed(tag,m,r,code,u,c):
    if m==280 and tag[7:].startswith("q"):return r%8==2*int(tag[-1])
    if m==420 and tag[7:]=="r01":return r%12==6
    if m in first.labels:return r%6 in (0,4) if m%3==0 else r%2==0
    if uses_extra(tag):
        if m==250:return r%2==0
        if m in (330,378):return r%6==4
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n,mark=first.position(z,t,j,k,params)
    key=params[3][7:]
    more=(t%4==int(key[-1])) if key.startswith("q") else (z==0 and t%2==1)
    return L,b,c,n+more,mark


def install():
    first.uses_extra=uses_extra
    first.install()
    six.positions=position


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
