"""Reduce 70 grids, then compare their GPU decisions with the original bitsets."""
from argparse import ArgumentParser
from collections import Counter
import gzip
import json
from pathlib import Path
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch111 import screen
from rank100W import compact, verify


def load(name):
    with gzip.open(here/(name+".gz")) as f:
        return json.load(f)


def domains():
    signed=load("signed")
    expected={q+h+d+y+s for q,s in ("00","10","20","30","03","13","33")
              for h,y in ("00","01","10","11","12") for d in "GU"}
    assert set(signed)==expected
    for name,key in (("30G10","UWU"),("30U10","FWF")):
        assert signed[name]==verify.read("cuts")[key]
    return signed


def expand(partial,group,axes):
    # The first address changes fastest on the device.
    indices=[]
    for m,choices in axes.items():
        labels=[u for values in group[m].values() for u in values]
        idx={u:j for j,values in enumerate(group[m].values(),1) for u in values}
        assert len(labels)==len(idx) and set(labels)<=set(choices)
        indices.append([idx.get(u,0) for u in choices])
    keep=np.pad(partial==0,(1,0),constant_values=False)
    return keep[np.ix_(*reversed(indices))].ravel()


def check(path):
    signed,fast=domains(),load("fast")
    assert list(signed)==list(fast)
    small,groups=compact.reduce_all(signed)
    assert groups==compact.reduce_all(fast)[1]
    result=np.memmap(path,mode="r",dtype=np.uint8)
    assert result.size==verify.total(small)
    start=0
    stats=Counter()
    print("tag best-base source nominal reduced undecided expanded")
    for tag,rows in signed.items():
        best=max(rows,key=lambda r:r["base"])
        assert len(rows)==len(fast[tag])==(4 if tag[-1]=="3" else 6)
        for r,s in zip(rows,fast[tag]):
            assert (r["tests"],r["source"])==(s["tests"],s["source"])
            assert list(r["gain"])==list(s["gain"])
            assert all(list(v)==list(s["gain"][k]) for k,v in r["gain"].items())
        matrix=screen.matrix(rows)
        full=list(screen.bitsets(matrix))
        assert full==list(screen.bitsets(screen.matrix(fast[tag])))
        _,width,n=screen.split(matrix)
        assert n==75497472
        count=sum(map(int.bit_count,full[-1]))
        if tag in small:
            partial=verify.matches(small[tag])
            size=partial.size
            assert np.array_equal(partial.ravel(),result[start:start+size])
            start+=size
            undecided=int(np.count_nonzero(partial==0))
            live=expand(partial,groups[tag],rows[0]["gain"])
            packed=np.packbits(live.reshape(-1,width),axis=1,bitorder="little")
            assert [int.from_bytes(b,"little") for b in packed]==full[-1]
        else:
            assert best["base"]>0 and count==0
            size=undecided=0
        print(tag,best["base"],best["source"],n,size,undecided,count)
        for key in (tag[2],"Total"):
            for j,value in enumerate((n,size,undecided,count,int(count==0))):
                stats[key,j]+=value
    for key in ("G","U","Total"):
        print(key,*(stats[key,j] for j in range(5)))
    assert start==result.size
    print("PASS")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    action=p.add_mutually_exclusive_group(required=True)
    action.add_argument("--prepare",type=Path,help="new directory for compact.json and groups.json")
    action.add_argument("--check",type=Path,help="binary from rankScreen on compact.json")
    args=p.parse_args()
    if args.prepare:
        small,groups=compact.reduce_all(domains())
        args.prepare.mkdir()
        for name,obj in (("compact",small),("groups",groups)):
            (args.prepare/(name+".json")).write_text(json.dumps(obj,indent=1)+"\n")
    else:
        check(args.check)
