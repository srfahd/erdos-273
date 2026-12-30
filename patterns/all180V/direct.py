"""Cross-check one regional price per geometry by deleting 180 from the list."""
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
    assert c.task is not direct and c.mixed[180]==(2,2,1,0,0)
    return check.overrides()


def replay(item):
    i,cut=item
    tag=check.tags[i%len(check.tags)]
    cert=check.certs(cut,setup())[tag]
    retained=set(check.core.mixed)-{180}
    assert len(retained)==516
    code=check.prev.code_for(tag)
    keys=[key for key,w in cert if key[0]=='p']
    k=keys[i%len(keys)]
    job=check.request(k,code,cut)
    shape,caps,order,bands=job
    suborder=tuple(m for m in k[-1] if m!=180)
    assert order==suborder+(180,) and len(suborder)==516 and set(suborder)==retained
    row=direct((shape,caps,suborder,bands))
    assert row|{180:0}==check.price(job)
    return cut,tag,k[1],i%len(keys)


if __name__=="__main__":
    assert sys.argv[1:2]==["--signed"] and len(sys.argv)<=3
    count=0
    with ProcessPoolExecutor(max_workers=int(sys.argv[2]) if len(sys.argv)==3 else 2) as pool:
        for record in pool.map(replay,enumerate(check.cuts)):
            print(*record,flush=True)
            count+=1
    print("total",count,count*516)
    print("PASS")
