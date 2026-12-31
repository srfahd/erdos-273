"""Independently integrate each distinct clipped test."""
from collections import Counter
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from math import ceil
from fractions import Fraction as Q
from small280V import review
spans,pair_shapes=review.spans,review.pair_shapes


def integrate(key,req):
    _,z,l,u,d,e,f,order=key
    loss,fixed,original=req
    cap=200-loss
    assert z==0 and ((l>=3 and u%4==1) or (l==4 and u==3)) and cap==112
    assert order[-1]==70
    rates={}
    A=0
    for label in fixed:
        a,b,h,i,j=check.core.mixed[label]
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
        a,b,h,i,j=check.core.mixed[label]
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
    actual=check.m.price(req)
    diffs=Counter(actual[i]-ceil(q*10**16) for i,q in rates.items())
    assert set(diffs)<={0,1},diffs
    return diffs


def run():
    assert sys.argv[3:]==["--signed"]
    review.m=check
    check.install()
    rates=Counter()
    seen=set()
    count=0
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            if z or not ((l>=3 and u%4==1) or (l==4 and u==3)):continue
            req=check.request(key,code,check.cut)[1]
            w,fixed,original=req
            assert w==88 and 270 not in fixed
            count+=1
            index=(l,u,d,e,f,tuple(order),req)
            if index not in seen:
                rates.update(integrate(key,req))
                seen.add(index)
    print("clipped",count,"distinct",len(seen))
    print("prices",sum(rates.values()),"rounded excess",sorted(rates.items()))
    print("PASS")


if __name__=="__main__":run()
