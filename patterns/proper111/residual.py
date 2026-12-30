"""Recount the restricted part of the 14-dimensional product from the exact cuts."""
from collections import Counter
from itertools import product
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
# Values use the transformed coordinates in batch111/export.py.
axes={112:"02",180:"01*",198:"1",240:"01",250:"0",270:"01",280:"02",
      330:"1",336:"01",378:"1",396:"1",420:("00","10","11"),462:"1",600:"01"}


def addresses():
    for values in product(*axes.values()):
        yield dict(zip(axes,values,strict=True))


def read():
    old=json.loads((root/"batch111/cuts.json").read_text())
    extra=json.loads((root/"joint111/extra.json").read_text())
    assert set(old)==set(extra)=={f"111-{a}-{q}" for a in ("012","013")
                                 for q in range(4) if (a,q)!=("012",2)}
    for t in old:
        rows=old[t]+extra[t]
        for row in rows:
            assert set(map(int,row["gain"]))==set(axes)
            assert all(set(vals)<=set(row["gain"][str(m)]) for m,vals in axes.items())
        yield t,rows


def score(a,rows):
    return max(r["base"]+sum(r["gain"][str(m)][v] for m,v in a.items()) for r in rows)


if __name__=="__main__":
    print("domain tuples excluded remaining 270=0 270=1")
    total=Counter()
    peaks=[]
    for t,rows in read():
        peaks.append(max(r["base"]+sum(max(r["gain"][str(m)][v] for v in vv)
                                       for m,vv in axes.items()) for r in rows))
        assert peaks[-1]<=0
        counts=Counter(a[270] if score(a,rows)<=0 else "out" for a in addresses())
        n=sum(counts.values())
        assert n==576
        print(t,n,counts["out"],n-counts["out"],counts["0"],counts["1"])
        total.update(counts)
    n=sum(total.values())
    assert n==4032
    print("total",n,total["out"],n-total["out"],total["0"],total["1"])
    print("largest earlier score",max(peaks))
