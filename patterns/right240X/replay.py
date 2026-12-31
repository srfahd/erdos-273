"""Replay both possible progressions of 270 under a small 240."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"small240X":(26,3806),"zone240X":(28,3528),
        "end240DX":(242,37010),"right240X":(455,54096)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*gain,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        if name in ("small240X","zone240X"):
            length={"A":3 if key[0]=="0" or key[:2] in ("3B","3C") else 4,
                    "B":1,"T":3,"P":2,"H":1,"J":1,"K":1}
            assert len(gain)==length[key[-1]] and v==b+c+min(gain)
        else:
            assert len(gain)==(6 if name=="end240DX" else 5) and v==b+c+sum(gain)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    tables={}
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed")
        tables[name]=set(a)
        print(name,n,count)
    parents={q+d+"L"+i for (q,i),d in product(("00","02","10","30"),"BCDF")}
    expected={x+s for x in parents for s in ("AB" if x[0]=="0" or x[:2] in ("3B","3C") else "A")}
    assert tables["small240X"]==expected
    for x in parents:
        suffix=[k[-1] for k in tables["zone240X"] if k[:4]==x]
        assert sorted("".join({"P":"HK","T":"HJK"}.get(s,s) for s in suffix))==list("HJK")
    assert {k[:4] for k in tables["zone240X"]}==parents
    leaves=set()
    for x,y,u,e,h in product(parents,"012","01234","012","01"):
        d=x[1]
        tag=x+y+u+e+h
        if d in "DF":
            if y+e not in ("00","01","10","11","12") or u not in "012":continue
            s="NS" if x[0]=="3" and tag[4:]=="1011" else "R"
        else:
            if d=="B" and (u=="4" or y+e not in ("00","01","10","11","21")):continue
            if d=="C" and u=="3":continue
            s="U"
            if x[0]=="3" and h=="1":
                if e!=y:s="A"
                elif u in "03":s="IN"
        leaves.update(tag+k for k in s)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    for name,location in (("end240DX","DF"),("right240X","BC")):
        expected={k for k in leaves if k[1] in location}
        assert tables[name]==expected
        parents-={k[:4] for k in expected}
        leaves-=expected
    assert not parents and not leaves
    print("remaining",len(leaves))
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
