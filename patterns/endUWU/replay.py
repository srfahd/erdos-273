"""Replay the three blocks excluding UWU with a proper first witness set."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from chain101W.replay import verify

blocks={
    "quarterUWU":(100,13480),
    "armsUWU":(50,8136),
    "endUWU":(56,9028),
}


def records():
    print("block comparisons tests minimum-fast minimum-signed")
    for block,(count,size) in blocks.items():
        modes=[]
        for mode in ("fast","signed"):
            lines=(root/block/(mode+".txt")).read_text().splitlines()
            assert lines[0].split()==["case","tests","base","credit","margin"]
            rows=[row.split() for row in lines[1:]]
            assert count==len(rows)==len({r[0] for r in rows})
            assert sum(int(r[1]) for r in rows)==size
            for tag,n,b,c,v in rows:
                assert int(n)>0 and int(c)>=0 and int(b)+int(c)==int(v)>0
            modes.append(rows)
        assert [r[:2] for r in modes[0]]==[r[:2] for r in modes[1]]
        print(block,count,size,*(min(int(r[-1]) for r in rows) for rows in modes))
    print("blocks",len(blocks),"comparisons",sum(n for n,t in blocks.values()),
          "tests",sum(t for n,t in blocks.values()))
    print("PASS")


def jobs(paths):
    yield "endUWU","orbits","orbits",()
    for name in blocks:
        if paths:
            yield name,"review","review",(*paths,"--signed")
            for mode in ("fast","signed"):
                yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--full",nargs=2,metavar=("NOTE25","UPDATE"),type=Path)
    mode.add_argument("--audit",action="store_true")
    p.add_argument("--parallel",type=int,default=3)
    args=p.parse_args()
    records()
    if args.full or args.audit:
        paths=tuple(x.resolve(strict=True) for x in args.full or ())
        tasks=list(jobs(paths))
        assert len(tasks)==len({(n,transcript) for n,_,transcript,_ in tasks})
        assert len(tasks)==(13 if paths else 4)
        tasks.sort(key=lambda t:(t[1]!="review",t[0] not in ("quarterUWU","armsUWU")))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks),"transcripts")
