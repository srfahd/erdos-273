"""Replay restrictions on 88, 400, 180 and four ternary digits after locating 336."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"freeQ1DV":(172,34169),"parity400Q":(688,68043),"active180Q":(196,19080),
        "meet198DV":(108,14058),"meet378DV":(42,6033),"meet02DV":(108,15313)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*extra,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        if name=="parity400Q":assert len(extra)==4
        elif name=="active180Q":assert len(extra)==1
        else:
            assert len(extra)==2 and 0<=extra[0]<=296
            extra=extra[1:]
        assert all(t>=0 for t in extra) and v==b+c+sum(extra)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from half280Q.replay import read as earlier
    parents=set(earlier("half280Q","signed"))
    assert len(parents)==688
    split=set()
    for k in parents:
        if k[0]!="3":continue
        y,u,e,h=map(int,k[4:])
        suffix="01234" if y==e!=0 and h and not u%3 else "R"
        split.update(k+s for s in suffix)
    expected={
        "freeQ1DV":{k for k in parents if k[0]=="1"},
        "parity400Q":parents,
        "active180Q":split,
        "meet198DV":{k for k in parents if k[0]+k[3]=="00" and k[4]!=k[6]},
        "meet378DV":{k for k in parents if k[0]+k[3]=="00" and k[4]==k[6] and int(k[5])%3},
        "meet02DV":{k for k in parents if k[3]=="2" and k[4]!=k[6]}}
    print("block comparisons tests")
    left=parents.copy()
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name]
        if name not in ("parity400Q","active180Q"):
            assert set(a)<=left
            left-=set(a)
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    for pair,n in (("00",22),("02",64),("30",172)):
        assert sum(k[0]+k[3]==pair for k in left)==n
        print("remaining",pair,n)
    assert len(left)==258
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
