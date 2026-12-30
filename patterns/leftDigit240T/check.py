"""Locate the digit of 240 in quarter three in the progression of 30."""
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
tags=("0D","1D","3D","0F","1F","3F0","3F1")


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==240:return r%6==0 and r%16==6
    if m==88:return r%8==2*int(tag[0])
    if m==112:return r%(16 if tag[0]=="3" else 4)==0
    if m==280:return r%4==0
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    X=z==0 and t%8==3
    Y=z==0 and j==0
    L+=200*X
    if len(tag)==3:c+=int(z==1 and j%3==int(tag[-1]))
    c+=int(t%4==int(tag[0]))
    b=min(4,b+int(tag[0]=="3" and t%8==0))
    if tag[1]=="D":
        s=160*int(Y and t%4==1)+40*int(X)
    else:
        s=40*int(X or (Y and t%4==3))+200*int(X and Y)
    return L,b,c,n,s


def install():
    first.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        base.core.task=accelerate
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
