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


def direct(l,req):
    z,r,job=req
    shape,caps,order,bands=job
    assert shape==((2**(8-l),)*81,5)
    A,J=15,9
    # In a physical test of depth l the binary fibre contains 2**(A-l)
    # columns. The ternary coordinate always has 3**(J-1) rows.
    scale=lcm(*(x.denominator for row in bands for x in row))
    assert 1<=scale<=2000
    xx=[2**(A-a) for a in range(l,A+1)]+[0]
    yy=[3**(J-b) for b in range(1,J+1)]+[0]
    strips=[]
    for a,(x,x0) in enumerate(zip(xx,xx[1:]),l):
        for b,(y,y0) in enumerate(zip(yy,yy[1:]),1):
            area=(x-x0)*(y-y0)
            rank=min(a,4)-1
            base=bands[0][rank]
            peak=base+6*(bands[1][rank]-base)
            assert 0<=base<=peak<=1
            final=(x-x0)*max(0,y-max(y0,8*3**(J-3)))
            assert not final or b==1
            effective=base*(area-final)+peak*final
            assert (scale*effective).denominator==1
            strips.extend((a,b,area*scale,int(scale*effective)))
    assert sum(strips[2::4])==xx[0]*yy[0]*scale
    events=(fast.c_int64*len(strips))(*strips)
    if z:order=(70,210)+tuple(m for m in order if m not in (70,210))
    unit=2**A*3**J*scale*5**7*7**6*11**5
    for d in caps:unit*=1000-d
    raw=[0]*len(order)
    for mult,dep in ((4-r,1),(r,2)):
        if not mult:continue
        types=fast.mixed.copy()
        if dep==2:
            types[70]=(1,z,dep,1,0)
            if z:types[210]=types[70]
        labels=(fast.c_int*(5*len(order)))(*(v for m in order for v in types[m]))
        result=(fast.c_int64*(2*len(order)))()
        event=accel._pair if z and dep==1 else fast.price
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
        assert 0<=diff<=int(bool(r)),(m,diff)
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
            totals[k[1],req[1]]+=1
            if req in seen:continue
            seen.add(req)
            unique[k[1],req[1]]+=1
            diffs.update(direct(k[2],req))
    assert sum(diffs.values())==len(seen)*517
    print("tests",sorted(totals.items()),"unique",sorted(unique.items()))
    print("raw prices",sum(diffs.values()),"rounding differences",sorted(diffs.items()))
    print("PASS")


if __name__=="__main__":main()
