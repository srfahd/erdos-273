"""Literal rectangular strips and raw price averages in both large regions."""
from collections import Counter
from math import lcm
import sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from pairedFast import accel
from loss0100 import fast
from end0BCDV import review as unions


def direct(l,req):
    flag,z,job=req
    shape,caps,order,bands=job
    assert bands[0]==bands[1] and shape==((2**(8-l),)*81,5)
    if flag:
        target=flag,((),(),(1,(1,),job))
        assert z==1 and check.price(req)==unions.check.price(target)
        return unions.direct(l,target)
    A,J=15,9
    # In a physical test of depth l the binary fibre contains 2**(A-l)
    # columns. The ternary coordinate always has 3**(J-1) rows.
    scale=lcm(*(x.denominator for x in bands[0]))
    assert 1<=scale<=2000
    xx=[2**(A-a) for a in range(l,A+1)]+[0]
    yy=[3**(J-b) for b in range(1,J+1)]+[0]
    strips=[]
    for a,(x,x0) in enumerate(zip(xx,xx[1:]),l):
        for b,(y,y0) in enumerate(zip(yy,yy[1:]),1):
            area=(x-x0)*(y-y0)
            rate=bands[0][min(a,4)-1]
            assert 0<=rate<=1 and (scale*rate).denominator==1
            strips.extend((a,b,area*scale,int(area*scale*rate)))
    assert sum(strips[2::4])==xx[0]*yy[0]*scale
    events=(fast.c_int64*len(strips))(*strips)
    if z:order=(70,210)+tuple(m for m in order if m not in (70,210))
    unit=2**A*3**J*scale*5**7*7**6*11**5
    for d in caps:unit*=1000-d
    raw=[0]*len(order)
    for mult,dep in (((4,1),) if z else ((3,1),(1,2))):
        types=fast.mixed|{70:(1,0,dep,1,0)}
        labels=(fast.c_int*(5*len(order)))(*(v for m in order for v in types[m]))
        result=(fast.c_int64*(2*len(order)))()
        event=accel._pair if z else fast.price
        assert not event(*caps,labels,len(strips)//4,events,result)
        data=bytes(result)
        for i in range(len(order)):
            val=int.from_bytes(data[16*i:16*i+16],sys.byteorder,signed=True)
            assert val>=0
            raw[i]+=mult*val
    ans=Counter()
    for i,m in enumerate(order):
        val=(raw[i]*10**16+4*unit-1)//(4*unit)
        diff=check.price(req)[m]-val
        assert 0<=diff<=int(not z),(m,diff)
        ans[diff]+=1
    return ans


def main():
    assert sys.argv[3:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    totals=Counter()
    unique=Counter()
    diffs=Counter()
    seen=set()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,w in cert:
            if k[0]!="p" or k[1]>=2:continue
            req=check.request(k,code,check.cut)
            totals[k[1],req[0]]+=1
            if req in seen:continue
            seen.add(req)
            unique[k[1],req[0]]+=1
            diffs.update(direct(k[2],req))
    assert sum(diffs.values())==len(seen)*517
    print("tests",sorted(totals.items()),"unique",sorted(unique.items()))
    print("raw prices",sum(diffs.values()),"rounding differences",sorted(diffs.items()))
    print("PASS")


if __name__=="__main__":main()
