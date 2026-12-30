"""Restrict 336 to the half containing 28 and 112."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right240T import check as first
base,six,prev,core,cut=first.base,first.six,first.prev,first.core,first.cut
cell,code_for=first.cell,first.code_for
tags=("1","3")

def allowed(tag,m,r,code,u,c):
    if m==112:return r%16==0
    if m==240:return r%2==0
    if m==336:return r%6==4 and r%16==2*int(tag)
    return first.allowed(tag,m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    X=z==0 and t%2==0 and j%3==0
    a=L+8+200*X+200*(z==1 and j==k//9)
    b+=int(t%8==0)+int(z==1)*(int(j==k%9)+int(t%8==int(params[3])))
    return a,min(4,b),c,1+e

def install():
    first.install()
    six.positions=position

if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
