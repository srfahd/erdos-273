"""Verify the exclusion of 396 from the half of 28 in quarter 3 of 88."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"even396Q":(8,1428),"half3DFQ":(6,1080),"half3CQ":(12,1824)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,g,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert min(c,g)>=0 and v==b+c+g
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from end0CQ.replay import read as earlier
    start={k[:8] for k in earlier("third352DV","signed")}
    assert start=={"3"+d+"L0"+y+"0"+y+h for d in "CDF"
                   for y in ("12" if d=="C" else "1") for h in "01"}
    expected={name:set() for name in blocks}
    survivors=set()
    for k in start:
        if k[-1]=="1":
            survivors.add(k)
            continue
        expected["even396Q"].update(k+h for h in "01")
        if k[1]=="C":
            expected["half3CQ"].update(k+s for s in ("09","29","49","13","33","37"))
        else:
            expected["half3DFQ"].update(k+"9"+i+"39" for i in "024")
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name],name
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    assert len(survivors)==4
    print("remaining",len(survivors),*sorted(survivors))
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
