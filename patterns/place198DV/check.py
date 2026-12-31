"""Exclude the two simultaneous addresses in the small grid."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourOddDV import check as m
from zone198DV.check import cell
core,price,request,cut,t,Q=m.core,m.price,m.request,m.cut,m.t,m.Q
tags=m.tags
source=m.source
code_for=m.code_for
position=m.m.position


def allowed(n,a,code,u,c):
    if n in (198,396):return a%6==5
    if n in m.targets:return not m.violation(n,a)
    return m.allowed(n,a,code,u,c)


def install():
    m.install()
    m.six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(tag) for tag in tags}
    for tag in tags:yield tag,data[source(tag)]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0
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
