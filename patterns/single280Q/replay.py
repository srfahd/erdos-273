"""Verify the last joint placements of 240, 280, 336, 352, 400 and 420."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={"cross3C0":(31,4817),"cross3C":(32,5272),"single280Q":(18,2913)}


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
    from itertools import product
    rows={name:read(name,"signed") for name in blocks}
    start="3CL02021"
    assert ("remaining 1 "+start) in (root/"right3DFQ"/"check.txt").read_text().splitlines()
    print("block comparisons tests")
    for name,(n,count) in blocks.items():
        assert read(name,"fast")==rows[name]
        assert all(k.startswith(start) for k in rows[name])
        print(name,n,count)
    print("total",*(sum(v) for v in zip(*blocks.values())))
    used=set()
    for w,name in enumerate(("cross3C0","cross3C")):
        # Expand the first two tables as cylinders in normalized coordinates.
        first={}
        for k in rows[name]:
            p,i,r,f,e,d,z=k[8:]
            assert r=="3" and int(z)==w
            bits=[range(8) if u=="9" else (int(u),) for u in (p,i,f,e)]
            for addr in product(*bits):
                for a,b in product("DSF",repeat=2):
                    if {"G":a=="F","T":a=="S","S":b=="S","F":b=="F",
                        "E":a==b=="D","U":True,"P":b=="F","K":b=="D"}[d]:
                        first.setdefault((*addr,a,b),set()).add(k)

        raw=left=0
        for p,i,r,f,e,a,b in product((0,2),range(0,8,2),range(3,16,4),
                                     range(8),range(8),"DSF","DSF"):
            if (e%2 and b=="S") or (e%4==1 and b=="D"):continue
            raw+=1
            # Swap sibling eighths in quarters 1 and 2 independently.
            # In quarter 3 the swap is determined by the sixteenth of 352.
            options=set()
            for u,v in product((0,4),repeat=2):
                flip=(0,u,v,r&4)
                def perm(x):return x^flip[x%4]
                assert perm(r)%8==3
                options.add((p,perm(i),perm(f),perm(e),a,b))
            match=set().union(*(first.get(t,set()) for t in options))
            if match:
                used.update(match)
                continue
            left+=1
            assert a==b=="D"
            for digit in ("D","D","D","S","F"):  # 10,30,40,60,100
                final={start+f"{q}{j}3{m}{h}K{w}{digit}" for q,j,m,h,_,_ in options}
                found=final.intersection(rows["single280Q"])
                assert len(found)==1
                used.update(found)
        assert raw==13824 and left==(48,16)[w]
        print("R"+str(w),"placements",raw,"after first table",left,"after 280",0)
    assert used==set().union(*rows.values())
    print("remaining 0")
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
