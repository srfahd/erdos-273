"""Common F with 270 by 30. A fifth of a lift for 250."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left250FV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=("039","339","0C9","0N9","3N9","3S9","3W9")
code_for=prev.code_for


def allowed(m,r,code,u,c):
    case=code[-2]
    if m==250:return r%2==int(case[1]=="3")
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    case=params[-2]
    a,b,c,s,omit,odd,_=prev.position(z,t,j,k,params)
    path=case[1]
    if path!="3":a+=8
    covered=(path=="N" and omit or path=="C" and z==0 and t%4==1
             or path=="S" and z==0 and odd or path=="W" and t%4==1)
    if covered:a,s=a-8,s+8
    return a,b,c,s,omit,odd,case


def reduction(case,z,d,odd):
    path=case[1]
    extra=8*int(path!="3" and not(z==0 and odd and path in ("C","S")))
    minimum=200+240*(1-z)+odd*(40+200*(1-z))+extra
    return 5*(1-z+odd)+int(path=="N") if d<=minimum else 0


@cache
def cell(z,caps,a,b,c,s,omit,odd,case):
    d,e,f=caps
    assert b+1+z<=6 and (not z or 7*(1000-e)>=2000)
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    H=Q(max(0,min(800,a)-d),1000-d)
    if a>=1000:
        assert omit and a in (1000,1008)
        return H,(Q(),)*8,Q(),credit
    if omit:
        return (*prev.prev.base.cell(z,caps,a,b,c,True)[:3],credit)
    r=reduction(case,z,d,odd)
    if not r:
        return (*prev.prev.base.cell(z,caps,a,b,c,False)[:3],credit)
    assert d<=a and 1<=r<=11
    v=Q(200,1000-d)
    U=1-H
    w=v*(25-r)/25
    assert 0<=w<=U
    if a>800:
        assert Q(1000-a,1000-d)<=w
        w=U
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    V=B(0)
    J=w*(B(1+z)-V)
    alpha=[1-Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps)]
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not u else 1-a/u for p,a,u in zip((i,j,k),(H,V,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=(U*(1-V)-J)*(1-C)
    if a>800:pure*=Q(1000-a,200)
    assert 0<=pure<=1
    return H,tuple(high(*bits) for bits in six.bits3),pure,credit


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    _,_,job=prev.request(k,code,cut)
    return z,(reduction(code[-2],z,d,u%2) if z<2 else 0),job


@cache
def price(req):
    z,r,job=req
    if z>=2:return core.task(job)
    assert 0<=r<=11
    if z:
        actual=prev.prev.price((z,0,job))
        if not r:return actual
        shorter=prev.prev.price((z,4,job))
        return {m:((20-r)*actual[m]+r*shorter[m]+19)//20 for m in actual}
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    rows=[]
    try:
        for j,w in ((1,5),(2,1)):
            for power,n in ((1,20-r),(2,r)):
                if not n:continue
                core.mixed[70]=(1,j,power,1,0)
                rows.append((w*n,core.task(job)))
    finally:
        core.mixed[70]=old
    return {m:(sum(w*v[m] for w,v in rows)+119)//120 for m in core.mixed}


def install():
    prev.install()
    if "--fast" in sys.argv:
        from spot240 import four
        core.task=four.accelerate
    six.positions=position
    six.cell=cell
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
    print("case tests base credit margin")
    for tag,cert in weights().items():
        run(tag,bounds,cert)
