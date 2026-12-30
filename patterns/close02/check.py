"""Whole-fibre comparisons with 280, 420, 378 and an unrestricted odd 600."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
from thirds420.check import envelope
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=tuple(f"z{v}-{q}-99-3" for v in ("00","10","11") for q in range(4))


def code_for(tag):
    code=base.code_for(tag)
    return code[:-2]+tuple(map(int,tag[1:3]+tag[4]))+code[-2:]


def allowed(tag,m,r,code,u,c):
    z,h,q=code[10:13]
    if m==88:return r%8==2*q
    if m==280:return r%8==0
    if m==420:return r%6==4*z and r%4==2*h
    if m in (112,250):return r%2==0
    if m in (240,336,462,600):return r%6 in (0,4)
    if m==270:return r%6==0
    if m in (126,198,330,378,396):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    v,h,q=params[3:6]
    L+=8+200*(z==0 and j==0)
    b+=int(z==1 and j==k)
    c+=int(t%4==q)
    n=1+e+(t%4==0)+(z==v and t%2==h)
    return L,b,c,min(n,6-b)


def cell(z,caps,a,b,c,n):
    return halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
