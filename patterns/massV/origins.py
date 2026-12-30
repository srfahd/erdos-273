"""Recover the regional orders of the six supplementary comparisons."""
from collections import Counter
import gzip
import json
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from all180V import check as t


def tests(cert):
    return {(tuple(k[:-1]),tuple(k[-1])) for k,w in cert if k[0]=="p"}


def audit():
    inherited=t.overrides()
    with gzip.open(here/"weights.gz") as f:orders,selected=json.load(f)
    assert len(orders)==len(set(map(tuple,orders)))
    assert len(selected)==6
    total=Counter()
    print("case inherited p H D eq")
    for label,cert in selected.items():
        cut,tag=label.split("-")
        source=t.certs(cut,inherited)[tag]+t.source.certs(cut)[tag]
        available=tests(source)
        counts=Counter()
        for k,w in cert:
            assert type(w) is int and w!=0 and (w>0 or k[0]=="eq")
            if k[0]=="p":
                assert type(k[-1]) is int and 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
            counts[k[0]]+=1
        chosen=tests(cert)
        assert len(chosen)==counts["p"] and chosen<=available
        print(label,len(available),*(counts[key] for key in ("p","H","D","eq")))
        total.update(counts)
    print("distinct orders",len(orders),"records",sorted(total.items()))
    print("PASS")


if __name__=="__main__":
    audit()
