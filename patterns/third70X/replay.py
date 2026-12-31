"""Verify the placements at 180 and 240 and private lifts of 250."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V.replay import verify

blocks={
    "exposed352X/joint":(8,1298),"exposed352X/private":(8,1298),
    "third486X":(6,760),"mark1008X":(5,533),"other486X":(11,1150),
    "digitX":(102,13744),"traces250X":(24,3347),"cut70X":(66,8390),"third70X":(36,4969)
}


def read(block,mode):
    name,_,stage=block.partition("/")
    file=root/name/(mode+("-"+stage if stage else "")+".txt")
    lines=file.read_text().splitlines()
    data={}
    if stage:
        assert lines[-1]=="PASS"
        assert lines[-2]==("minimum 141" if stage=="joint" else "minimum 12 10 6")
        lines=lines[:-2]
    for line in lines[1:]:
        key,n,*nums=line.split()
        assert key not in data and int(n)>0
        data[key]=int(n)
        if stage:
            gap,cap,*bounds=map(int,nums)
            assert cap>0
            if stage=="joint":assert gap>0 and len(bounds)==1 and bounds[0]>=141
            else:
                x,y,z=bounds
                assert x>=12 and y>=10 and z>=6 and x+y+z>=29
        else:
            b,c,v,*bounds=map(int,nums)
            assert b+c==v and c>=0 and v>0
            if name=="traces250X":
                x,y=bounds
                lo={"A0":(7,19),"D0":(6,17),"A1":(2,4),"D1":(2,5)}[key[-2:]]
                assert x>=lo[0] and y>=lo[1]
            else:assert not bounds
    assert (len(data),sum(data.values()))==blocks[block]
    return data


def table():
    print("block comparisons tests")
    tags={}
    for block,(n,count) in blocks.items():
        first=read(block,"fast")
        assert first==read(block,"signed")
        tags[block]=set(first)
        print(block,n,count)
    def cross(*axes):return {"".join(t) for t in product(*axes)}
    head=cross(("0XL0","0XL2","3XL0"),"01")
    assert tags["third486X"]==head
    assert tags["exposed352X/joint"]==tags["exposed352X/private"]
    assert tags["exposed352X/joint"]=={q+"XLB"+h+i+"S" for (q,i),h in product(("00","02","10","30"),"01")}
    assert tags["mark1008X"]==cross(("3XL01",),("L9","S0","S2","S4","S6"))
    raw=set()
    for prefix,s,r in product(head-{"3XL01"},"048C","0246"):
        # C is sixteenth 12. Project to one of the two sibling pairs.
        rep="0" if s in "08" else "4"
        hits=[k for k in tags["other486X"] if k[:5]==prefix and k[5] in ("9",rep)
              and k[6] in ("9",r)]
        assert len(hits)==1
        raw.add(hits[0])
    assert raw==tags["other486X"]
    assert tags["digitX"]==(cross(head,"D",("9P",))|cross(head,"AD","023467","F")
                            |cross(head,"D","0246","S"))
    assert tags["traces250X"]==cross(head,"AD","01")
    assert tags["cut70X"]=={k+d+e+(i if k=="3XL01" and e!="0" else "9")
                            for k,d,e,i in product(head,"AD","0246","0246")}
    assert tags["third70X"]==cross(head,"D","023467")
    print("total",sum(n for n,v in blocks.values()),sum(v for n,v in blocks.values()))
    print("PASS")


def jobs(paths,prices):
    for block in blocks:
        name,_,stage=block.partition("/")
        for mode in ("fast","signed"):
            extra=("--"+stage,) if stage else ()
            yield name,"check",mode+("-"+stage if stage else ""),(*paths,"--"+mode,*extra)
        if stage=="private":continue
        yield name,"audit","audit",()
        if not prices:continue
        yield name,"review","review",(*paths,"--signed")
        if name in ("third486X","mark1008X","other486X"):
            yield name,"price","price",(paths[0],"--signed")
        if name in ("cut70X","third70X"):
            yield name,"split","split",(*paths,"--signed")

if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    p.add_argument("--skip-prices",action="store_true",help="omit additional integrations")
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        print("MATCH",verify(("supportX60V","check","signed",(*paths,"--signed"))),flush=True)
        tasks=list(jobs(paths,not args.skip_prices))
        tasks.sort(key=lambda t:(t[1]!="split",t[1]!="price"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks)+1,"transcripts")
