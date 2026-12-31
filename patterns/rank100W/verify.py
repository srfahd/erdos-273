"""Verify every first match by direct integer additions and expand the compact grid."""
from argparse import ArgumentParser
from math import prod
from pathlib import Path
import json
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent


def read(name):
    return json.loads((here/(name+".json")).read_text())


def matches(rows):
    # The first address changes fastest. All additions are exact in this range.
    axes=rows[0]["gain"]
    shape=tuple(reversed([len(v) for v in axes.values()]))
    result=np.zeros(shape,dtype=np.uint8)
    assert len(rows)<=255
    for i,r in enumerate(rows,1):
        assert abs(r["base"])+sum(max(d.values()) for d in r["gain"].values())<2**63
        assert set(axes)==set(r["gain"])
        columns=[]
        for m,options in axes.items():
            col=r["gain"][m]
            assert set(col)==set(options) and min(col.values())>=0
            columns.append(np.array([col[u] for u in options],dtype=np.int64))
        # Sum the first axes by broadcasting. Apply the slowest coordinate
        # one slice at a time to keep the temporary arrays small.
        part=np.array([r["base"]],dtype=np.int64)
        for col in columns[:-1]:
            part=(part+col[:,None]).ravel()
        for v,block in zip(columns[-1],result.reshape(shape[0],-1)):
            block[(block==0)&(part+v>0)]=i
    return result


def compare_files(path,n):
    if path is None:
        return None
    assert path.stat().st_size==n
    return np.memmap(path,mode="r",dtype=np.uint8)


def total(data):
    return sum(prod(len(d) for d in rows[0]["gain"].values()) for rows in data.values())


def run(raw,compressed):
    data,small,groups,fast=map(read,("cuts","compact","groups","fast"))
    full_file=compare_files(raw,total(data))
    small_file=compare_files(compressed,total(small))
    assert list(data)==list(small)==list(fast)==list(groups)==["UWU","FWF"]
    a=b=0
    for tag,rows in data.items():
        axes=rows[0]["gain"]
        reduced=small[tag]
        assert list(axes)==list(reduced[0]["gain"])==list(groups[tag])==list(fast[tag][0]["gain"])
        assert len(rows)==len(reduced)==len(fast[tag])==6
        assert all(list(fast[tag][0]["gain"][m])==list(axes[m]) for m in axes)
        for r,s,f in zip(rows,reduced,fast[tag]):
            assert r["base"]==s["base"]
            for key in ("source","tests"):
                assert r[key]==s[key]==f[key]
        lookups=[]
        for m,opts in axes.items():
            mapping=groups[tag][m]
            assert list(mapping)==list(reduced[0]["gain"][m])
            index={}
            for j,(rep,group) in enumerate(mapping.items()):
                assert group and rep==group[0]
                for u in group:
                    assert u in opts and u not in index
                    for r,s in zip(rows,reduced):
                        assert r["gain"][m][u]==s["gain"][m][rep]
                    index[u]=j
            for u in opts:
                assert (u not in index)==any(r["base"]+r["gain"][m][u]>0 for r in rows)
            # Index zero is a sentinel for any individually rejected address.
            lookups.append([1+index[u] if u in index else 0 for u in opts])
        full=matches(rows)
        assert np.array_equal(full,matches(fast[tag]))
        partial=matches(reduced)
        if full_file is not None:
            assert np.array_equal(full_file[a:a+full.size],full.ravel())
        if small_file is not None:
            assert np.array_equal(small_file[b:b+partial.size],partial.ravel())
        padded=np.pad(partial==0,(1,0),constant_values=False)
        expanded=padded[np.ix_(*reversed(lookups))]
        assert np.array_equal(full==0,expanded)
        print(tag,"full",full.size,"compact",partial.size,"live compact",int((partial==0).sum()))
        print("first matches",*np.bincount(full.ravel(),minlength=7)[1:],"live full",int(expanded.sum()))
        a+=full.size
        b+=partial.size
    print("PASS",a,b)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--raw",type=Path)
    p.add_argument("--compact",type=Path)
    args=p.parse_args()
    run(args.raw,args.compact)
