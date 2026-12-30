"""Check the 111 comparisons, optionally including the common-digit results."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
# Each pair gives the number of comparisons and the total number of regional tests.
blocks={
    "n5V":(2,292), "n5LeftV":(7,980), "cut40V":(6,703),
    "finishDistinctV":(16,2100), "leftDigitsV":(9,1255),
    "even88V":(10,1289), "even88V/three":(1,101),
    "distinct240V":(6,860), "cut240V":(14,2315),
}
extension={
    "grouped40V":(9,1247), "leftCommon40V":(6,867),
    "ninthFV":(6,860), "exteriorFV":(8,1092), "left250FV":(2,315),
}
modes=("fast","signed")


def check_records(extended=False):
    n=tests=0
    floors=[]
    print("block comparisons tests minimum-fast minimum-signed")
    for block,(count,size) in (blocks|extension if extended else blocks).items():
        name,_,script=block.partition("/")
        rows=[]
        for mode in modes:
            path=root/name/((script+"-" if script else "")+mode+".txt")
            lines=path.read_text().splitlines()
            data=([["outside",*lines[-1].split()]] if script else
                  [line.split() for line in lines[1:]])
            assert len(data)==count==len({r[0] for r in data})
            assert sum(int(r[1]) for r in data)==size
            for r in data:
                assert len(r) in (3,5) and int(r[-1])>0
                if len(r)==5:assert int(r[2])+int(r[3])==int(r[-1])
            rows.append(data)
        assert [r[:2] for r in rows[0]]==[r[:2] for r in rows[1]]
        bounds=[min(int(r[-1]) for r in data) for data in rows]
        print(block,count,size,*bounds)
        floors.append(bounds)
        n+=count
        tests+=size
    assert (n,tests)==((102,14276) if extended else (71,9895))
    print("total",n,tests,*map(min,zip(*floors)))


def jobs(paths,extended=False):
    for block in (blocks|extension if extended else blocks):
        name,_,script=block.partition("/")
        for mode in modes:
            yield name,script or "check",(script+"-" if script else "")+mode,(*paths,"--"+mode)
        if not script:yield name,"audit","audit",()
    for name in ("n5V","n5LeftV","cut40V","finishDistinctV"):
        yield name,"review","review",(*paths,"--signed")
    for mode in modes:
        yield "distinct240V","review","review-"+mode,(*paths,"--"+mode)
    yield "cut240V","split","split",(*paths,"--signed")
    if extended:
        for name in extension:
            yield name,"review","review",(*paths,"--signed")
        for name in ("grouped40V","leftCommon40V"):
            yield name,"split","split",(*paths,"--signed")
        yield "grouped40V","directions","directions",()
        yield "common111V","columns","columns",()
        yield "leftCommon40V","exposed","exposed",()
        for sub in ("permutation","free"):
            for mode in modes:
                yield "leftCommon40V",sub,sub+"-"+mode,(*paths,"--"+mode)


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
    p.add_argument("--extended",action="store_true")
    args=p.parse_args()
    check_records(args.extended)
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        tasks=list(jobs(paths,args.extended))
        assert len(tasks)==(62 if args.extended else 33)
        # Start the literal integrations early. Each comparison has a fresh interpreter.
        tasks.sort(key=lambda t:(t[1]!="review",t[0]!="exteriorFV"))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks),"transcripts")
