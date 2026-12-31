"""Direct integration in the small regions, without truncating 1008."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from mark1008X import price as base
stats=base.stats


@cache
def region3(u,req):
    from row270 import sieve
    w,fixed,(z,d,job)=req
    shape,caps,order,bands=job
    assert not w and not fixed and z==3 and bands==(sieve.ZERO,sieve.ZERO)
    # The L rectangles are precisely the ordinary, unshortened supports.
    direct=sieve.experiment(caps,5,0)(order,base.supports(u,"L"))
    assert direct==check.price(req)
    stats["mixed prices"]+=len(direct)
    stats["orders"]+=1


def run():
    assert sys.argv[2:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    base.check=check
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for k,w in cert:
            if k[0]=="p" and k[1]==3:region3(k[3],check.request(k,code,check.cut))
            if k[0]=="p" and k[1]==5:
                base.review(check.request(k,code,check.cut))
                stats["calls"]+=1
    for k,n in sorted(stats.items()):print(k,n)
    print("PASS")


if __name__=="__main__":run()
