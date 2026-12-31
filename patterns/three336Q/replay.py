"""Replay the location of 336 after locating 280."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"all296DV":(172,30341),"even336DV":(344,39032),"three336Q":(202,25850)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*positive,gain,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert len(positive)==int(name!="three336Q")
        if positive:assert 0<=positive[0]<=296
        assert gain>=0 and v==b+c+gain
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from half280Q.replay import read as earlier
    parents=set(earlier("half280Q","signed"))
    assert len(parents)==688
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed")
        if name=="all296DV":expected={k for k in parents if k[3]=="2"}
        elif name=="even336DV":expected={k for k in parents if k[0] in "01"}
        else:
            assert len(parents)==172 and all(k[0]=="3" for k in parents)
            expected=set()
            for k in parents:
                y,u,e,h=map(int,k[4:])
                extra="N01234" if y==e!=0 and h and not u%3 else "R"
                expected.update(k+s for s in extra)
        assert set(a)==expected
        parents-={k[:8] for k in expected}
        print(name,n,count)
    assert not parents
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
