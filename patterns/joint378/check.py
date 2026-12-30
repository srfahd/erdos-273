"""Combined physical constraints of 126, 280, 378, 420 and 330 in the 012 comparisons."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fractions import Fraction as Q
from sixQuarters import check as prev
from six import check as six

core,b,cut=prev.core,prev.b,prev.cut
tags=tuple(f"{bits}-{q}" for bits in ("101","111") for q in range(4))


def code_for(tag):
    bits,q=tag.split("-")
    code=prev.code_for(bits+"-012-012")
    return code[:-2]+(int(q),)+code[-2:]


def allowed(m,r,code,u,c):
    if m==88:return r%8==2*code[-3]
    if m==270:return r%6==0
    if m in (126,198,330,378,396):return r%6==4
    if m==250:return r%2==0
    if m==280:return r%8==0
    if m==420:return r%12==4
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,h,(c,e)=prev.position(z,t,j,0,params[:3]+params[-2:])
    a=L+8+200*(z==0 and j==0)
    b=h+int(z==1 and j%3==0)+int(z==1 and j==k)
    n=1+e+(t%4==0)+(z==1 and t%2==0)
    return a,b,c+int(t%4==params[3]),min(n,6-b)


@cache
def cell(z,caps,a,b,c,n):
    d,e,f=caps
    assert b+n<=6 and c+z<=10
    v,x,y=(Q(1000,t*(1000-r)) for t,r in zip((5,7,11),caps))
    alpha=1-v,1-x,1-y
    U=1-Q(max(0,min(a,800)-d),1000-d)
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def C(i):
        return Q(max(0,1000*(c+i)-11*f),11*(1000-f))
    def w(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    widths=[w(i+1) for i in range(n)]
    D=B(1)-B(0)
    F=C(z)-C(0)
    J=D*sum(widths)
    K=v*F
    cross=J*F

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
    A=sum(w(i)*(B(n-i+1)-B(n-i)) for i in range(1,n+1))
    credit=C(0)*(U*B(0)+A)+B(0)*K+Q(max(a-1000,0),1000-d)
    return 1-U,tuple(high(*bits) for bits in six.bits3),pure,credit

@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,1)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    assert all(r[0]==rows[0][0] for r in rows)
    bands=rows[0][0]
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)

def install():
    prev.install()
    six.positions=position
    six.cell=cell
    b.envelope=envelope
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:envelope(z,l,u,caps,code)[:3]

def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req=[prev.request(k,code,cut) for k,v in keys]
    jobs={r:prev.price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    prev.price.cache_clear()
    return tag,count,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    print("case tests base credit margin")
    for tag in tags:
        row=run(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
