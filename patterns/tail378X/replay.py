"""Replay the location of 378 after locating 198."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"five378X":(46,5784),"pair378X":(194,23488),"tail378X":(122,14640)}


def read(name,mode):
    result={}
    keep=set()
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,*g,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        if name=="five378X":
            assert len(g)==2+dict(A=4,T=1,P=2,Q=2)[key[4]]
            assert v==sum(g[:2])+min(g[2:])
        elif name=="pair378X":
            assert len(g)==9+(key[7]=="A")
            assert v==sum(g[:8])+min(g[8:])
            if key[7]!="A" or sum(g[:8])<=0:keep.add(key[:-1])
        else:assert len(g)==8 and sum(g)==v
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result,keep


def table():
    parents={q+d+"L"+i for (q,i),d in product(("00","02","10","30"),"BCDF")}
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a,keep=read(name,"fast")
        assert (a,keep)==read(name,"signed")
        expected=set()
        if name=="five378X":
            for k in parents:
                suffixes=["A","T"]
                if k[0]=="0":
                    if k[1] in "BC":suffixes=["P0","P1","P2","Q","T"]
                    elif k[3]=="2":suffixes=["P9","Q","T"]
                expected.update(k+s for s in suffixes)
        elif name=="pair378X":
            for k,y,e,h in product(parents,"012","012","01"):
                if k[1]!="C" and (y=="2" or (y=="0" and e=="2")):continue
                base=k+y+e+h
                suffixes="PQ" if base in ("0DL2110","0FL2110") else "A"
                expected.update(base+s for s in suffixes)
            remaining=keep
            assert len(remaining)==30
        else:
            for k in remaining:
                for s in ("04" if k[0]==k[3]=="0" else k[0]):
                    for r in ("9" if k[0]=="3" or k[4:]=="000" else "0246" if k[3]=="2" else "024"):
                        expected.add(k+s+r)
            assert {k[:7] for k in a}==remaining
        assert set(a)==expected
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
