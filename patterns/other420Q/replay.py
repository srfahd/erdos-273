"""Verify the exclusion of B and the location of 420 for quarter 0."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"discount126Q":(4,578),"discount3126Q":(11,1517),"double126Q":(6,800),
        "half420Q":(28,4360),"other420Q":(42,6690)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,g,*extra,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert len(extra)==int("420" not in name)
        assert min(c,g,*extra)>=0 and v==b+c+g+sum(extra)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from right3240Q.replay import read as earlier
    start={k[:8] for name in ("right240Q","right3240Q") for k in earlier(name,"signed")}
    assert len(start)==36
    expected={name:set() for name in blocks}
    survivors=set()
    for k in start:
        q,d,i,h=k[0],k[1],k[3],k[7]
        assert q+i in ("00","02","30") and k[4]==k[6]!="0" and k[5] in "03"
        if d=="B":
            if k[5]=="0":expected["double126Q"].add(k+"90")
            elif q=="0":expected["discount126Q"].add(k+"90")
            else:
                suffixes=("999",) if h=="0" else (
                    "909","929","949","099","239","439","213","218","413","418")
                expected["discount3126Q"].update(k+s for s in suffixes)
        else:survivors.add(k)
        if q!="0":continue
        suffix="026" if i=="2" and d in "DF" and h=="1" else "9"
        expected["half420Q"].update(k+s for s in suffix)
        if i=="0":
            suffixes=("90","94") if d in "DF" and h=="1" else ("99",)
        elif d in "BC" and h=="0":suffixes=("90",)
        elif d in "DF" and h=="1":suffixes=("09","29","60")
        else:suffixes=("09","29","69")
        expected["other420Q"].update(k+s for s in suffixes)
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name],name
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    assert len(survivors)==24
    for pair in ("00","02","30"):
        subset=sorted(k for k in survivors if k[0]+k[3]==pair)
        assert len(subset)==8
        print("remaining",pair,len(subset),*subset)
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
