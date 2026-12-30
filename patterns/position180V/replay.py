"""Reconcile both arithmetic runs and optionally rebuild each transcript."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
groups={"all180V":280,"absent180V":8,"third180V":14,"both180V":14,
        "bothDigitsV":91,"fifth180V":25,"closeBothV":17,"cross180V":28}
extra={"all180V":["direct","lifts"],"absent180V":["direct"],
       "third180V":["mapping"],"both180V":["transport"],"fifth180V":["audit3","transport","direct"],"closeBothV":["transport"],
       "cross180V":["direct","events"]}


def table(name,mode):
    header,*rows=(root/name/(mode+".txt")).read_text().splitlines()
    out={}
    for line in rows:
        rec=dict(zip(header.split(),line.split(),strict=True))
        tag=rec.get("geometry",""),rec["case"]
        assert tag not in out and int(rec["margin"])>0 and int(rec["tests"])>0
        if "base" in rec:
            assert int(rec["base"])+int(rec["credit"])==int(rec["margin"])
        out[tag]=int(rec["tests"])
    assert len(out)==groups[name]
    return out


def summary(names):
    print("directory comparisons tests")
    comparisons=tests=0
    for name in names:
        rows=table(name,"signed")
        assert rows==table(name,"fast")
        assert (root/name/"audit.txt").read_text().splitlines()[-1]=="PASS"
        print(name,len(rows),sum(rows.values()))
        comparisons+=len(rows)
        tests+=sum(rows.values())
    print("total",comparisons,tests)


def compare(name,mode,inputs):
    script=mode
    flags=[]
    if mode in ("fast","signed"):
        script="check"
        flags=[*inputs,"--"+mode]
    elif mode=="audit" and name not in ("all180V","absent180V","exchange540V"):
        flags=[*inputs,"--signed"]
    elif mode=="direct":
        flags=[inputs[0],"--signed"] if name not in ("all180V","absent180V") else ["--signed","2"]
    cmd=[sys.executable,"-B",script+".py",*flags]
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
    names=args.only or list(groups)
    summary(names)
    if args.full:
        inputs=[p.resolve(strict=True) for p in args.full]
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            jobs=[pool.submit(compare,name,mode,inputs) for name in names
                  for mode in ("signed","fast","audit",*extra.get(name,()))]
            for future in as_completed(jobs):
                print("MATCH",future.result(),flush=True)
        print("PASS",len(jobs),"transcripts")


if __name__=="__main__":
    main()
