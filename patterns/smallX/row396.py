"""Compress a single mixed label to eighteen rows of region 5."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loc198X import check as m
core,cut,t,cell,request,source=m.core,m.cut,m.t,m.cell,m.request,m.source
cases=("0XL0","0XL2","1XL0","3XL0")


def code_for(tag):
    head=m.m.code_for(tag[:4])
    y=int(tag[4])
    assert y in (0,1,2)
    return (*head[:14],9,9,y,*head[14:])


def allowed(n,a,code,v,c):
    if n==198:return a%6==4
    if n==396:return a%12==11
    return m.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    q,i,y=params[:3]
    assert q==i==9
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[3:])
    assert large and not s
    if z and y==j%3:c+=1
    return a,b,c,omit,0


def install():
    m.install()
    core.allowed=allowed
    m.six.positions=position


@cache
def price(req):
    w,fixed,(z,depths,job)=req
    normal=m.price(req)
    if z!=5:return normal
    assert not w and not fixed and depths==(1,)
    old=core.mixed[396]
    assert old==(2,2,0,0,1)
    # Re-evaluate the whole order with the shortened support.
    # This call bypasses the normal-price cache.
    try:
        core.mixed[396]=(2,3,0,0,1)
        short=core.task(job)
    finally:
        core.mixed[396]=old
    assert set(short)==set(normal)
    return {n:(normal[n]+short[n]+1)//2 for n in normal}


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:
        for y in "012":yield k+y,data[k]


def run(tag,cert,bounds):
    code=code_for(tag)
    keys=[key for key,w in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k in keys}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(keys)
    assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0 for _,z,l,u,d,e,f,order in keys)
    print(tag,n,val,flush=True)
    assert val>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests margin")
    for tag,cert in weights():run(tag,cert,bounds)
