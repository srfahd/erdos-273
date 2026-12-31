"""Integrate the compressed heights 24 and 36 directly and verify every price in region 5."""
from collections import Counter
from functools import cache
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
m=check
stats=Counter()

@cache
def rectangles(flag):
    # Build the compressed rectangles at literal resolution, splitting
    # directly at 24 or 36 rows. No interpolation or second price order.
    from row270 import sieve
    A,J=sieve.A,sieve.J
    assert A>=8 and J>=5
    width,height=47*2**(A-8),41*3**(J-5)
    sizes={m:(min(width,2**(A-a)),
              min(height,3**(J-b)) if m!=180 else (36 if flag else 24)*3**(J-5),e)
           for m,(a,b,*e) in sieve.mixed.items()}
    if flag:del sizes[270]
    xx,yy=(sorted({0}|{s[i] for s in sizes.values()}) for i in range(2))
    assert xx[-1]==width and yy[-1]==height
    return [((x-x0)*(y-y0),{m:e for m,(w,h,e) in sizes.items() if x<=w and y<=h})
            for x0,x in zip(xx,xx[1:]) for y0,y in zip(yy,yy[1:])]


@cache
def review(req):
    from row270 import sieve
    flag,(w,fixed,(z,d,job))=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==5 and d==(1,)
    assert shape==((47,)*41,5) and bands==(sieve.ZERO,sieve.ZERO)
    direct=sieve.experiment(caps,5,0)(order,rectangles(flag))
    if flag:assert direct.get(270,0)==0
    direct.setdefault(270,0)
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
        tests=[k for k,w in cert if k[0]=="p"]
        expected.append((tag,len(tests)))
        for k in tests:
            if k[1]==5:
                review(m.request(k,code,m.cut))
                stats["calls"]+=1
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        data=(m.here/(mode+".txt")).read_text().splitlines()
        values=[line.split() for line in data[1:]]
        assert expected==[(k,int(n)) for k,n,b,c,v in values]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in values)
        print(mode,min(int(v) for *_,v in values))
    print("PASS")


if __name__=="__main__":run()
