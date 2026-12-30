"""Recompute signed prices for 516 surviving labels in pure Python, omitting 180."""
from concurrent.futures import ProcessPoolExecutor
from functools import cache
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from row270.sieve import task as direct

@cache
def setup():
    c=check.core
    check.install()
    assert c.task is not direct and c.mixed[180]==(2,2,1,0,0)
    assert 180 not in c.domain(check.cut)[0][1]
    return check.base.certificates(check.here,check.tags)


def replay(tag):
    cert=setup()
    retained=set(check.core.mixed)-{180}
    assert len(retained)==516
    code=check.code_for(tag)
    n=0
    for key,w in cert[tag]:
        if key[0]!='p':continue
        job=check.request(key,code,check.cut)
        shape,caps,order,bands=job
        suborder=tuple(m for m in key[-1] if m!=180)
        assert order==suborder+(180,) and len(suborder)==516 and set(suborder)==retained
        row=direct((shape,caps,suborder,bands))
        assert row|{180:0}==check.price(job)
        n+=1
    return tag,n,n*len(retained)


if __name__=="__main__":
    assert sys.argv[1:2]==["--signed"] and len(sys.argv)<=3
    count=0
    with ProcessPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)==3 else 2) as pool:
        for tag,n,increments in pool.map(replay,check.tags):
            print(tag,n,increments,flush=True)
            count+=n
    print("total",count,count*516)
    print("PASS")
