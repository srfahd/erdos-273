"""Independent first hits on the full product, with and without the later bound on 540."""
from pathlib import Path
from math import prod
import json
import sys
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch111 import screen

def hits(rows):
    _,width,n=screen.split(rows)
    out=np.zeros(n,dtype=np.uint8)
    for j,(threshold,values) in enumerate(rows):
        assert max(threshold,sum(map(max,values)))<2**62
        a=np.array([0],dtype=np.int64)
        for col in values:
            a=(a+np.array(col,dtype=np.int64)[:,None]).ravel()
        assert a.size==n
        out[(out==0)&(a>=threshold)]=j+1
    packed=list(screen.bitsets(rows))
    for j,words in enumerate(packed):
        direct=np.packbits((out==((j+1)%len(packed))).reshape(-1,width),axis=1,bitorder="little")
        assert [int.from_bytes(b,"little") for b in direct]==words
    return out


def run(other=None):
    data=json.loads((here/"cuts.json").read_text())
    if other is not None:
        alt=json.loads(Path(other).read_text())
        assert list(data)==list(alt)
    hist=np.zeros(3,dtype=np.int64)
    projected={}
    filtered=0
    survivors=0
    print("case residual after-540")
    for tag,cuts in data.items():
        rows=screen.matrix(cuts)
        names=cuts[0]["gain"]
        counts=[len(c) for c in names.values()]
        assert prod(counts)==2488320 and len(counts)==10
        answers=hits(rows)
        thin=list(screen.narrow(rows))
        assert np.array_equal(answers,hits(thin))
        if other is not None:
            assert [r["source"] for r in cuts]==[r["source"] for r in alt[tag]]
            for a,b in zip(cuts,alt[tag]):
                assert list(a["gain"])==list(b["gain"])
                for key in names:assert list(a["gain"][key])==list(b["gain"][key])
            assert np.array_equal(answers,hits(screen.matrix(alt[tag])))
        hist+=np.bincount(answers,minlength=3)
        idx=np.flatnonzero(answers==0)
        if not len(idx):continue
        survivors+=1
        def values(name):
            j=list(names).index(name)
            return np.array(tuple(map(int,names[name])))[(idx//prod(counts[:j]))%counts[j]]
        idx=idx[values("540")!=10]
        print(tag,int((answers==0).sum()),len(idx))
        assert len(idx)>0
        filtered+=len(idx)
        for name in names:
            projected.setdefault(name,set()).update(map(int,np.unique(values(name))))
    print("domains",len(data),"surviving",survivors)
    print("total",int(sum(hist)),"first",int(hist[1]),"second",int(hist[2]),
          "residual",int(hist[0]),"after-540",filtered)
    for name,r in projected.items():print(name,*sorted(r))
    print("PASS")


if __name__=="__main__":
    assert len(sys.argv)<=2
    run(*sys.argv[1:])
