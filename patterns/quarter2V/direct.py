"""Recompute the signed prices of every weighted regional test using Python."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from row270.sieve import A, J, experiment, mixed


def activities():
    scale=2**(A-8)*3**(J-5)
    result=[]
    for x,y in product(range(1,A+1),range(J+1)):
        lo,hi=(Q(256,2**(x+1)) if x<A else 0),Q(256,2**x)
        start,end=(Q(243,3**(y+1)) if y<J else 0),Q(243,3**y)
        def box(w,h):
            return max(0,min(w,hi)-lo)*max(0,min(h,end)-start)
        # Integrate the rectangle of weight one and the strip of weight 1/2.
        n=Q(scale,2)*(2*box(32,27)+box(35,54)-box(32,54))
        if n>0:
            assert int(n)==n
            active={m:t[2:] for m,t in mixed.items()
                    if m not in (150,210) and m%2**(x+1) and m%3**(y+1)}
            result.append((int(n),active))
    assert sum(n for n,active in result)==35*27*scale
    return result


def run():
    assert sys.argv[2:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    points=activities()
    certs=check.certificates()
    jobs=set()
    for tag in check.tags:
        for key,v in certs[tag]:
            if key[:4]!=["p",3,1,3]:continue
            req=check.request(key,check.code_for(tag),"555T")
            used,(absent,depths,(shape,caps,order,bands))=req
            assert set(absent)=={150,210} and set(order[-2:])==set(absent)
            assert not any(bands[0]+bands[1]) and used==(1,)
            jobs.add(req)
    total=0
    assert jobs
    for req in jobs:
        _,(_,_,(_,caps,order,_))=req
        direct=experiment(caps,5,0)(order[:-2],points)
        assert direct|{150:0,210:0}==check.price(req)
        total+=len(direct)
    print("distinct weighted tests",len(jobs),"prices",total)
    print("PASS")


if __name__=="__main__":
    run()
