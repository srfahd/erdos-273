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
    "right240T":7,
    "leftOpp180T":2,
    "half336T":2,
    "finish240T":17,
    "left60T":4,
    "left40T":11,
    "left462T":5,
    "left336T":18,
    "left240T":3,
    "leftDigit240T":7,
    "digit70T":17,
    "opp336T":16,
    "join420T":2,
    "leftUnionT":43,
    "left126T":20,
    "match240T":13,
    "third240T":24,
    "join280T":26,
    "region240T":35,
    "double100T":48,
    "meet240T":30,
    "pure40T":99,
}


def table(name,mode):
    header,*rows=(root/name/(mode+".txt")).read_text().splitlines()
    assert header in ("case tests grouped base credit margin","case tests base credit margin","case tests grouped unions base credit margin")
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
