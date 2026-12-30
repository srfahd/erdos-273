"""The eighths of 240 in region 1 with 270 by 40 in region 0."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from leftDigitsV import check as prev

Q,t,core,cut=prev.Q,prev.t,prev.core,prev.cut
tags=tuple("012347")


def code_for(tag):
    assert tag in tags
    code=prev.prev.code_for("L30")
    return (1,0,*code[2:-1],tag,code[-1])


def allowed(m,r,code,u,c):
    if m==352:return r%16==6
    if m==240:return r%16==2*int(code[-2]) and r%6==4
    return prev.prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=prev.prev.position(z,t,j,k,params)
    s=200*int(z==j==0 and t%4==1)
    a+=200*int(z==1 and t%8==int(params[-2]))
    return a-s,b,c+int(t==3),s,t%2


@cache
def strips(l,u,caps,code):
    # Every ninth has the same binary widths in region 1.
    v=Q(200,1000-caps[0])
    rows=[[],[]]
    for q in range(u,8,2**(l-1)):
        a,b,c,s,odd=position(1,q,0,0,code)
        assert caps[0]==208<=a<=648
        U=Q(1000-a,1000-caps[0])
        T=min(U,2*v)
        assert v<=T<=U
        rows[0].append(1-T)
        rows[1].append(U-T)
    def matrix(row,reverse):
        values=sorted(row,reverse=reverse)
        bands=tuple(core.band(values,a) for a in range(1,5))
        return prev.prev.prev.prev.correct((bands,bands),l)
    return matrix(rows[0],False),matrix(rows[1],True)


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    if z!=1:return prev.request(k,code,cut)
    raw=prev.prev.x.request(k,code,cut)
    assert raw[1:]==(0,Q())
    return False,(1,raw,strips(l,u,(d,e,f),code))


def price(req):
    omit,(z,raw,extra)=req
    if z!=1 or "--signed" in sys.argv:return prev.price(req)
    from copy import copy
    from math import ceil
    assert not omit and raw[1:]==(0,Q())
    (shape,caps,order,H),_,_=raw
    plus,plain=extra
    first=(210,*(m for m in order if m not in (70,210)),70)
    from spot240 import four
    base=four.split(shape)
    virtual=copy(base)
    virtual.labels=base.labels|{210:(1,1,0,1,0)}
    delta=dict(zip(core.P,caps))
    prices=virtual.prices(None,delta,0,first)
    with_event=sorted(first,key=lambda m:m!=210 and m%5==0)
    without=sorted(first,key=lambda m:m%5==0)
    for row in (0,1):
        for j in range(4):
            if plus[row][j]:
                fees=virtual.prices((row,j),delta,0,with_event)
                for m in first:
                    if m==210 or m%5:
                        prices[m]-=int(plus[row][j]*max(0,fees[m]-1))
            if plain[row][j]:
                fees=base.prices((row,j),delta,0,without)
                for m in first:
                    if m%5:
                        prices[m]+=ceil(plain[row][j]*fees[m])
    prices[70]=0
    assert min(prices.values())>=0
    return prices


def install():
    prev.install()
    t.prev.positions=position
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("eighth tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
