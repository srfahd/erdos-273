"""Independently transport the original CRT grid and count all three masks."""
from math import gcd,lcm
from pathlib import Path
import json
import sys
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from routes389 import audit as maps
from batchSmallDV.support import classify


def transfer():
    selected=set()
    joint=0
    pairs=0
    for a in range(36):
        for b in range(72):
            raw=maps.points(a,b)
            mapping=maps.relabel(raw)
            if mapping is None:continue
            pairs+=1
            first={mapping[x] for x in raw}
            if not selected:selected=first
            assert selected==first
            # For each possible original 198 in region 5 and 396 in 3
            # project the latter to 198 and lift the former to 396.
            M=lcm(144,396)
            R={t for t in range(M) if t%144 in raw}
            A={x%198 for x in R if maps.zone(mapping[x%144])==5}
            B={x%396 for x in R if maps.zone(mapping[x%144])==3}
            assert A and B
            for r in A:
                y=next(t for t in (r,r+198) if t%4==2)
                old={x for x in range(r,M,198) if x in R}
                assert old==R.intersection(range(y,M,396))
                for s in B:
                    assert R.intersection(range(s,M,396))
                    assert all(maps.zone(mapping[x%144])==3 for x in range(s%198,M,198))
                    joint+=1
    assert pairs==12 and selected==maps.T
    public=(here.parent/"markSmall60V"/"support.txt").read_text().splitlines()[3:-1]
    result=(here/"addresses.txt").read_text().splitlines()[1:]
    for before,after in zip(public,result,strict=True):
        n,d,*old=map(int,before.split())
        m,g,*new=map(int,after.split())
        assert m==n and g==gcd(m,144)
        expected={x%g for x in selected if x%d in old and (m!=198 or x%6!=3)}
        assert sorted(expected)==new
    print("frames",pairs,"198/396 exchanges",joint,"address rows",len(result))
    return selected


def audit_rows(live):
    data=json.loads((here.parent/"blendDV"/"cuts.json").read_text())
    reduced=json.loads((here/"cuts.json").read_text())
    totals=np.zeros(4,dtype=np.int64)
    assert data.keys()==reduced.keys()
    for tag,rows in data.items():
        schema=rows[0]["gain"]
        shape=tuple(map(len,schema.values()))
        open_mask=np.ones(shape,dtype=bool)
        for row in rows:
            scores=np.full(shape,row["base"],dtype=np.int64)
            assert abs(row["base"])+sum(max(col.values()) for col in row["gain"].values())<2**63
            for k,(m,axis) in enumerate(schema.items()):
                add=np.array([row["gain"][m][r] for r in axis],dtype=np.int64)
                scores+=add.reshape((1,)*k+(-1,)+(1,)*(len(shape)-k-1))
            open_mask&=(scores<=0)
        free=int(open_mask.sum())
        def axis(m):
            k=list(schema).index(str(m))
            return np.array(list(map(int,schema[str(m)]))).reshape((1,)*k+(-1,)+(1,)*(len(shape)-k-1))
        for n,d in ((180,12),(396,12),(448,8)):
            open_mask&=np.isin(axis(n),[x%d for x in live])
        initial=int(open_mask.sum())
        open_mask&=~((axis(198)==5)&(axis(396)==3))
        final=int(open_mask.sum())
        counts,_=classify(reduced[tag])
        assert counts[-1]==final
        totals+=np.array((open_mask.size,free,initial,final))
        print(tag,free,initial,final)
    print("total",*totals)


if __name__=="__main__":
    audit_rows(transfer())
    print("PASS")
