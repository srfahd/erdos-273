"""Cross-check the comparison tables of the two-position analysis.
The individual verifiers, not this table reader, check the inequalities.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from loss0100.confirm import key

sites=(0,1,3,5)
choices=Counter(key(*x) or str(x[0])*3+("D" if x[-1]==0 else "T")
                for x in product(sites,sites,sites,sites,sites,(0,3)))
all_cuts=set(choices)
assert len(choices)==35 and sum(choices.values())==2048
bits={format(n,"03b") for n in range(8)}
split=(bits-{"111"})|{"C","R","X"}
first={"555T","553T"}
second={"331B","333B","335B","551B","553B","555B","LSX"}
third={"00","01","551O"}
joint={"333T","335T"}
both=first|second|third
print("geometries",len(all_cuts),"nominal placements",sum(choices.values()))
for part in (both,all_cuts-both):
    print("cuts",len(part),"placements",sum(choices[c] for c in part),*sorted(part))


def table(name,mode):
    header,*body=(root/name/(mode+".txt")).read_text().splitlines()
    fields=header.split()
    out={}
    for line in body:
        row=dict(zip(fields,line.split(),strict=True))
        c=row.get("geometry",row.get("cut","555T"))
        label=c,row["case"]
        assert label not in out
        if name=="twoWeak":
            assert row["kind"]==("union" if c in joint else "both")
        tests,margin=int(row["tests"]),int(row["margin"])
        assert tests>0
        if "base" in row:
            assert int(row["base"])+int(row["credit"])==margin
        if name=="tryR0":
            assert margin<0
        else:
            assert margin>0
        out[label]=(tests,margin)
    return out


specs=[
    ("halve70",first,bits),
    ("halfGrid",all_cuts-first,bits),
    ("even210",all_cuts,bits),
    ("odd150all",all_cuts,bits),
    ("twoWeak",second|joint,split),
    ("unionFull",all_cuts-first-second-joint,bits),
    ("groupPriv",third,split),
    ("bothR1",{"555T"},bits),
    ("jointR0",all_cuts,{l+b for l in "OP" for b in bits}),
    ("unionR0",{"555T"},bits),
    ("unionGrid",all_cuts-{"555T"},bits),
    ("odd420R",all_cuts,bits),
    ("odd280R",all_cuts,bits),
    ("share28",all_cuts,bits),
    ("spread70",all_cuts,bits),
    ("tryR0",{"555T"},{"101","111"}),
]
print("directory comparisons tests fast_min signed_min")
counts=Counter()
for name,cuts,tags in specs:
    a,b=(table(name,m) for m in ("fast","signed"))
    assert set(a)==set(b)==set(product(cuts,tags))
    assert all(a[k][0]==b[k][0] for k in a)
    tests=sum(n for n,v in a.values())
    print(name,len(a),tests,min(v for n,v in a.values()),min(v for n,v in b.values()))
    if name!="tryR0":
        counts.update(comparisons=len(a),tests=tests)
print("positive per mode",counts["comparisons"],"comparisons",counts["tests"],"tests")
print("PASS")
