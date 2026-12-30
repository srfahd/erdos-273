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
    cap,original=req
    assert z==0 and l>=3 and u%4==1 and cap in (112,120)
    fixed=(10,30,40,60,100,150,250,270)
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


from row270 import sieve as R
from group420 import bundle


@cache
def direct(z,lifts,job):
    shape,caps,order,bands=job
    group=(70,210)
    if z:
        order=group+tuple(i for i in order if i not in group)
    ordinary=[]
    grouped=[]
    # Magnify all multiplicities by the common denominator of the reference
    # routines. This cancels their divisions, so each integral remains exact.
    den=bundle.area*prod(p**e*(1000-x) for p,e,x in zip(bundle.P,bundle.depth,caps))
    factor=den*20*lcm(*(v.denominator for line in bands for v in line))
    for (a,b),(n,_) in R.histogram(shape,R.A,R.J).items():
        assert b>=1
        active={i:p[2:] for i,p in m.core.mixed.items() if p[0]<=a and p[1]<=b}
        assert active[70]==active[210]==(1,1,0)
        # The surviving part of rank one of 5 for the block. The ordinary
        # suppression rule is used if no lift reduction was requested.
        end5=Q(25-lifts,125)
        share5=(end5-Q(1,25))/(Q(1,5)-Q(1,25))
        assert 0<share5<=1
        discount=bands[int(b==1)][min(a,4)-1]
        for depth,share in ((1,share5),(2,1-share5)):
            if not share:continue
            entries=active.copy()
            for i in group[:1+z]:
                entries[i]=(depth,1,0)
            target=grouped if z and depth==1 else ordinary
            size=Q(n*factor)*share
            assert (size/den).denominator==1
            target.append((int(size),entries))
            if discount:
                assert (size*discount/den).denominator==1
                target.append((-int(size*discount),{i:p for i,p in entries.items() if p[0]==0}))
    left=R.experiment(caps,5,0)(order,ordinary)
    right=bundle.experiment(caps,group)(order,grouped) if z else dict.fromkeys(order,0)
    actual=m.price((0,(z,lifts,job)))
    diff=Counter()
    for i in order:
        top=left[i]+right[i]
        assert top>=0
        delta=actual[i]-(top+factor-1)//factor
        assert delta in (0,1),(z,lifts,caps,i,delta)
        diff[delta]+=1
    return diff


def run():
    assert sys.argv[3:]==["--signed"]
    m.install()
    results=Counter()
    kinds=Counter()
    clipped=Counter()
    for tag,cert in m.weights().items():
        code=m.code_for(tag)
        for key,v in cert:
            if key[0]!='p' or key[1]>=2:continue
            _,z,l,u,d,e,f,_=key
            req=m.request(key,code,m.cut)
            w,(mode,r,job)=req
            if z==0 and l>=3 and u%4==1:
                assert w==(112 if code[-2][1]=="N" else 120)
                clipped.update(integrate(key,req))
                continue
            assert not w
            assert mode==z and l>=2
            rho=int(m.allowed(250,0,code,None,m.cut))
            assert rho+int(m.allowed(250,1,code,None,m.cut))==1
            base=200+8*rho*(not(z==0 and u%2 and code[-2][1] in "CS"))+240*(z==0)+(40+200*(z==0))*(u%2)
            assert r==(5*(1-z+u%2)+int(code[-2][1]=="N") if d<=base else 0)
            assert not z or 7*(1000-e)>=2000
            results.update(direct(z,r,job))
            kinds[z,r]+=1
    print("clipped prices",sum(clipped.values()),sorted(clipped.items()))
    print("region and lift reduction",sorted(kinds.items()))
    print("distinct requests",direct.cache_info().currsize)
    print("tests",sum(kinds.values()),"prices",sum(results.values()))
    print("rounded excess",sorted(results.items()))
    print("PASS")


if __name__=="__main__":
    run()
