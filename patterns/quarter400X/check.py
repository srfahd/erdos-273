"""Refine the eighth of 400 under q=3 with the preceding physical tests."""
from pathlib import Path
import sys
import json
import gzip
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from mark400DKX import check as m
core,t,cut=m.core,m.t,m.cut
install=m.install
price,request,factors,cell=m.price,m.request,m.factors,m.cell
allowed,position,code_for=m.allowed,m.position,m.code_for
cases=tuple("3XL017"+r+e for r in "246" for e in "023467")


def swap(t):
    return {2:6,6:2}.get(t,t)


def transform(record):
    k,v=record
    if k[0]=="p" and k[1] in (0,1) and k[2]==4:
        k=[*k[:3],swap(k[3]),*k[4:]]
    if k[0]=="D" and k[1] in (0,1) and core.cells[k[3]][0]==4:
        k=[*k[:2],swap(k[2]),*k[3:]]
    return k,v


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k for k in cases if k[6]=="2" or (k[6]=="4" and k[7]!="6")}
    for tag in cases:
        if tag in data:
            yield tag,data[tag]
            continue
        r,e=map(int,tag[-2:])
        source=tag[:6]+str(swap(r))+str(swap(e))
        yield tag,[transform(row) for row in data[source]]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=m.compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
