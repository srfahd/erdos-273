"""The half of 280 when 270 lies in the progression of 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
base,prev,six,cut=first.base,first.prev,first.six,first.cut
cell,raw=first.cell,first.raw
tags=tuple(f"{r}{s}" for r in range(4) for s in (1,3))


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+tuple(map(int,tag))+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==112:return r%16==0
    if m==88:return r%8==2*code[10]
    if m==280:return r%8==2*code[11]
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    r,s=params[3:5]
    b=min(4,b+int(t%8==0))
    c+=int(t%4==r)
    n+=int(z==1 and t%4==s)
    return L,b,c,min(n,6-b)


def install():
    first.install()
    six.positions=position


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
