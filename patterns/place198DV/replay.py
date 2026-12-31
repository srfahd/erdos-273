"""Replay the location of 198 under the four parity restrictions."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"fourOddDV":(16,1238),"zone198DV":(88,6443),"place198DV":(16,766)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*gain,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert len(gain)==4*(name=="fourOddDV")
        assert v==b+c+min(gain,default=0)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    parents={q+d+"L"+i for (q,i),d in product(("00","02","10","30"),"BCDF")}
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed")
        if name=="zone198DV":
            expected=set()
            for tag,step,r in product(parents,"AB",range(9)):
                d=tag[1]
                ninth=r%3
                if d=="B" and ninth==0 and r:ninth=3
                if d=="C" and ninth==1 and r!=1:ninth=4
                if d!="C" and ninth==2:ninth=1
                expected.add(tag+step+str(ninth))
            assert set(a)==expected
        else:assert set(a)==parents
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    print("PASS")


def jobs(paths):
    for name in reversed(blocks):
        for mode in ("fast","signed"):
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        yield name,"review","review",(*paths,"--signed")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        tasks=list(jobs(paths))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks),"transcripts")
