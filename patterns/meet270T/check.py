"""Contradict agreement of 270 with the common digit of 70 and 210 in R1."""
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
tags=("0","1","3")

def code_for(tag):
    return basic.code_for(tag+"-00")

def allowed(tag,m,r,code,u,c):
    if m in (112,240,420):return r%2==0
    if m in (378,396):return r%6==4
    return basic.allowed(tag,m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    Y=z==1 and j==k//9
    a=L+8+200*Y
    b+=int(z==1 and j==k%9)
    c+=int(t%4==params[3])
    return a,b,c,1+e,2 if Y else int(z==0 and t%4==1)

@cache
def cell(z,caps,a,b,c,n,kind):
    if kind!=2:
        return basic.bound(z,caps,a,b,c,n,kind)
    assert z==1 and n==2 and b<=4
    d,e,f=caps
    if not base.paired(e):
        return basic.bound(z,caps,a,b,c,n,0)
    H,F,P,C=bound(1,caps,a,b,c,0,False)
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def w(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    credit=w(1)*(B(2)-B(0))
    return H,F,P,C+credit

def install():
    basic.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope

if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
