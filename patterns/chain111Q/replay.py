"""Run the comparison tables from the common-digit argument through quarter 3."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from common111V.replay import verify

# Numbers count uses in the replay stages, including shared tables.
# Values are comparisons, tests per arithmetic mode, and full replay outputs.
stages = {
    "quarterDistinctV": (130,14241,24),
    "markLeftFV": (255,39524,146),
    "endD": (294,36304,47),
    "end0DDV": (442,49313,59),
    "supportX60V": (24,3146,9),
    "outsideX": (246,36421,43),
    "loc240X": (341,48468,40),
    "third70X": (266,35489,40),
    "extraDKX": (388,56310,65),
    "right240X": (751,98440,16),
    "place198DV": (120,8447,12),
    "tail378X": (362,43912,12),
    "half280Q": (1508,149557,16),
    "three336Q": (718,95223,12),
    "active180Q": (1314,156696,24),
    "inside180Q": (1030,143972,44),
    "right3240Q": (374,50785,20),
    "other420Q": (91,13945,20),
    "end0CQ": (210,28940,12),
    "half3CQ": (26,4332,12),
    "right3DFQ": (197,30356,16),
    "single280Q": (81,13002,12),
}


def initial():
    """Tables assuming distinct digits. Include the other orientations in each."""
    cases = {
        "union126": {f"{i:03b}" for i in range(8)},
        "union250": {p+d for p in ("101","111") for d in "ASLBC"},
        "unionOdd": {"101"+d for d in "PDAB"} | {"111"+d for d in "PDA013"},
        "union198": {p+d for p in ("101","111") for d in "BC"} |
                    {"101L0","101L1","101L3","111L"},
        "quarterDistinctV": {"L10"} | {d+p for d in "BC" for p in ("10","00","02")},
    }
    cases["unionThree"] = {p+"-"+m for p in cases["union198"] for m in ("330","378","396")}
    cases["allLeft"] = {p+"-"+q+d for p in ("101","111") for q in "013" for d in "LBC"}
    cases["allLeft"].remove("111-1L")
    cases["allLeft"].update("111-1L"+q for q in "013")
    cases["batchDistinctV"] = set()
    for p in ("101","111"):
        for d in "BCL":
            for m in (112,240,336,462,600):
                if (p,d,m)==("101","L",600):
                    continue
                split = (p=="111" and m==600) or (d=="L" and
                         (m==336 or (p=="101" and m in (112,240))))
                for q in ("013" if split else ("",)):
                    cases["batchDistinctV"].add(f"{p}{d}{q}-{m}")
    n = nt = 0
    for name,expected in cases.items():
        modes = []
        for mode in ("fast","signed"):
            records = {}
            for line in (root/name/(mode+".txt")).read_text().splitlines()[1:]:
                key,*values = line.split()
                count,*parts,margin = map(int,values)
                assert key not in records and count>0 and margin>0
                if name in ("union250","allLeft"):
                    assert len(parts)==2 and parts[1]>=0 and sum(parts)==margin
                else:
                    assert not parts
                records[key] = count
            assert set(records)==expected,name
            modes.append(records)
        assert modes[0]==modes[1]
        n += len(expected)
        nt += sum(records.values())
    assert (n,nt)==stages["quarterDistinctV"][:2]
    return cases


def initial_jobs(paths):
    for name in initial():
        for mode in ("fast","signed"):
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()


def bridge():
    """The two tables connecting the parity results and the even-270 replays."""
    for name,suffixes,n in (("markX60V","PR",1848),("supportX60V","S",1298)):
        expected = {p[0]+"XLB"+j+p[1]+s for p in ("00","02","10","30")
                    for j in "01" for s in suffixes}
        counts = []
        for mode in ("fast","signed"):
            data = (root/name/(mode+".txt")).read_text().splitlines()
            rows = [line.split() for line in data[1:1+len(expected)]]
            assert {r[0] for r in rows} == expected
            assert all(int(r[-1])>0 and int(r[1])>0 for r in rows)
            counts.append({r[0]:int(r[1]) for r in rows})
            if name=="supportX60V":
                assert data[9]=="m divisor allowed residues" and data[-1]=="PASS"
                assert len(data[10:-1])==14
        assert counts[0]==counts[1] and sum(counts[0].values())==n
    assert (root/"supportX60V"/"fast.txt").read_text().splitlines()[9:] == (
        root/"supportX60V"/"signed.txt").read_text().splitlines()[9:]


def bridge_jobs(paths):
    for name in ("markX60V","supportX60V"):
        for mode in ("fast","signed"):
            yield name,"check",mode,(*paths,"--"+mode)
        yield name,"audit","audit",()
        yield name,"review","review",(*paths,"--signed")
    yield "supportX60V","replay","replay",(*paths,"--signed")


def run(name,paths,workers):
    n,tests,outputs = stages[name]
    if name in ("quarterDistinctV","supportX60V"):
        if name=="supportX60V":
            bridge()
            tasks = list(bridge_jobs(paths))
        else:
            tasks = list(initial_jobs(paths))
        if paths:
            assert len(tasks)==outputs
            with ThreadPoolExecutor(max_workers=workers) as pool:
                for job in as_completed([pool.submit(verify,t) for t in tasks]):
                    print("MATCH",job.result(),flush=True)
        return
    folder = root/name
    cmd = [sys.executable,"-B","replay.py"]
    if name=="end0DDV":
        cmd.append("--with-330")
    if paths:
        cmd.extend(["--parallel",str(workers),"--full",*paths])
    text = subprocess.check_output(cmd,cwd=folder)
    table = (folder/"check.txt").read_bytes()
    key = "combined" if name=="markLeftFV" else "total"
    assert f"{key} {n} {tests}".encode() in table.splitlines()
    if paths:
        assert text.startswith(table)
        extra = text[len(table):].decode().splitlines()
        assert extra[-1]==f"PASS {outputs} transcripts",name
        assert sum(row.startswith("MATCH ") for row in extra)==outputs,name
    else:
        assert text==table,name


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full",nargs=2,type=Path,metavar=("NOTE25","UPDATE"))
    parser.add_argument("--parallel",type=int,default=3)
    parser.add_argument("--only",nargs="+",choices=list(stages))
    args = parser.parse_args()
    paths = tuple(p.resolve(strict=True) for p in args.full) if args.full else ()
    selected = args.only or list(stages)
    assert len(set(selected))==len(selected) and args.parallel>0
    print("stage comparisons regional-tests full-outputs")
    for name in selected:
        run(name,paths,args.parallel)
        print(name,*stages[name],flush=True)
    print("total",*(sum(v) for v in zip(*(stages[name] for name in selected))))
    print("PASS",len(selected),"stages","full" if paths else "records")
