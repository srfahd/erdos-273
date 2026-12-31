"""Check the distinct-digit contradiction, including the 25-label support lemma."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from chain101W import replay as first

extra={
    "outside352W":(10,1379), "column420W":(2,158), "left420W":(14,1993),
    "union420W":(1,137), "end420KW":(49,9324), "end420HW":(36,5957),
}


def support():
    for mode in first.modes:
        lines=(root/"support101W"/(mode+".txt")).read_text().splitlines()
        initial=[row.split() for row in lines[1:8]]
        assert [r[0] for r in initial]==["L009","L029","L109","L309","L300","L302","L304"]
        assert sum(int(r[1]) for r in initial)==940
        assert all(int(r[-1])>0 for r in initial if r[0]!="L309")
        tail=lines[lines.index("label absence divisor residues")+1:-1]
        floors={int(r[0]):int(r[1]) for r in map(str.split,tail)}
        assert len(tail)==len(floors)==25 and min(floors.values())>0
        assert {352,400}<=floors.keys() and lines[-1]=="PASS"
        print("support101W",mode,"tests",940,"compulsory",len(floors),
              "absence-352",floors[352],"absence-400",floors[400])


def records():
    support()
    first.check_records()
    print("block comparisons tests minimum-fast minimum-signed")
    for block,(count,size) in extra.items():
        modes=[]
        for mode in first.modes:
            lines=(root/block/(mode+".txt")).read_text().splitlines()
            rows=[row.split() for row in lines[1:]]
            assert count==len(rows)==len({r[0] for r in rows})
            assert sum(int(r[1]) for r in rows)==size
            for row in rows:
                assert len(row)==len(lines[0].split())
                assert int(row[-1])>0
                if len(row)>3:assert sum(map(int,row[2:-1]))==int(row[-1])
                assert all(int(n)>=0 for n in row[3:-1])
            modes.append(rows)
        assert [r[:2] for r in modes[0]]==[r[:2] for r in modes[1]]
        print(block,count,size,*(min(int(r[-1]) for r in rows) for rows in modes))
    both=first.blocks|extra
    print("comparison blocks",len(both),"comparisons",sum(n for n,t in both.values()),
          "tests",sum(t for n,t in both.values()))
    print("PASS")


def jobs(paths):
    for name in ("support101W",*extra):
        for mode in first.modes:
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        script="split" if name in ("outside352W","left420W") else "review"
        yield name,script,script,(*paths,"--signed")
        if name in ("end420KW","end420HW"):
            yield name,"fees","fees",()


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--full",nargs=2,metavar=("NOTE25","UPDATE"),type=Path)
    p.add_argument("--parallel",type=int,default=3)
    p.add_argument("--last",action="store_true",help="skip 77 transcripts covered by chain101W")
    args=p.parse_args()
    records()
    if args.full:
        paths=tuple(x.resolve(strict=True) for x in args.full)
        tasks=list(jobs(paths))
        assert len(tasks)==30
        if not args.last:tasks.extend(first.jobs(paths))
        assert len(tasks)==len({(n,transcript) for n,_,transcript,_ in tasks})
        assert len(tasks)==(30 if args.last else 107)
        tasks.sort(key=lambda t:(t[1] not in ("review","split"),t[0] not in ("end420KW","end420HW")))
        with ThreadPoolExecutor(max_workers=args.parallel) as pool:
            pending=[pool.submit(first.verify,t) for t in tasks]
            for f in as_completed(pending):print("MATCH",f.result(),flush=True)
        print("PASS",len(tasks),"transcripts")
