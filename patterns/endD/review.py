"""Reintegrate the clipped prices on quarter 1 of the progression of 30."""
from collections import Counter
import sys
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
from markSmall60V import review

def run():
    assert sys.argv[3:]==["--signed"]
    check.install()
    assert review.m is check.m
    rates=Counter()
    tests=0
    computed={}
    for args,cert in check.weights():
        code=check.code_for(*args)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            if z or l<3 or u%4!=1:continue
            req=check.m.request(key,code,check.m.cut)
            w,fixed,original=req
            assert w==80 and fixed==(10,30,40,60,100,150,270)
            case=tuple(key[:7]),tuple(order),req
            if case not in computed:computed[case]=review.integrate(key,req)
            rates.update(computed[case])
            tests+=1
    print("clips",tests,"distinct",len(computed))
    print("prices",sum(rates.values()),"rounded excess",sorted(rates.items()))
    print("PASS")

if __name__=="__main__":
    run()
