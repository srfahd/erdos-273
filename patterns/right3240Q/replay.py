"""Verify thirds, the progression of 240 and quarter 0 at 352."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"common0Q":(56,7033),"right240Q":(72,8850),"right3240Q":(70,7569),
        "match352DV":(44,6497),"second352DV":(132,20836)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,*extra,g,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        if name in ("match352DV","second352DV"):
            assert len(extra)==1 and 0<=extra[0]<=296
        else:assert not extra
        assert min(c,g)>=0 and v==b+c+g
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from inside180Q.replay import read as earlier
    start=set(earlier("half180Q","signed"))
    assert len(start)==66
    expected={name:set() for name in blocks}
    survivors=set()
    for k in start:
        pair=k[0]+k[3]
        y,u,e,h=map(int,k[4:])
        assert pair in ("00","02","30") and y==e and u%3==0
        if pair=="00":
            suffix=("09","29","49") if h else ("99",)
            expected["match352DV"].update(k+s for s in suffix)
        elif pair=="02":
            suffix=("90","92","96","29","01","03","61","63") if h else ("09","29","6N","63")
            expected["second352DV"].update(k+s for s in suffix)
        if not y:
            expected["common0Q"].update(k+s+v for s in ("024" if pair=="30" and h else "9")
                                         for v in ("01" if k[1] in "DF" else "0"))
            continue
        survivors.add(k)
        if pair=="30":
            for r in "01234":
                suffix="012345" if r=="1" and k in ("3DL01011","3FL01011") else "9"
                expected["right3240Q"].update(k+r+s for s in suffix)
        else:
            expected["right240Q"].update(k+s for s in "H13")
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name],name
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    assert len(survivors)==36
    for pair in ("00","02","30"):
        assert sum(k[0]+k[3]==pair for k in survivors)==12
        print("remaining",pair,12)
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
