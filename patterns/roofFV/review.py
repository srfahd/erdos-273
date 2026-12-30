"""Integrate the clipped mixed comparison directly, without endpoint kernels."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m


def spans(values):
    end=0
    for v in sorted(set(values)):
        yield v,v-end
        end=v


@cache
def pair_shapes(caps):
    _,e,f=caps
    # Clear the denominators at 7 and 11. The polyhedral score has
    # breakpoints at the lengths of mixed conditions on these axes.
    p,q=7**6,11**5
    U,V=p*(1000-e),q*(1000-f)
    y=[U]+[1000*(p//7**j) for j in range(1,7)]
    z=[V]+[1000*(q//11**j) for j in range(1,6)]
    types={(i,j) for a,b,h,i,j in m.core.mixed.values() if i+j}
    grid=list(product({0,U}|{y[i] for i,j in types if i*j},
                      {0,V}|{z[j] for i,j in types if i*j}))
    initial=tuple(-e*p*t-f*q*s for s,t in grid)
    adds={(i,j):tuple(min(y[i],s)*min(z[j],t) if i*j else y[i]*t if i else z[j]*s for s,t in grid) for i,j in types}
    return initial,adds,U*V


def integrate(key):
    _,z,l,u,d,e,f,order=key
    req=m.request(key,m.code,m.cut)
    fixed=req[0]
    assert fixed[:-1]==(10,30,40 if u%4==1 else 240,60,100,150,250)
    assert fixed[-1]==270
    rates={}
    A=0
    for label in fixed:
        a,b,h,i,j=m.core.mixed[label]
        assert a<=l and b<=(3 if label==270 else 1) and not i+j
        if label==270:assert A==888
        gain=max(0,A+1000//(5**h)-d)-max(0,A-d)
        rates[label]=Q(gain,(1000-d)*2**l*3**max(1,b))
        A+=1000//(5**h)
    assert A==1088
    # Optional singletons have an individual linear cap. All other
    # labels are integrated over their actual truncated rectangles.
    M,N,L=2**15,3**9,5**7
    rects={}
    for label in order:
        if label in fixed:continue
        a,b,h,i,j=m.core.mixed[label]
        x=M//2**max(l,a)
        y=min(8*N//27,N//3**b)
        w=min(112*L,1000*(L//5**h))
        if not i+j:
            rates[label]=Q(x*y*w,M*N*L*(1000-d))
        else:
            rects[label]=(x,y,w,i,j)
    initial,adds,den=pair_shapes((d,e,f))
    total=Counter()
    for x,dx in spans(r[0] for r in rects.values()):
        before={k:v for k,v in rects.items() if v[0]>=x}
        for y,dy in spans(r[1] for r in before.values()):
            within={k:v for k,v in before.items() if v[1]>=y}
            for w,dw in spans(r[2] for r in within.values()):
                costs=initial
                score=0
                for label,(_,_,h,i,j) in within.items():
                    if h<w:continue
                    costs=tuple(map(int.__add__,costs,adds[i,j]))
                    new=max(costs)
                    assert new>=score
                    total[label]+=(new-score)*dx*dy*dw
                    score=new
    for label in rects:
        rates[label]=Q(total[label],den*M*N*L*(1000-d))
    assert set(rates)==set(order)
    actual=m.price(req)
    diffs=Counter(actual[i]-ceil(q*10**16) for i,q in rates.items())
    assert set(diffs)<={0,1},diffs
    return diffs


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    m.install()
    result=Counter()
    tests=0
    for k,v in m.trial.weights()["F"]:
        if k[0]=="p" and m.compulsory(*k[1:4]):
            result.update(integrate(k))
            tests+=1
    print("changed tests",tests,"prices",sum(result.values()))
    print("rounded excess",sorted(result.items()))
    print("PASS")
