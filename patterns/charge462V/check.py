"""Reprice seven proposed lists with and without the mixed rectangle at 462."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from closePilotV import check as pilot
tags=tuple("013-3-60"+s for s in ("18","58","98","31","35","71","75"))


@cache
def cell(z,caps,a,b,c,n,s):
    H,high,pure,credit=pilot.cell(z,caps,a,b,c,n,s)
    if not z:return H,high,pure,credit
    assert z==1 and s==0 and a<=800 and n>=2 and b+n<=6 and c+1<=10
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    if max(r,v,w)==1:return H,high,pure,credit

    def B(i):
        return max(0,b+i-Q(7*e,1000))*v
    def C(i):
        return max(0,c+i-Q(11*f,1000))*w
    def k(i,j):
        return v*w*max(0,1-max(0,Q(7*e,1000)-b-i)-max(0,Q(11*f,1000)-c-j))
    U,V=B(0),C(0)
    g=2 if 2*v<=1 else 1
    assert (g==2)==pilot.base.paired(e)
    weights=[Q(200-min(160,max(0,d-a-160*i)),1000-d) for i in range(n-g+1)]
    increments=[B(g)-U]+[B(1)-U]*(n-g)
    D=sum(increments)
    F=C(1)-V
    J=sum(t*x for t,x in zip(weights,increments))
    assert 0<=D<=1-v-U and 0<=F<=1-w-V and D*weights[0]<=J<=r*D
    k0=k(0,0)
    kL=k(0,1)-k0
    kE=k(g,0)-k0
    budget=(1-U-D)*(1-V-F)
    assert 0<=k0<=k0+kL<=k0+kL+kE<=v*w<=budget
    slack=budget-k0-kL
    cross=min(D*F,slack)
    eta=cross/(D*F) if D*F else Q(1)
    kE=min(kE,slack-cross)
    assert k0+kL+kE+eta*D*F<=budget

    def improved(Y,Z,X):
        return max(Q(),(Y*Z-k0)*X-(Z-(1-eta)*F)*J
                   -kE*weights[0]-(Y*F+kL)*r)
    U5=1-H
    assert r<=U5
    newpure=improved(1-U,1-V,U5)
    Y,Z=1-v-U,1-w-V
    factors=list(high)
    for i,bits in enumerate(pilot.six.bits3):
        if bits==(0,0,0):
            factors[i]=improved(Y,Z,U5-r)/((1-r)*(1-v)*(1-w))
        if bits==(1,0,0):
            factors[i]=max(Q(),Y*Z-k0)/((1-v)*(1-w))
    assert 0<=newpure<=pure and all(0<=t<=u for t,u in zip(factors,high))
    return H,tuple(factors),newpure,credit


def main():
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    pilot.core.tables(note)
    pilot.install()
    bounds=pilot.core.revised(note,update)
    cert=pilot.base.certificates(here,tags)
    print("case tests grouped ordinary adjusted")
    for tag in tags:
        margins=[]
        for method in (pilot.cell,cell):
            pilot.envelope.cache_clear()
            pilot.six.cell=method
            row=pilot.run(tag,cert[tag],bounds)
            margins.append(row[-1])
        assert margins[0]<=0<margins[1]
        print(*row[:3],*margins,flush=True)
    pilot.six.cell=pilot.cell
    pilot.envelope.cache_clear()


if __name__=="__main__":
    main()
