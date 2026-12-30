"""Check paired transcripts and optionally reproduce each calculation from weights."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
groups={
    "left112T":9,
    "high180T":2,
    "low180T":2,
    "union198T":6,
    "union126T":3,
    "moreLeftT":41,
    "digit180T":10,
    "low112T":1,
    "low280T":8,
    "right112T":1,
    "high240T":6,
    "right180T":5,
    "again100T":14,
    "third70T":3,
    "left180T":8,
    "even180T":15,
    "match180T":1,
    "low240T":5,
}


def table(name,mode):
    header,*rows=(root/name/(mode+".txt")).read_text().splitlines()
    assert header in ("case tests grouped base credit margin","case tests base credit margin")
    out={}
    for line in rows:
        tag,n,*mid,b,c,floor=line.split()
        assert len(line.split())==len(header.split())
        assert tag not in out and int(n)>0 and int(b)+int(c)==int(floor)>0
        out[tag]=(int(n),int(mid[0]) if mid else 0)
    assert len(out)==groups[name]
    return out


def summary():
    print("directory comparisons tests grouped")
    comparisons=tests=grouped=0
    for name in groups:
        rows=table(name,"signed")
        assert rows==table(name,"fast")
        n,g=map(sum,zip(*rows.values()))
        assert (root/name/"audit.txt").read_text().splitlines()[-1]=="PASS"
        print(name,len(rows),n,g)
        comparisons+=len(rows)
        tests+=n
        grouped+=g
    print("total",comparisons,tests,grouped)


def compare(name,mode,inputs):
    script="audit" if mode=="audit" else "check"
    flag="--fast" if mode=="fast" else "--signed"
    cmd=[sys.executable,"-B",script+".py",*inputs,flag]
    actual=subprocess.check_output(cmd,cwd=root/name)
    path=root/name/(mode+".txt")
    expected=path.read_bytes()
    if expected!=actual:
        diff=unified_diff(expected.decode().splitlines(),actual.decode().splitlines(),
                          str(path),"computed",lineterm="")
        raise ValueError("\n".join(diff))
    return f"{name}/{path.name}"


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--parallel",type=int,default=2)
    parser.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    parser.add_argument("--only",nargs="+",choices=list(groups))
    args=parser.parse_args()
    summary()
    if args.full:
        inputs=[p.resolve(strict=True) for p in args.full]
        names=sorted(args.only or list(groups),key=lambda n:groups.get(n,5),reverse=True)
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            jobs=[pool.submit(compare,name,mode,inputs) for name in names
                  for mode in ("fast","signed","audit")]
            for future in as_completed(jobs):
                print("MATCH",future.result(),flush=True)
        print("PASS",len(jobs),"transcripts")
    elif args.only:
        parser.error("--only requires --full")


if __name__=="__main__":
    main()
