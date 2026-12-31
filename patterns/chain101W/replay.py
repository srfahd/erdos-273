"""Verify the comparison tables from orientation 101 to the digit of 280."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import subprocess
import sys
if not __debug__:raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parents[1]
blocks={
    "rightDistinctW":(12,1624), "digit60W":(12,1632), "avoid270W":(12,1636),
    "lift270W":(2,324), "place240W":(14,1733), "finish240W":(4,530),
    "restrict70W":(6,885), "match88W":(27,3790), "cross70W":(13,2175),
    "quarter240W":(20,3060), "fiveGainW":(7,1185), "narrow240W":(22,2691),
    "finishJ30W":(12,1974), "lift400W":(29,4105), "end400W":(10,1649),
    "half280W":(1,121), "private280W":(1,95), "union280W":(2,295),
}
modes=("fast","signed")


def check_records():
    n=tests=0
    floors=[]
    print("block comparisons tests minimum-fast minimum-signed")
    for block,(count,size) in blocks.items():
        rows=[]
        for mode in modes:
            path=root/block/(mode+".txt")
            lines=path.read_text().splitlines()
            data=[line.split() for line in lines[1:]]
            assert len(data)==count==len({r[0] for r in data})
            assert sum(int(r[1]) for r in data)==size
            for r in data:
                assert len(r) in (3,5,10) and int(r[-1])>0
                assert sum(map(int,r[2:-1]))==int(r[-1]) or len(r)==3
                assert all(int(x)>=0 for x in r[3:-1])
            rows.append(data)
        assert [r[:2] for r in rows[0]]==[r[:2] for r in rows[1]]
        bounds=[min(int(r[-1]) for r in data) for data in rows]
        print(block,count,size,*bounds)
        floors.append(bounds)
        n+=count
        tests+=size
    print("total",n,tests,*map(min,zip(*floors)))


def jobs(paths):
    for name in blocks:
        for mode in modes:
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        if name=="place240W":
            for mode in modes:yield name,"review","review-"+mode,(*paths,"--"+mode)
        elif name=="rightDistinctW":yield name,"review","review",()
        elif name not in ("match88W","cross70W","half280W","private280W"):
            yield name,"review","review",(*paths,"--signed")
        if name=="finish240W":
            for mode in modes:yield name,"union","union-"+mode,(*paths,"--"+mode)
        if name=="end400W":yield name,"orbits","orbits",()
        if name in ("restrict70W","match88W","cross70W","half280W","private280W"):
            yield name,"split","split",(*paths,"--signed")


def verify(job):
    name,script,transcript,args=job
    cwd=root/name
    out=subprocess.check_output([sys.executable,"-B",script+".py",*args],cwd=cwd)
    path=cwd/(transcript+".txt")
    if out!=path.read_bytes():raise ValueError("Transcript mismatch in "+str(path))
    return str(path.relative_to(root))


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,metavar=("NOTE25","UPDATE"),type=Path)
    p.add_argument("--parallel",type=int,default=2)
    args=p.parse_args()
    check_records()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        tasks=list(jobs(paths))
        assert len(tasks)==77
        tasks.sort(key=lambda t:(t[1] in ("check","audit"),t[0] not in ("narrow240W","match88W","place240W")))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks),"transcripts")
