"""Integrate the clipped mixed comparison directly, without endpoint kernels."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, lcm, prod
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


def integrate(key,req):
    _,z,l,u,d,e,f,order=key
    loss,fixed,original=req
    cap=200-loss
    assert z==0 and l>=3 and u%4==1 and cap in (112,120)
    assert order[-1]==70
    rates={}
    A=0
    for label in fixed:
        a,b,h,i,j=m.core.mixed[label]
        assert a<=l and b<=(3 if label==270 else 1) and not i+j
        if label==270:assert A==1000-cap
        gain=max(0,A+1000//(5**h)-d)-max(0,A-d)
        rates[label]=Q(gain,(1000-d)*2**l*3**max(1,b))
        A+=1000//(5**h)
    assert A==1000-cap+200*(270 in fixed)
    # Optional singletons have an individual linear cap. All other
    # labels are integrated over their actual truncated rectangles.
    M,N,L=2**15,3**9,5**7
    rects={}
    for label in order:
        if label==70:rates[70]=Q(0)
        if label in fixed or label==70:continue
        a,b,h,i,j=m.core.mixed[label]
        x=M//2**max(l,a)
        y=N//3**max(1,b)
        w=min(cap*L,1000*(L//5**h))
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



def run():
    assert sys.argv[3:]==["--signed"]
    m.install()
    rates=Counter()
    checks=Counter()
    if __package__:
        from . import pair
    else:
        import pair
    for module in (pair,m):
        module.install()
        for tag,cert in module.weights():
            code=module.code_for(tag)
            for key,v in cert:
                if key[0]!='p':continue
                _,z,l,u,d,e,f,order=key
                if z or l<3 or u%4!=1:continue
                req=m.request(key,code,m.cut)
                w,fixed,original=req
                assert w==80
                assert 270 in fixed
                rates.update(integrate(key,req))
                checks[w,270 in fixed]+=1
    print("clips",sorted(checks.items()))
    print("prices",sum(rates.values()),"rounded excess",sorted(rates.items()))
    print("PASS")


if __name__=="__main__":
    run()
