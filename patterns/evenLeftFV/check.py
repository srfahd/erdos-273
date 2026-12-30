"""Exclude even quarters of 88 with 270 by 30."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from leftRowFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=("0S9","0W9","0N0","0N1","0N2","0N3","0N9")
code_for,cell=prev.code_for,prev.cell
fixed=(10,30,40,60,100,150,250,270)


def allowed(m,r,code,u,c):
    case=code[-2]
    if m==112 and case[1]=="N":
        return r%2==1 if case[2]=="9" else r%16==2*int(case[2])
    if m in (240,280,420):return r%2==0
    if m in (330,378):return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    case=params[-2]
    q,path,eighth=case
    a,b,c,s,omit,odd,_=prev.position(z,t,j,k,(q+path+"D",params[-1]))
    b+=int(t%8==int(eighth))
    if path=="W" and not z and j==0 and t%4!=1:
        a,s=a-8,s+8
    return a,b,c,s,omit,odd,case


def width(z,l,u,code):
    if z or l<3 or u%4!=1:return 0
    return 112 if code[-2][1]=="N" else 120


def request(k,code,cut):
    return width(*k[1:4],code),prev.request(k,code,cut)


@cache
def price(req):
    w,original=req
    if not w:return prev.price(original)
    z,_,(shape,caps,order,bands)=original
    assert z==0 and w in (112,120)
    rank=fixed+tuple(m for m in order if m not in fixed)
    task=shape,caps,rank,((Q(),)*4,)*2
    old=core.mixed.copy()
    rows=[]
    try:
        for h,n in ((1,w-40),(2,200-w)):
            for label,(a,b,c,d,e) in old.items():
                if label not in fixed:core.mixed[label]=a,b,max(c,h),d,e
            rows.append((n,core.task(task)))
    finally:
        core.mixed.update(old)
    return {i:(sum(n*r[i] for n,r in rows)+159)//160 for i in rank}


@cache
def factors(z,l,u,caps,code):
    bands,high,pure,_=t.envelope(z,l,u,caps,code)
    w=width(z,l,u,code)
    if not w:return bands,high,pure
    d,e,f=caps
    assert d<800 and 7*e<6000
    for i in range(u,16,2**(l-1)):
        for j in range(9):
            a,b,c,s,omit,_,_=six.positions(0,i,j,0,code[14:])
            assert a==1000-w and not omit and b in (0,1)
    weights={}
    for (bits,k,outer),v in high.items():
        i,j,h=bits
        if not i:assert v==0
        ratio=1-Q(max(0,1000-7*e),6000-7*e) if not j else 1
        val=high[(1,j,h),k,outer]*ratio
        weights[bits,k,outer]=val if i else -val*Q(200-w,800-d)
    return bands,weights,pure


def install():
    prev.install()
    six.positions=position
    core.allowed=allowed
    core.request=request
    core.factors=factors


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
    print("case tests base credit margin")
    for tag,cert in weights().items():
        run(tag,bounds,cert)
