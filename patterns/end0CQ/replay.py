"""Verify the position of 352 and the exclusion of quarter 0 at 88."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"third352DV":(68,9924),"close02Q":(110,14636),"end0CQ":(32,4380)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,g,*extra,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert len(extra)==int(name!="close02Q")
        assert min(c,g,*extra)>=0 and v==b+c+g+sum(extra)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from right3240Q.replay import read as earlier
    from other420Q.replay import read as after
    start={k[:8] for name in ("right240Q","right3240Q") for k in earlier(name,"signed")}
    removed={k[:8] for name in ("discount126Q","discount3126Q","double126Q")
             for k in after(name,"signed")}
    assert len(start)==36 and removed=={k for k in start if k[1]=="B"}
    start-=removed
    assert len(start)==24
    expected={name:set() for name in blocks}
    survivors=set()
    for k in start:
        q,d,i,h=k[0],k[1],k[3],k[7]
        assert q+i in ("00","02","30") and k[4]==k[6]!="0" and k[5]=="0" and d in "CDF"
        if q=="3":
            survivors.add(k)
            if h=="0":codes=("999",)
            elif d=="C":codes="909 929 949 099 219 239 410 411 439".split()
            else:codes="909 920 921 949 099 210 211 239 410 411 439".split()
            expected["third352DV"].update(k+s[:2]+v+s[2] for s in codes
                                           for v in ("0" if d=="C" else "01"))
        elif d=="C":
            codes={"00":"99","01":"09 19 29 39 49","20":"09 19 29 39 69","21":"09 10 29 30 69"}
            expected["end0CQ"].update(k+s for s in codes[i+h].split())
        else:
            codes={"00":"9099 9299 9499","01":"0909 2909 0049 0249 0449 2049 2449 224f",
                   "20":"9009 9209 0409 2409 060f 260f","21":"0009 0209 0409 0609 2209 200f 240f 260f"}
            for r in codes[i+h].split():
                for v in ("012346" if r[3]=="f" else "9"):
                    expected["close02Q"].add(k+r[:3]+v)
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name],name
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    assert len(survivors)==8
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
