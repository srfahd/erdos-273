"""Locate 462 with 270 on the side of 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left60T import check as first
base,prev,six,cut=first.base,first.prev,first.six,first.cut
cell,code_for,raw=first.cell,first.code_for,first.raw
tags=("0D","0F","1O","3D","3F")

def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==462:return r%6!=4
    return first.allowed(tag,m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,c,n=first.first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    b=min(4,b+int(tag[0]=="3" and t%8==0))
    c+=int(t%4==int(tag[0]))
    gain=0
    if z==0 and j==0:
        if tag[1]=="D" and t%4==1:gain=160
        if tag[1]=="F" and t%4==3:gain=40
    return L,b,c,n,gain

def install():
    first.install()
    six.positions=position

if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
