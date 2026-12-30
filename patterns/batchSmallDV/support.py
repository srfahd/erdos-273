"""Independent enumeration by broadcasting each row over the full grid."""
from pathlib import Path
import math
import json
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent


def classify(rows):
    schema=rows[0]["gain"]
    shape=tuple(map(len,schema.values()))
    hit=np.zeros(shape,dtype=bool)
    counts=[]
    for row in rows:
        gain=row["gain"]
        assert list(gain)==list(schema)
        assert abs(row["base"])+sum(max(g.values()) for g in gain.values())<2**63
        value=np.full(shape,row["base"],dtype=np.int64)
        for i,(name,axis) in enumerate(schema.items()):
            assert list(axis)==list(gain[name]) and min(gain[name].values())>=0
            value+=np.array(list(gain[name].values()),dtype=np.int64).reshape(
                (1,)*i+(-1,)+(1,)*(len(shape)-1-i))
        mask=value>0
        counts.append(np.count_nonzero(mask & ~hit))
        hit|=mask
    survivors=~hit
    count=np.count_nonzero(survivors)
    assert sum(counts)+count==math.prod(shape)
    projections={}
    for i,(name,axis) in enumerate(schema.items()):
        freq=survivors.sum(axis=tuple(k for k in range(len(shape)) if k!=i))
        projections[name]={k:int(n) for k,n in zip(axis,freq) if n}
        assert sum(projections[name].values())==count
    return [hit.size,*counts,count],projections


def run():
    data=json.loads((here/"cuts.json").read_text())
    lines=(here/"screen.txt").read_text().splitlines()
    assert len(data)==12
    margins=[]
    print("tag lower-bound-for-198=3 residual narrower-projections")
    for (tag,rows),line in zip(data.items(),lines[1:],strict=False):
        result,projections=classify(rows)
        assert line.split()==[tag,*map(str,result),"0"]
        row=rows[0]
        margin=row["base"]+row["gain"]["198"]["3"]
        assert margin>0 and row["source"]=="placements"
        margins.append(margin)
        assert "3" not in projections["198"]
        if tag[0]=="0":
            assert "4" not in projections["180"]
            assert set(projections["240"])<=set("0 6 10 12 22".split())
        smaller=[name+"="+",".join(freq) for name,freq in projections.items()
                 if len(freq)<len(row["gain"][name])]
        print(tag,margin,result[-1],*smaller,flush=True)
    assert len(margins)==12
    print("minimum",min(margins))
    print("PASS")


if __name__=="__main__":
    run()
