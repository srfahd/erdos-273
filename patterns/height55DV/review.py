"""Direct integration of both shortened supports and of the 126,378 union."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from end0BCDV import review as previous
from small280V import review as clipped
stats=Counter()


@cache
def rectangles():
    # Build the compressed rectangles at literal resolution, splitting
    # directly at 24 rows. No midpoint formula or second price order.
    from row270 import sieve
    A,J=sieve.A,sieve.J
    assert A>=8 and J>=5
    width,height=47*2**(A-8),41*3**(J-5)
    sizes={m:(min(width,2**(A-a)),
              min(height,3**(J-b)) if m not in (198,396) else 24*3**(J-5),e)
           for m,(a,b,*e) in sieve.mixed.items()}
    xx,yy=(sorted({0}|{s[i] for s in sizes.values()}) for i in range(2))
    assert xx[-1]==width and yy[-1]==height
    return [((x-x0)*(y-y0),{m:e for m,(w,h,e) in sizes.items() if x<=w and y<=h})
            for x0,x in zip(xx,xx[1:]) for y0,y in zip(yy,yy[1:])]


@cache
def review(req):
    from row270 import sieve
    w,fixed,(z,d,job)=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==5 and d==(1,)
    assert shape==((47,)*41,5) and bands==(sieve.ZERO,sieve.ZERO)
    direct=sieve.experiment(caps,5,0)(order,rectangles())
    result=check.price((24,req))
    assert direct.keys()==result.keys()
    for m in direct:
        diff=result[m]-direct[m]
        assert 0<=diff<=1
        stats["extra_units"]+=diff
    stats["prices"]+=len(result)
    stats["orders"]+=1


def run():
    assert sys.argv[3:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    previous.check=check
    clipped.m=previous.Clip
    merged,clips=set(),set()
    sums=Counter()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for key,w in cert:
            if key[0]!="p":continue
            _,z,l,u,d,e,f,order=key
            req=check.request(key,code,check.cut)
            flag,original=req
            width,fixed,(region,depths,job)=original
            assert region==z
            ninth=int(tag[-1])
            rows=range(1,243,3)
            meet=[x for x in rows if x%9==1 and x%27==1+3*ninth]
            assert bool(meet)==(ninth%3==0)
            if z==5 and check.height(tag)==24:
                assert flag==24
                review(original)
            elif z==1 and not meet:
                assert flag==2
                if req not in merged:
                    sums["unions"]+=sum(previous.direct(l,req).values())
                    merged.add(req)
            else:assert not flag
            if z==0 and l>=3 and u%4==1:
                assert width==88 and (270 in fixed)==(tag[1] in "DF")
                if original not in clips:
                    sums["clipped"]+=sum(clipped.integrate(key,original).values())
                    clips.add(original)
            else:assert not width and not fixed
    print("shortened",sorted(stats.items()))
    print("other prices",sorted(sums.items()))
    assert stats["prices"] and sums["unions"] and sums["clipped"]
    print("PASS")


if __name__=="__main__":run()
