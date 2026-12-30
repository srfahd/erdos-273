"""Positions of 198, 330 and 396 for all remaining pairs of triples."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from sixQuarters import check as prev
from thirds33.check import cases

core,b,cut=prev.core,prev.b,prev.cut
tags=tuple(f"{bits}-{x}-{y}-{m}" for bits in ("101","111") for x,y in cases()
           if x!="012" or y!="012" for m in (198,330,396))


def code_for(tag):
    name,m=tag.rsplit("-",1)
    code=prev.code_for(name)
    return code[:-2]+(int(m),)+code[-2:]


def allowed(m,r,code,u,c):
    if m in (126,378):return r%6==4
    if m in (250,280):return r%2==0
    if m in (270,420):return r%6 in (0,4)
    if m==code[-3]:return r%6!=4
    if code[-3]==396 and m in (198,330):return r%6==4
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    return L+8,h+(z==1 and j%3==0),(c,e,int(z==1 and params[3]==396))


def cell(z,caps,a,h,k):
    c,e,r=k
    return prev.base.single(0,caps,a,h,c,e,r)


def install():
    prev.install()
    b.positions=position
    b.prev.prev.cell=cell
    core.allowed=allowed


def test(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[prev.request(k,code,cut) for k,v in keys]
    jobs={k:prev.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    prev.price.cache_clear()
    return tag,count,sum(len(depths)==2 for _,depths,_ in req),val,extra,val+extra


def certificates():
    orders,weights=json.load(gzip.open(here/"weights.gz"))
    assert set(weights)==set(tags)
    for tag in tags:
        cert=weights[tag]
        for k,w in cert:
            if k[0]=="p":
                assert 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
        yield tag,cert


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    print("case tests averages base credit margin")
    for tag,cert in certificates():
        row=test(tag,bounds,cert)
        print(*row,flush=True)
        assert row[-1]>0
