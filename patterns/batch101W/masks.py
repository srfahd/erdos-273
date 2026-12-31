"""Compare every projected address with direct integer sums and both arithmetic modes."""
from pathlib import Path
from math import prod
import sys,json
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchDKX.masks import hits
from batch111 import screen


def run(other=None):
    data=json.loads((here/"cuts.json").read_text())
    if other is not None:
        alt=json.loads(Path(other).read_text())
        assert list(data)==list(alt)
    print("case tests tuples residual after-single-coordinate after-pairs")
    total=remaining=single=pair=tests=0
    for tag,cuts in data.items():
        rows=screen.matrix(cuts)
        names=cuts[0]["gain"]
        counts=[len(c) for c in names.values()]
        assert len(counts)==9
        answers=hits(rows)
        thin=list(screen.narrow(rows))
        assert np.array_equal(answers,hits(thin))
        if other is not None:
            assert len(cuts)==len(alt[tag])
            for a,b in zip(cuts,alt[tag]):
                assert (a["source"],a["tests"])==(b["source"],b["tests"])
                assert list(a["gain"])==list(b["gain"])
                for key in names:assert list(a["gain"][key])==list(b["gain"][key])
            assert np.array_equal(answers,hits(screen.matrix(alt[tag])))
        # For a fixed cut with nonnegative gains the best pair uses
        # its two largest gains. Compute this for every assignment.
        n=prod(counts)
        assert len(answers)==n
        one=np.ones(n,dtype=bool)
        two=one.copy()
        for need,values in rows:
            assert 0<need<2**32
            largest=np.zeros(n,dtype=np.uint32)
            nxt=largest.copy()
            for i,column in enumerate(values):
                assert min(column)==0
                x=np.array([min(need,v) for v in column],dtype=np.uint32)
                X=x.reshape(1,-1,1)
                shape=(-1,counts[i],prod(counts[:i]))
                A=largest.reshape(shape)
                B=nxt.reshape(shape)
                np.maximum(B,np.minimum(A,X),out=B)
                np.maximum(A,X,out=A)
            one&=largest<need
            two&=nxt<need-largest
        assert np.all((answers!=0)|two) and np.all(one|~two)
        idx=np.flatnonzero(answers==0)
        nt=sum(c["tests"] for c in cuts)
        tests+=nt
        total+=n
        remaining+=len(idx)
        single+=int(one.sum())
        pair+=int(two.sum())
        print(tag,nt,n,len(idx),int(one.sum()),int(two.sum()))
        for i,k in enumerate(names):
            projection=np.array(list(map(int,names[k])))[(idx//prod(counts[:i]))%counts[i]]
            if len(np.unique(projection))!=counts[i]:
                print(" support",k,*map(int,np.unique(projection)))
    print("total",tests,total,remaining,single,pair)
    print("additional vs singles",single-remaining,"vs pairs",pair-remaining)
    print("PASS")


if __name__=="__main__":
    assert len(sys.argv)<=2
    run(*sys.argv[1:])
