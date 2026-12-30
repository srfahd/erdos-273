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
    "double40":4,
    "even270T":25,
    "even280T":12,
    "half420T":3,
    "left250T":11,
    "right270T":27,
    "left330T":9,
    "moreRightT":36,
    "share100T":9,
    "half280T":18,
    "left198T":12,
    "cross100T":10,
    "digit100T":9,
    "other100T":3,
    "alsoRightT":24,
    "private270T":27,
    "meet270T":3,
    "row270T":3,
    "same100T":1,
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
    for mode in ("fast","signed"):
        header,*rows=(root/"joint023"/(mode+".txt")).read_text().splitlines()
        assert header=="region case tests grouped base credit margin"
        data={}
        for line in rows:
            z,t,n,g,b,c,v=line.split()
            assert (z,t) not in data and int(v)==int(b)+int(c)<0
            data[z,t]=int(n),int(g)
        assert set(data)=={("0",f"3-{p}-h") for p in ("00","10","11")}|{("1","0"),("1","3")}
        if mode=="fast":saved=data
        assert data==saved
    print("diagnostic",len(data),*map(sum,zip(*data.values())))


def compare(name,mode,inputs):
    script="audit" if mode=="audit" else "check"
    if name=="joint023":script="diagnostic"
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
    parser.add_argument("--only",nargs="+",choices=[*groups,'joint023'])
    args=parser.parse_args()
    summary()
    if args.full:
        inputs=[p.resolve(strict=True) for p in args.full]
        names=sorted(args.only or [*groups,"joint023"],key=lambda n:groups.get(n,5),reverse=True)
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            jobs=[pool.submit(compare,name,mode,inputs) for name in names
                  for mode in ("fast","signed","audit") if name!="joint023" or mode!="audit"]
            for future in as_completed(jobs):
                print("MATCH",future.result(),flush=True)
        print("PASS",len(jobs),"transcripts")
    elif args.only:
        parser.error("--only requires --full")


if __name__=="__main__":
    main()
