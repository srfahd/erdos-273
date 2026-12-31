"""Verify the second set of comparisons on ternary digits and the position of 180."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"meet30DV":(175,26501),"meet378twoDV":(126,17339),"meet378threeDV":(157,23521),
        "active0180Q":(44,4965),"opposite180Q":(64,8948),"opposite0180Q":(44,5892),
        "half180Q":(66,9009),"outer180Q":(102,12407),"inner180Q":(120,16636),
        "second180Q":(66,9296),"inside180Q":(66,9458)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*extra,g,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        if name in ("active0180Q","half180Q","meet378twoDV"):
            assert len(extra)==1 and 0<=extra[0]<=296
        else:assert not extra
        assert min(c,g)>=0 and v==b+c+g
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def parents():
    from half280Q.replay import read as earlier
    from active180Q.replay import read as previously
    left=set(earlier("half280Q","signed"))
    for name in ("freeQ1DV","meet198DV","meet02DV","meet378DV"):
        excluded=set(previously(name,"signed"))
        assert excluded<=left
        left-=excluded
    assert len(left)==258
    return left


def table():
    expected={name:set() for name in blocks}
    survivors=set()
    for k in parents():
        pair=k[0]+k[3]
        y,u,e,h=map(int,k[4:])
        assert pair in ("00","02","30")
        if y!=e:
            assert pair=="30"
            suffix={"999"}
            if h and not u%3:
                suffix={"099","299","499"}
                if y*e:
                    suffix={"099","909","929","949","219","239","439"}
                    suffix.update({"413","418"} if k=="3DL01021" else {"419"})
            expected["meet30DV"].update(k+s for s in suffix)
            continue
        if pair=="30":expected["opposite180Q"].add(k)
        if u%3:
            assert pair!="00"
            if pair=="02":expected["meet378twoDV"].update(k+s for s in "026")
            else:
                suffix={"999"} if not h else {"099","299","499"}
                if h and y:
                    suffix={"099","909","929","949","239","439","413","418"}
                    suffix.update({"213","218"} if k=="3DL01211" else {"219"})
                expected["meet378threeDV"].update(k+s for s in suffix)
            continue
        survivors.add(k)
        expected["half180Q"].add(k)
        if pair=="30":
            for name,digits in (("outer180Q","H13"),("inner180Q","H137")):
                expected[name].update(k+s+v for s in (digits if h*y else "R") for v in "012")
        else:
            for name in ("active0180Q","opposite0180Q"):expected[name].add(k)
            expected["second180Q" if pair=="02" else "inside180Q"].update(k+v for v in "012")
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name],name
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    assert len(survivors)==66
    for pair in ("00","02","30"):
        assert sum(k[0]+k[3]==pair for k in survivors)==22
        print("remaining",pair,22)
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
