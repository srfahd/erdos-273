"""Place 198 and 462 in the progression of 42 and locate 180 in 3FS0."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchSmallDV import export as prev
m=prev.m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
request,price,factors=m.request,m.price,m.factors
position,cell=m.position,m.cell
tags=tuple(t+k for k in "AB" for t in prev.first.tags)+("3FS0C",)


def code_for(tag):
    assert tag in tags
    code=m.code_for(tag[:-1])
    return (*code[:14],tag[-1],*code[14:])


def allowed(n,r,code,u,c):
    if not prev.allowed(n,r,code,u,c):return False
    stage=code[14]
    if n==198:return (r%6==4)==(stage!="A")
    if n==462 and stage!="A":return (r%6==4)==(stage=="C")
    if n==180 and stage=="C":return r%12!=0
    return True


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k.replace("CS","BS") for k in tags}
    for t in tags:yield t,data[t.replace("CS","BS")]


def run(tag,bounds,cert):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    add=credit*10**15//sum(v for k,v in tests)
    assert n==len(tests)
    print(tag,n,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():run(tag,bounds,cert)
