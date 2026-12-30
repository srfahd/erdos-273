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
    "place280V":7,
    "place250V":12,
    "proper270T":20,
    "place240V":28,
    "place378V":21,
    "place336V":35,
    "pair600V":7,
    "place330V":28,
    "right600V":21,
    "finish100V":70,
    "low600V":36,
    "place112V":28,
    "place198V":28,
    "leftHalfV":28,
    "cross420V":14,
    "leftPairV":28,
    "rightHalfV":35,
    "left336V":28,
    "alignRightV":14,
    "triple420V":20,
    "closePilotV":25,
    "half180V":23,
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
    for mode in ("fast","signed"):
        path=root/"joint111"/("audit-"+mode+".txt")
        lines=path.read_text().splitlines()
        assert lines[-1]=="PASS" and len(lines[1:-2])==189
        rows=[s.split() for s in lines[1:-2]]
        assert len({(t[0],t[1]) for t in rows})==189
        assert min(int(t[-1]) for t in rows)>0 and sum(int(t[-2]) for t in rows)==18310
    print("joint111 direct comparisons 189 tests 18310")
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
    script="audit" if mode.startswith("audit") else "check"
    flag="--fast" if mode.endswith("fast") else "--signed"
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
    parser.add_argument("--only",nargs="+",choices=["joint111",*groups])
    args=parser.parse_args()
    summary()
    if args.full:
        inputs=[p.resolve(strict=True) for p in args.full]
        names=sorted(args.only or ["joint111",*groups],key=lambda n:groups.get(n,189),reverse=True)
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            jobs=[pool.submit(compare,name,mode,inputs) for name in names
                  for mode in (("fast","signed","audit-fast","audit-signed") if name=="joint111"
                               else ("fast","signed","audit"))]
            for future in as_completed(jobs):
                print("MATCH",future.result(),flush=True)
        print("PASS",len(jobs),"transcripts")
    elif args.only:
        parser.error("--only requires --full")


if __name__=="__main__":
    main()
