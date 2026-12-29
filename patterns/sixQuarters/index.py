"""Cross-check the saved tables. Only the separate verifiers prove the inequalities."""
from itertools import combinations
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
orientations={f"{i:03b}" for i in range(8)}
focus={"101","111"}
free={"000","001","100","110"}


def quarters(b):
    return "013" if b[0]=="1" else "012"


def extend(rows,suffixes):
    return {r+s for r in rows for s in suffixes}


def six():
    # Keep one representative for each unordered orbit of the binary swap.
    tags=set()
    for ori in focus:
        for i in (2,3):
            for x in combinations("0123",i):
                for y in combinations("0123",5-i):
                    tags.add("-".join((ori,"".join(x),"".join(y))))
    return tags


def swap(tag):
    bits,x,y=tag.split("-")
    def flip(s):
        return "".join(sorted(s.translate(str.maketrans("02","20"))))
    return "-".join((bits,flip(x),flip(y)))


def read(name,mode):
    path=root/name/(mode+".txt")
    header,*body=path.read_text().splitlines()
    out={}
    for line in body:
        row=dict(zip(header.split(),line.split(),strict=True))
        assert row.get("geometry","555T")=="555T"
        k=row["case"]
        assert k not in out
        n,v=int(row["tests"]),int(row["margin"])
        assert n>0 and v>0
        if "base" in row:
            assert int(row["base"])+int(row.get("credit",row.get("excess",0)))==v
        out[k]=(n,v)
    return out


q={b+r for b in orientations for r in quarters(b)}
p={b+r for b in orientations for r in ("4" if b not in focus else "013")}
t=extend(focus,"BC")|{"111L"}|extend({"101L"},"013")
specs=[
    ("pairSmall","",extend(orientations,"BRU")),
    ("union126","",orientations),
    ("sameSmall","",extend(orientations,"XSZ")),
    ("force126T","",{b+r for b in orientations for r in ("x" if b in free else quarters(b))}),
    ("quarters150","",q),
    ("fiveQuarters","",q),
    ("fiveQuarters","both-",orientations),
    ("sixQuarters","",six()),
    ("evenPair","",p),
    ("both250","",extend(orientations-focus,"4")),
    ("twoOdd","",p),
    ("union250","",extend(focus,"ASLBC")),
    ("unionOdd","",extend(focus,"PDA")|{"101B","1110","1111","1113"}),
    ("union198","",t),
    ("unionThree","",extend(t,("-330","-378","-396"))),
]
total=tests=0
print("table comparisons tests fast_min signed_min")
for name,prefix,expected in specs:
    a,b=(read(name,prefix+m) for m in ("fast","signed"))
    assert a.keys()==b.keys()
    if name=="sixQuarters":
        assert len(a)==56 and set(a)|{swap(k) for k in a}==expected
    else:
        assert set(a)==expected
    assert all(a[k][0]==b[k][0] for k in a)
    count=sum(n for n,v in a.values())
    print(name+("-both" if prefix else ""),len(a),count,
          min(v for n,v in a.values()),min(v for n,v in b.values()))
    total+=len(a)
    tests+=count
print("per mode",len(specs),"tables",total,"comparisons",tests,"tests")
if sys.argv[1:]==["--audits"]:
    extra=["liftR1","column126","cellsOdd","fiveDigits","sixDigits","unionPilot","trySix"]
    for name,prefix in [(d,p) for d,p,_ in specs]+[(d,"") for d in extra]:
        cmd=[sys.executable,"-B","audit.py"]+(["--both"] if prefix else [])
        got=subprocess.check_output(cmd,cwd=root/name)
        assert got==(root/name/(prefix+"audit.txt")).read_bytes(),name
    print("audits",len(specs)+len(extra))
else:
    assert not sys.argv[1:]
print("PASS")
