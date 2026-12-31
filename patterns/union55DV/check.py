"""A single condition on the union of the two small ternary rows."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from zone198DV import check as m
from row270 import sieve
core,request,cut,t,Q=m.core,m.request,m.cut,m.t,m.Q
tags=m.m.tags
code_for=m.m.code_for
cell=m.cell
position=m.m.m.position


def allowed(n,a,code,u,c):
    if n in (198,396):return a%6==5
    return m.allowed(n,a,code,u,c)


@cache
def price(req):
    width,fixed,(z,depths,job)=req
    if z!=5:return m.price(req)
    shape,caps,order,bands=job
    assert not width and not fixed and depths==(1,) and bands==(sieve.ZERO,)*2
    assert shape==((47,)*41,5)
    assert sieve.mixed[198]==(1,2,0,0,1) and sieve.mixed[396]==(2,2,0,0,1)
    events=[]
    for size,eligible in sieve.activities(shape):
        active=dict(eligible)
        active[198]=(0,0,1)
        active.pop(396,None)
        events.append((size,active))
    row=sieve.experiment(caps,5,0)(order,events)
    assert row[396]==0
    return row


def install():
    m.install()
    m.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k[0]+k[3] for k in tags}
    for tag in tags:yield tag,data[tag[0]+tag[3]]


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
