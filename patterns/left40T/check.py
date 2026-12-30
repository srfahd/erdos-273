"""Separate 270, 150 and 40 at 5 when 270 lies with 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left60T import check as prior
base,six,cut=prior.base,prior.six,prior.cut
first,code_for,raw,cell=prior.first,prior.code_for,prior.raw,prior.cell
prev=prior.prev
tags=("00","010","012","1","30")+tuple(f"31{h}{p}" for h in range(2) for p in range(3))


def eighth(tag):
    if tag.startswith("3"):return 0
    if len(tag)==3:return int(tag[2])
    return 8


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==112:return r%4==0 if eighth(tag)==8 else r%16==2*eighth(tag)
    if m==396 and len(tag)==4:return r%6==4 and r%4==2*int(tag[2])
    return prior.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    b=min(4,b+int(t%8==eighth(tag)))
    c+=int(t%4==int(tag[0]))
    if len(tag)>1:
        c+=int(z==1 and j%3==int(tag[1]))
    if len(tag)==4:
        c+=int(z==1 and (t%2,j%3)==tuple(map(int,tag[2:])))
    s=(200 if t%4==1 else 40) if z==0 and j==0 else 0
    return L,b,c,n,s


def install():
    first.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
