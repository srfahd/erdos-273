"""Exclude the quarter of 40 for 240 after the paired rows comparison."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from zone198DV import check as m
core,request,cut,t,Q=m.core,m.request,m.cut,m.t,m.Q
tags=tuple(t for t in m.m.tags if t[0]=="0")
code_for=m.m.code_for
cell=m.cell
position=m.m.m.position


def allowed(n,a,code,u,c):
    if n==352:return a%8==0
    if n==400:return a%2==0
    if n==240:return a%24==18
    if n in (198,396):return a%6==5
    return m.allowed(n,a,code,u,c)


price=m.price


def install():
    m.install()
    m.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={m.m.source(k) for k in tags}
    for tag in tags:yield tag,data[m.m.source(tag)]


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
