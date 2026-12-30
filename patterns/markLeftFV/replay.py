"""Verify the comparison tables from agreement to the single remaining digit."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from common111V import replay as first

# These counts exclude auxiliary statements not used to deduce the digit
# or the parities at 280 and 420. The four extra 240 tests are retained.
blocks={
    "even250FV":(7,1170), "leftRowFV":(10,1495), "right250FV":(10,1482),
    "fiveFV":(6,908), "evenLeftFV":(7,1122), "evenRightFV":(14,2680),
    "even112LFV":(1,114), "even112RFV":(2,212), "newLeftFV":(2,372),
    "newRightFV":(4,838), "right40FV":(2,308), "moreLeftFV":(1,265),
    "moreRightFV":(2,334), "markRightFV":(12,1558),
    "digitLeftFV":(6,1140), "markLeftFV":(14,2558),
    "even420V":(19,3105), "small280V":(34,5587),
}
support=("moreLeftFV","moreRightFV")
bitsets=("even250FV","leftRowFV","digitLeftFV","markLeftFV")


def read(name,mode):
    rows=(root/name/(mode+".txt")).read_text().splitlines()
    header=rows[0].split()
    assert header[:2]==["case","tests"] and header[-1]=="margin"
    keys=[]
    floors=[]
    for line in rows[1:]:
        data=line.split()
        assert len(data)==len(header)
        keys.append((data[0],int(data[1])))
        assert keys[-1][1]>0
        base=0
        if "base" in header:
            base=int(data[2])
            credit=int(data[3]) if "credit" in header else 0
            gains=list(map(int,data[3+int("credit" in header):-1]))
            assert base+credit+min(gains,default=0)==int(data[-1])
        floors.append(int(data[-1]))
    assert len({k for k,n in keys})==len(keys)
    assert min(floors)>0
    return keys,min(floors)


def table():
    first.check_records(True)
    n=tests=0
    print("additional-block comparisons tests minimum-fast minimum-signed")
    for name,(c,t) in blocks.items():
        keys,x=read(name,"fast")
        other,y=read(name,"signed")
        assert keys==other and len(keys)==c and sum(v for k,v in keys)==t
        print(name,c,t,x,y)
        n+=c
        tests+=t
    print("additional",n,tests)
    print("combined",102+n,14276+tests)


def jobs(paths,prices,previous):
    if previous:
        for j in first.jobs(paths,True):
            if j[1]!="review" or prices:yield j
    for name in blocks:
        for mode in first.modes:
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        if prices:yield name,"review","review",(*paths,"--signed")
        if name in bitsets:yield name,"bitsets","bitsets",()
        if name in (*support,"fiveFV"):
            for script in ("residues","split"):
                yield name,script,script,(*paths,"--signed")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    p.add_argument("--parallel",type=int,default=2)
    p.add_argument("--skip-prices",action="store_true",help="omit the separate price integrations")
    p.add_argument("--new-only",action="store_true",help="omit the previous 62 replays")
    args=p.parse_args()
    table()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        # Reconstruct the two input tables before processing their dependents.
        for name in support:
            print("MATCH",first.verify((name,"support","support",(*paths,"--signed"))),flush=True)
        tasks=list(jobs(paths,not args.skip_prices,not args.new_only))
        assert len(tasks)==len(set(tasks))
        tasks.sort(key=lambda t:(t[1]!="review",t[0]!="markLeftFV"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(first.verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks)+2,"transcripts")
