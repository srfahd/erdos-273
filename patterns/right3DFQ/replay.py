"""Verify the reduction to three distinct thirds in the progression of 42."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"right3420C":(26,4420),"join3CQ":(10,1573),"cross3Q":(68,10287),"right3DFQ":(93,14076)}


def read(name,mode):
    result={}
    for row in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
        key,*vals=row.split()
        n,b,c,g,*extra,v=map(int,vals)
        assert n>0 and v>0 and key not in result
        assert len(extra)==int(name in ("right3420C","join3CQ"))
        assert min(c,g,*extra)>=0 and v==b+c+g+sum(extra)
        result[key]=n
    assert (len(result),sum(result.values()))==blocks[name],name
    return result


def table():
    from end0CQ.replay import read as earlier
    start={k[:8] for k in earlier("third352DV","signed")}
    assert start=={"3"+d+"L0"+y+"0"+y+h for d in "CDF"
                   for y in ("12" if d=="C" else "1") for h in "01"}
    from half3CQ.replay import read as second
    done={k[:8] for name in ("half3CQ","half3DFQ") for k in second(name,"signed")}
    assert done=={k for k in start if k[-1]=="0"}
    start-=done
    expected={name:set() for name in blocks}
    survivors=set()
    for k in start:
        if k[1]=="C":
            codes="09 90 92 94 41 43 47 29".split()
            expected["right3420C"].update(k+"1"+s for s in codes)
            if k[4]=="2":
                survivors.add(k)
                continue
            codes="09 90 92 94 41 43 47 21 23 27".split()
            expected["right3420C"].update(k+"0"+s for s in codes)
            expected["join3CQ"].update(k+s for s in "909 929 949 099 213 233 237 413 433 437".split())
        else:
            for w in "012":
                name="cross3Q" if w=="0" else "right3DFQ"
                rows=expected[name]
                def add(i,f,e,d):rows.add(k+"9"+i+"3"+f+e+d+w)
                add("9","9","1","U")
                for i in "024":
                    add(i if w!="2" else "9","9","3","K")
                    split=w=="0" and i!="0" or w=="1" and i=="4"
                    for f in ("0123467" if split else "9"):add(i,f,"7","K")
                for e in "024":
                    add("9","9",e,"F")
                    if k[1]=="F":
                        for d in "SEGT":add("9","9",e,d)
                        continue
                    for d in "SD":
                        split=e!="0" and ((d=="D" and w=="0") or
                                          (w=="1" and (d=="S" or e=="4")))
                        for i in ("024" if split else "9"):add(i,"9",e,d)
                        if split and e=="2":add("2","9","6",d)
                if k[1]=="D":add("9","9","9","A")
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        a=read(name,"fast")
        assert a==read(name,"signed") and set(a)==expected[name],name
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    assert survivors=={"3CL02021"}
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
