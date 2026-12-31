"""Integrate the compressed six-row support directly and verify the row counts."""
from collections import Counter
from functools import cache
from pathlib import Path
from math import gcd
import sys
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import rows as check
else:
    import rows as check
m=check.m
stats=Counter()

@cache
def rectangles():
    # Build the compressed rectangles at literal resolution, splitting
    # directly at 6 rows. No midpoint formula or second price order.
    from row270 import sieve
    A,J=sieve.A,sieve.J
    assert A>=8 and J>=5
    width,height=47*2**(A-8),41*3**(J-5)
    sizes={m:(min(width,2**(A-a)),
              min(height,3**(J-b)) if m!=270 else 6*3**(J-5),e)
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
    result=check.price(req)
    assert direct.keys()==result.keys()
    for m in direct:
        diff=result[m]-direct[m]
        assert 0<=diff<=1
        stats["extra_units"]+=diff
    stats["prices"]+=len(result)
    stats["orders"]+=1


def run():
    assert sys.argv[2:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    expected=[]
    for tag,cert in m.weights():
        code=m.code_for(tag)
        for n in check.core.mixed:
            g=gcd(144,n)
            actual={r for r in range(g) if check.allowed(n,r,code,None,m.cut)}
            expected_set={r for r in range(g) if m.allowed(n,r,code,None,m.cut)}
            if n==270:
                assert expected_set=={3,9,15}
                expected_set={5,11,17}
            assert actual==expected_set
        tests=[k for k,w in cert if k[0]=="p"]
        expected.append((tag,len(tests)))
        for k in tests:
            if k[1]==5:
                review(m.request(k,code,m.cut))
                stats["calls"]+=1
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        data=(m.here/("rows-"+mode+".txt")).read_text().splitlines()
        values=[line.split() for line in data[1:]]
        assert expected==[(k,int(n)) for k,n,b,c,v in values]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in values)
        print(mode,min(int(v) for *_,v in values))
    print("PASS")


if __name__=="__main__":run()
