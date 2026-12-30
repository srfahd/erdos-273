"""Quarter constraints for 280 and the half of 420 with 30."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from anchor02 import check as base
from fractions import Fraction as Q
from functools import cache

prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=("q1","q3","r01")


def code_for(tag):
    code=base.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==280 and tag.startswith("q"):return r%8==2*int(tag[-1])
    if m==420 and tag=="r01":return r%12==6
    if m in (112,280):return r%2==0
    if m in (240,336,420,462):return r%6 in (0,4)
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    assert e==z
    more=(t%4==int(tag[-1])) if tag.startswith("q") else (z==0 and t%2==1)
    return L,h,c,1+e+more


@cache
def bound(z,caps,a,b,c,n,paired):
    d,e,f=caps
    assert b+n<=6 and c+z<=10
    v,x,y=(Q(1000,t*(1000-r)) for t,r in zip((5,7,11),caps))
    alpha=1-v,1-x,1-y
    U=1-Q(max(0,min(a,800)-d),1000-d)
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def C(i):
        return Q(max(0,1000*(c+i)-11*f),11*(1000-f))
    def w(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    widths=[w(i+1) for i in range(n)]
    D=B(1)-B(0)
    F=C(z)-C(0)
    J=D*sum(widths)
    if paired:
        assert n>=2 and 2*x<=1
        J=(B(2)-B(0))*w(1)+D*sum(widths[1:-1])
    K=v*F
    cross=J*F

    def high(i,j,k):
        X,Y,Z=[Q(1) if bit or not w0 else 1-a0/w0
               for bit,a0,w0 in zip((i,j,k),(1-U,B(0),C(0)),alpha)]
        if not all(alpha):
            return X*Y*Z
        amount=X*Y*Z
        if not i and not j:
            amount-=J*Z/(alpha[0]*alpha[1])
        if not i and not k:
            amount-=K*Y/(alpha[0]*alpha[2])
        if not any((i,j,k)):
            amount+=cross/(alpha[0]*alpha[1]*alpha[2])
        return max(Q(),amount)

    pure=U*(1-B(0))*(1-C(0))-J*(1-C(0))-K*(1-B(0))+cross
    assert 0<=pure<=1
    A=sum(w(i)*(B(n-i+1)-B(n-i)) for i in range(1,n+1))
    if paired:
        A=w(1)*(B(n)-B(n-2))+sum(w(i)*(B(n-i)-B(n-i-1)) for i in range(2,n))
    credit=C(0)*(U*B(0)+A)+B(0)*K+Q(max(a-1000,0),1000-d)
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,credit


def cell(z,caps,a,b,c,n):
    return bound(0,caps,a,b,c,n,z==1 and base.paired(caps[1]))


def install():
    base.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
