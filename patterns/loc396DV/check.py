"""The large progression of 396 for even 112."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restore112DV import check as prev
core,cut,t,m=prev.core,prev.cut,prev.t,prev.m
cell,restore=prev.cell,prev.restore
shapes={"S":prev.shapes["S"]}
tags=tuple(q+d+"L9" for q in "03" for d in "BCDF")


def allowed(n,a,code,v,c):
    if n==396:return a%6!=4
    return prev.allowed(n,a,code,v,c)


def install():
    old=prev.install()
    core.allowed=allowed
    return old


def weights(stage="S"):
    assert stage=="S"
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("03")
    for tag in tags:yield tag,data[tag[0]]


def compare(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    requests={m.request(k,code,cut) for k,v in tests}
    jobs={r:m.price(r) for r in requests}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)*10**15//sum(v for k,v in tests)
    assert n==len(tests) and credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
