"""A marked third for 180 on the half of 28 in the progression of 42."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from high180T import check as first
from thirds420.check import envelope
from even270T.check import cell
base,prev,core,six=first.base,first.prev,first.core,first.six
cut=first.cut
tags=("S","D")
code_for=first.code_for


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==4
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    i=int(params[3]=="D")
    b+=int(z==1)*(int(j%3==k)-int(j%3==0))
    a=L+8+200*(z==1 and t%2==0 and j%3==0)+200*(z==1 and j==i)
    return a,b,c,1+e,z


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
