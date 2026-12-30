"""An overlap of singleton rows, a lift, or a full pair with 180 or 270."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low180T import check as first
from meet270T import check as empty
base,prev,core,six=first.base,first.prev,first.core,first.six
cut=first.cut
tags=tuple(x+rel for x in ("F","G","Q","T0","T3") for rel in "SD")
code_for=first.code_for


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==10
    if m==88 and tag[0]=="T":return r%8==2*int(tag[1])
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    X=z==1 and t%2==1 and j%3==0
    Y=z==1 and j==int(tag[-1]=="D")
    b+=int(z==1)*(int(j%3==k)-int(j%3==0))
    c+=int(tag[0]=="T" and t%4==int(tag[1]))
    a=L+8+200*X+200*Y
    saving=0
    if tag[0]=="F" and X:saving=40
    if tag[0]=="T" and Y and t%2==1:saving=40
    if tag[0]=="Q" and X and t%4==1:saving=200
    if tag[0]=="G" and X:saving=-1
    return a-max(0,saving),b,c,1+e,saving


@cache
def cell(z,caps,a,b,c,n,s):
    if s<0:return empty.cell(z,caps,a,b,c,n,2)
    H,F,P,C=first.cell(z,caps,a,b,c,n,z)
    d=caps[0]
    return H,F,P,C+Q(max(0,a+s-d)-max(0,a-d),1000-d)


def install():
    first.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
