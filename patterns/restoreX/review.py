"""Independently integrate each distinct clipped test."""
from collections import Counter
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from small280V import review


def run():
    assert sys.argv[3:]==["--signed"]
    review.m=check
    check.install()
    rates=Counter()
    seen=set()
    count=0
    for tag,cert in (pair for stage in check.shapes for pair in check.weights(stage)):
        code=check.code_for(tag)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            if z or l<3 or u%4!=1:continue
            req=check.request(key,code,check.cut)
            w,fixed,original=req
            assert w==88 and 270 not in fixed
            count+=1
            index=(l,u,d,e,f,tuple(order),req)
            if index not in seen:
                rates.update(review.integrate(key,req))
                seen.add(index)
    print("clipped",count,"distinct",len(seen))
    print("prices",sum(rates.values()),"rounded excess",sorted(rates.items()))
    print("PASS")


if __name__=="__main__":run()
