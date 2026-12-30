"""Contradict agreement of 270 with the digit of 100 in R1."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from share100T import check as basic
from half280T.check import envelope
from halves02.check import bound
base,cut=basic.base,basic.cut
prev,six=base.prev,base.six
tags=("1",)

def code_for(tag):
    return basic.code_for(tag+"-00")

def allowed(tag,m,r,code,u,c):
    if m in (112,240,420):return r%2==0
    if m in (336,378,396,462):return r%6==4
    return basic.allowed(tag,m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    Y=z==1 and j==k//9
    a=L+8+200*Y
    b+=int(z==1 and j==k%9)
    c+=int(t%4==params[3])
    shared=Y and t%2==1
    return a-40*shared,b,c,1+e,shared

@cache
def cell(z,caps,a,b,c,n,shared):
    H,F,P,C=bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if shared:
        assert z==1 and a in (608,408)
        d=caps[0]
        C+=Q(max(0,a+40-d)-max(0,a-d),1000-d)
    return H,F,P,C

def install():
    basic.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope

if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
