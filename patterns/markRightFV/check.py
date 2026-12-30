"""Simultaneous marks in the common-F case with 270 by 42."""
from pathlib import Path
from functools import cache
from itertools import product
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from moreRightFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,factors=prev.request,prev.price,prev.factors
tags=tuple("3N"+p+i+q+k for p,i,q in product("BC","024","02")
           for k in "9")


def code_for(tag):
    head=prev.code_for(tag[:3])
    return (*head[:-2],tag[3:],*head[-2:])


@cache
def support():
    rows={}
    path=prev.here/"support.txt"
    source=path.read_text().splitlines()
    assert source[-1]=="PASS"
    for line in source[3:-1]:
        m,d,*rest=map(int,line.split())
        assert m not in rows and 144%d==0 and m%d==0
        rows[m]=(d,set(rest))
    assert len(rows)==77
    return rows


def allowed(m,r,code,u,c):
    if not prev.allowed(m,r,code,u,c):return False
    if m in support():
        d,S=support()[m]
        if r%d not in S:return False
    i,q,k=map(int,code[14])
    if m==336:return r%16==2*i
    if m==280:return r%8==2*q
    return True


def position(z,t,j,k,params):
    i,q,p=map(int,params[0])
    a,b,c,s,omit,odd,case=prev.position(z,t,j,k,params[1:])
    assert not omit and not s
    b+=z*((t%8==i)+(j==p))
    extra=(t%4==q)+z*(not odd)
    return a,b,c,0,False,odd,(extra,case)


@cache
def cell(z,caps,a,b,c,s,omit,odd,params,shorten=True,rectangle=True):
    extra,case=params
    if not z and not extra:return prev.cell(z,caps,a,b,c,0,False,odd,case)
    d,e,f=caps
    assert a<=648 and b<=6 and c+z<=10
    v,x,y=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    alpha,beta,eta=1-v,1-x,1-y
    assert not z or 2*x<=1
    H=Q(max(0,a-d),1000-d)
    U=1-H
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def C(i):
        return Q(max(0,1000*(c+i)-11*f),11*(1000-f))
    def W(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    r=1+5*(1-z+odd)
    limit=208+240*(1-z)+odd*(40+200*(1-z))
    T=v*(25-r)/25 if shorten and d<=limit else W(1)
    g=min(1+z,6-b)
    n=min(extra,6-b-g)
    V,L=B(0),C(0)
    A=B(1)-V
    D=B(g)-V+n*A
    J=T*(B(g)-V)+sum(W(i+2)*A for i in range(n))
    F=C(z)-L
    assert 0<=J<=v*D and 0<=D<=beta-V and 0<=F<=eta-L
    def k(i,j):
        if not z or not rectangle:return Q()
        return x*y*max(Q(),1-max(Q(),Q(7*e,1000)-b-i)-max(Q(),Q(11*f,1000)-c-j))
    k0=k(0,0)
    kL=k(0,1)-k0
    slack=(1-V-D)*(1-L-F)-k0-kL
    h=min(D*F,slack) if rectangle else Q()
    kE=min(k(g,0)-k0,slack-h)
    assert min(k0,kL,h,kE)>=0
    def joint(X,Y,Z):
        return max(Q(),(Y*Z-k0)*X-(Z-F+(h/D if D else 0))*J-kE*T-(Y*F+kL)*v)
    pure=joint(U,1-V,1-L)
    def high(i,j,l):
        X=1 if i or not alpha else 1-H/alpha
        Y=1 if j or not beta else 1-V/beta
        Z=1 if l or not eta else 1-L/eta
        if not alpha*beta*eta:return X*Y*Z
        if not j and not l:
            if i:return max(Q(),(beta-V)*(eta-L)-k0)/(beta*eta)
            return joint(U-v,beta-V,eta-L)/(alpha*beta*eta)
        value=X*Y*Z
        if not i and not j:value-=J*Z/(alpha*beta)
        if not i and not l:value-=v*F*Y/(alpha*eta)
        return max(Q(),value)
    return H,tuple(high(*bits) for bits in six.bits3),pure,Q()


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[3:5] for k in tags}
    return {t:data[t[3:5]] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0
               for (_,z,l,u,d,e,f,order),v in keys)
    print(tag,count,val,flush=True)
    assert val>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
