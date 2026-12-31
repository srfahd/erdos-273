"""Integrate the 27 and 9 row supports, and the discount strips, directly."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
stats=Counter()


@cache
def rectangles(offset):
    from row270 import sieve
    A,J=sieve.A,sieve.J
    assert A>=8 and J>=5
    scale=3**(J-5)
    width,height=47*2**(A-8),41*scale
    # In a strip, restrict to labels without 5, keeping their own supports.
    sizes={m:(min(width,2**(A-a)),
              min(height,3**(J-b)) if m!=180 else 27*scale,e)
           for m,(a,b,*e) in sieve.mixed.items() if not offset or m%5}
    assert offset or sizes[270][1]==9*scale
    xx=sorted({0,width}|{s[0] for s in sizes.values()})
    yy=sorted({offset*scale,height}|{s[1] for s in sizes.values() if s[1]>offset*scale})
    return [((x-x0)*(y-y0),{m:e for m,(w,h,e) in sizes.items() if x<=w and y<=h})
            for x0,x in zip(xx,xx[1:]) for y0,y in zip(yy,yy[1:])]


@cache
def review(req):
    from row270 import sieve
    w,fixed,(z,d,job)=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==5 and d==(1,)
    assert shape==((47,)*41,5) and bands==(sieve.ZERO,sieve.ZERO)
    experiment=sieve.experiment(caps,5,0)
    gross=experiment(order,rectangles(0))
    a=caps[0]
    h1=max(0,Q(200-a,1000-a))
    h2=max(0,Q(400-a,1000-a))-h1
    strips=[(loss,experiment(order,rectangles(x)))
            for loss,x in ((h1,14),(h2,32)) if loss]
    result=check.price5(req)
    for n,cost in gross.items():
        # The lower estimate used for the saving is the difference
        # of two ceilings minus one, or zero. It is at most the direct
        # ceiling minus one and at least that ceiling minus two if positive.
        lo=cost-sum(h*max(0,p[n]-1) for h,p in strips)
        hi=cost+1-sum(h*max(0,p[n]-2) for h,p in strips)
        assert lo<=result[n]<=hi,(n,lo,result[n],hi)
        stats["positive strip prices"]+=int(lo<cost)
    stats["mixed prices"]+=len(gross)
    stats["orders"]+=1
    stats["strip integrals"]+=len(strips)


@cache
def supports(u,side):
    from row270 import sieve
    A,J=sieve.A,sieve.J
    U,V=2**(A-8),3**(J-5)
    cuts=((0,28,27,1),(32,35,54,2)) if u else ((0,3,54,1),(3,31,27,1))
    events=[]
    for start,end,top,den in cuts:
        sizes={m:(min(end*U,2**(A-a)) if m!=1008 or side=="L" else 12*U,
                  min(top*V,3**(J-b)),e)
               for m,(a,b,*e) in sieve.mixed.items()}
        xx=sorted({start*U,end*U}|{w for w,h,e in sizes.values() if start*U<w<end*U})
        yy=sorted({0,top*V}|{h for w,h,e in sizes.values()})
        for x0,x in zip(xx,xx[1:]):
            for y0,y in zip(yy,yy[1:]):
                n=(x-x0)*(y-y0)
                assert n%den==0
                events.append((n//den,{m:e for m,(w,h,e) in sizes.items() if x<=w and y<=h}))
    assert sum(n for n,labels in events if 1008 in labels)==U*V*27*(12 if side=="S" else 16)
    return events


@cache
def region3(u,side,req):
    from row270 import sieve
    w,fixed,(z,d,job)=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==3 and bands==(sieve.ZERO,sieve.ZERO)
    direct=sieve.experiment(caps,5,0)(order,supports(u,side))
    result=check.price(req,side)
    for n,v in direct.items():
        assert 0<=result[n]-v<=int(side=="S")
        stats["mixed prices"]+=1
    stats["orders"]+=1


def run():
    assert sys.argv[2:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for k,w in cert:
            if k[0]=="p" and k[1]==3:region3(k[3],tag[5],check.request(k,code,check.cut))
            if k[0]=="p" and k[1]==5:
                review(check.request(k,code,check.cut))
                stats["calls"]+=1
    for k,n in sorted(stats.items()):print(k,n)
    print("PASS")


if __name__=="__main__":run()
