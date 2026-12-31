"""Replay the placements of 396, 462 and 280 after locating 378."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"need462DV":(16,1082),"place396DV":(116,12057),
        "tripleDV":(688,64806),"half280Q":(688,71612)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*gain,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert len(gain)==3*(name=="place396DV")
        assert v==b+c+sum(gain)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    parents={q+d+"L"+i for (q,i),d in product(("00","02","10","30"),"BCDF")}
    pair=set()
    triple=set()
    for k in parents:
        d=k[1]
        ninths={"B":"0312","C":"0142","D":"012","F":"012"}[d]
        for y,u in product("012",ninths):
            if d=="C" or (y!="2" and y+u!="02"):pair.add(k+y+u)
            for e,h in product("012","01"):
                if d=="B" and y+e not in ("00","01","10","11","21"):continue
                if d in "DF" and y+e not in ("00","01","10","11","12"):continue
                triple.add(k+y+u+e+h)
    assert {k[:4] for k in pair}=={k[:4] for k in triple}==parents
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed")
        expected={"need462DV":parents,"place396DV":pair}.get(name,triple)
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
