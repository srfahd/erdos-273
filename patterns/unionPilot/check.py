"""Diagnostic only. Signs at selected locations, without a feasibility claim."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from union198 import check as prev

Q,t,x,core,cut = prev.Q,prev.t,prev.x,prev.core,prev.cut
six=t.prev
tags = tuple(f"{bits}-{s}" for bits in ("101L","111B") for s in ("strong2","marks","q240")) + tuple(f"101L-q240e{i}" for i in (0,3,4))

def code_for(tag):
    case,mode=tag.split("-")
    code=prev.code_for(case)
    q=1 if case=="101L" else 2
    if mode.startswith("q240e"):q=int(mode[-1])
    return (*code[:7],q,mode!="strong2",mode.startswith("q240"),*code[10:])

def allowed(m,r,code,u,c):
    h=int(code[-1][1])
    q=r//2
    if m==88:return r%8==6
    if m==112:return r%16==0
    if m==180:return r%6==0 and q%2==1-h
    if m in (198,330,378):return r%6==4
    if m==240:return r%6==0 and q%8==code[7]
    if m==280:return r%8==4
    if m==336:return r%6==4 and q%8==4
    if m==352:return r%16==6
    if m in (396,420):return r%6==4 and q%2==1
    return prev.allowed(m,r,code,u,c)

def position(z,t,j,k,params):
    q=t%8
    q240,marked,use240=params[:3]
    h=int(params[-1][1])
    a,b,c=prev.position(z,t,j,k,params)
    a+=200*(z==0 and q%2==1-h and j%3==1)+200*(z==0 and use240 and q==q240)
    b+=int(q==0)+z*((j==k)+(q==4))
    c+=int(q%4==3)+(t==3)+z*((j%3==1)+(q%2==1 and j%3==2))
    p=int(marked and (q%4==2 or (z==1 and q%2==1)))
    return a,b,c,p

@cache
def cell(z,caps,a,b,c,p):
    d,e,f=caps
    assert b+1+p<=6 and c+z<=10
    v,x,y=(Q(1000,t*(1000-r)) for t,r in zip((5,7,11),caps))
    alpha=1-v,1-x,1-y
    U=1-Q(max(0,min(a,800)-d),1000-d)
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def C(i):
        return Q(max(0,1000*(c+i)-11*f),11*(1000-f))
    def w(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    T=min(U,2*v) if z else w(1)
    S=p*(w(1) if z else w(2))
    D=B(1)-B(0)
    F=C(z)-C(0)
    J=D*(T+S)
    K=v*F
    cross=D*F*(min(T,v)+S)

    def high(i,j,k):
        X,Y,Z=[Q(1) if bit or not w0 else 1-a0/w0
               for bit,a0,w0 in zip((i,j,k),(1-U,B(0),C(0)),alpha)]
        if not all(alpha):
            return X*Y*Z
        amount=X*Y*Z
        if not i and not j:
            amount-=J*Z/(alpha[0]*alpha[1])
        if not i and not k:
            amount-=K*Y/(alpha[0]*alpha[2])
        if not any((i,j,k)):
            amount+=cross/(alpha[0]*alpha[1]*alpha[2])
        return max(Q(),amount)

    pure=U*(1-B(0))*(1-C(0))-J*(1-C(0))-K*(1-B(0))+cross
    assert 0<=pure<=1
    if z:
        A=T*D+S*(B(2)-B(1))
    else:
        A=T*(B(1+p)-B(p))+S*D
    credit=C(0)*(U*B(0)+A)+B(0)*K+Q(max(a-1000,0),1000-d)
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,credit

@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,1,2,3) if code[-1]=="111B" else (0,1,2)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    assert all(r[0]==rows[0][0] for r in rows)
    bands=prev.prev.correct(rows[0][0],l)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)

def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:envelope(z,l,u,caps,code)[:3]

@cache
def four_strips(shape):
    from copy import copy
    from row270 import sieve
    p=copy(sieve.accelerated(shape))
    counts=p.f[None]
    p.f={None:counts}
    cells=[(a,b) for a in range(1,sieve.A+1) for b in range(sieve.J+1)]
    for band in range(2):
        for j in range(4):
            p.f[band,j]=[n if (int(b==1),min(a-1,3))==(band,j) else 0
                         for n,(a,b) in zip(counts,cells)]
    assert all(sum(vals[i] for k,vals in p.f.items() if k is not None)==n
               for i,n in enumerate(counts))
    return p


def price(req):
    z,job,extra=req
    if z!=0 or "--fast" not in sys.argv:
        return prev.price(req)
    (shape,caps,order,bands),strip,delta=job
    assert not strip and not delta and extra is None
    p=four_strips(shape)
    caps=dict(zip((5,7,11),caps))
    gross=p.prices(None,caps,0,order)
    perm=sorted(order,key=lambda m:m%5==0)
    for i,line in enumerate(bands):
        for j,d in enumerate(line):
            if d:
                fees=p.prices((i,j),caps,0,perm)
                for m in order:
                    if m%5:
                        gross[m]-=max(0,fees[m]-1)*d.numerator//d.denominator
                        assert gross[m]>=0
    return gross


def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req={prev.request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    print(tag,count,val,extra,val+extra,flush=True)

if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    print("case tests base credit diagnostic")
    for tag in tags:run(tag,bounds)
