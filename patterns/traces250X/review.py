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
    review.m=check.base
    check.install()
    rates=Counter()
    seen=set()
    count=0
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            if z or l<3 or u%4!=1:continue
            remove,req=check.request(key,code,check.cut)
            w,fixed,original=req
            assert w==88-8*remove and (250 in fixed)!=remove and 270 not in fixed
            if remove:
                assert order[-2:]==[250,70]
                assert check.price((remove,req))==check.base.price(req)|{250:0}
            count+=1
            index=(l,u,d,e,f,tuple(order),req)
            if index not in seen:
                rates.update(review.integrate(key,req))
                seen.add(index)
    print("clipped",count,"distinct",len(seen))
    print("prices",sum(rates.values()),"rounded excess",sorted(rates.items()))
    print("PASS")


if __name__=="__main__":run()
