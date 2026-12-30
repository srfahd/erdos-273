"""Retain both possible quarters of 280 after normalizing the first witness set."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cross600 import check as first

base,prev,core,six=first.base,first.prev,first.core,first.six
cut=base.cut
cell=first.cell


def thirds(bits,a,i,v,r):
    if (bits,a,v,r)==("111","03","00",3):
        return (0,1)
    return (3,)


tags=tuple(f"{bits}-{a}-{i}-{v}-{r}-{d}" for bits in ("101","111")
           for a in ("01","03") for i in (0,2) for v in ("00","10","11")
           for r in range(4) for d in thirds(bits,a,i,v,r))


def code_for(tag):
    bits,a,i,v,r,d=tag.split("-")
    code=prev.code_for(f"{bits}-{a}-0123")
    return code[:-2]+tuple(map(int,v+r+i+d))+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==280:return r%8==2*code[13]
    return first.prev02.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    v,h,q,i,d=params[3:8]
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    c+=int(t%4==q)+int(z==1 and j%3==d)
    n+=int(t%4==i)+int(z==v and t%2==h)
    return L,b,c,min(n,6-b)


def install():
    first.install()
    six.positions=position


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
