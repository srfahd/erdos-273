"""Integrate the compressed supports of 180 and 270 cell by cell."""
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
    from row270 import sieve
    A,J=sieve.A,sieve.J
    assert A>=8 and J>=5
    u,v=2**(A-8),3**(J-5)
    width,height=47*u,41*v
    sizes={m:(min(width,2**(A-a)),min(height,3**(J-b)),e)
           for m,(a,b,*e) in sieve.mixed.items()}
    xx=sorted({0,32*u,43*u}|{s[0] for s in sizes.values()})
    yy=sorted({0,18*v}|{s[1] for s in sizes.values()})
    assert xx[-1]==width and yy[-1]==height
    def active(x,y):
        here={m:e for m,(w,h,e) in sizes.items() if x<=w and y<=h}
        if flag=="C":
            if x>32*u and y>18*v:here.pop(180,None)
        else:
            assert flag=="P"
            if x>43*u:
                for n in (180,270):here.pop(n,None)
        return here
    events=[((x-x0)*(y-y0),active(x,y)) for x0,x in zip(xx,xx[1:]) for y0,y in zip(yy,yy[1:])]
    for n,total in ((180,1134 if flag=="C" else 1161),(270,423 if flag=="C" else 387)):
        assert sum(size for size,labels in events if n in labels)==u*v*total
    return events


@cache
def review(flag,req):
    from row270 import sieve
    w,fixed,(z,d,job)=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==5 and d==(1,)
    assert shape==((47,)*41,5) and bands==(sieve.ZERO,sieve.ZERO)
    direct=sieve.experiment(caps,5,0)(order,rectangles(flag))
    result=check.price(flag,req)
    assert direct.keys()==result.keys()
    for m in direct:
        diff=result[m]-direct[m]
        assert 0<=diff<=(2 if flag=="C" else 1)
        stats[flag+" excess "+str(diff)]+=1
    stats["prices"]+=len(result)
    stats["orders"]+=1


def run():
    assert sys.argv[2:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    expected=[]
    for tag,cert in m.weights():
        flag,code=m.code_for(tag)
        tests=[k for k,w in cert if k[0]=="p"]
        expected.append((tag,len(tests)))
        for k in tests:
            if k[1]==5:
                review(flag,m.request(k,code,m.cut))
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
