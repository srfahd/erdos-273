"""Fractional prices of 70 in R0 when 270 is also in R0."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from n5V import check as n

Q,prev,six,core,cut=n.Q,n.prev,n.six,n.core,n.cut
tags=("D00","D02","D30i","D30o","F00","F02","F30")


def code_for(tag):
    assert tag in tags
    code=prev.code_for("L"+tag[1:3])
    # Compute the singleton surplus directly. Switch off the old overlap rule.
    return (1,0,*code[2:-1],tag,code[-1])


def allowed(m,r,code,u,c):
    if m==352:
        if code[-2]=="D30i":return r%16==6
        if code[-2]=="D30o":return r%8!=6
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-2]
    a,b,c=prev.position(z,t,j,k,params)
    c+=int(tag=="D30i" and t==3)
    s=0
    if z==j==0:
        if tag[0]=="D" and t%4==1:s=200
        if tag[0]=="F" and t%4!=1:s=40*(1+t%2)
    return a-s,b,c,s


@cache
def cell(z,caps,a,b,c,s):
    if z:
        assert not s
        return prev.prev.cell(z,caps,a,b,c)
    d,e,f=caps
    assert d<=448
    assert a in (448,608,648,688,808,888,1088)
    surplus=Q(s+max(0,a-1000),1000-d)
    if a==1088:
        return Q(800-d,1000-d),(Q(),)*8,Q(),surplus
    if a in (448,688,888):
        H,h,p,_=n.cell(z,caps,a,b,c)
    else:
        # Even 608,648 and odd 808 have w <= U. Only H changes.
        r=1+(a==808)
        alpha=[1-Q(1000,p*(1000-t)) for p,t in zip((5,7,11),caps)]
        H=Q(min(a,800)-d,1000-d)
        B=Q(max(0,1000*b-7*e),7*(1000-e))
        C=Q(max(0,1000*c-11*f),11*(1000-f))
        T=Q(200-40*r,1000-d)
        assert T<=1-H
        J=T*(Q(max(0,1000*(b+1)-7*e),7*(1000-e))-B)
        def high(i,j,k):
            X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
            if not i and not j and alpha[0]*alpha[1]:
                return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
            return X*Y*Z
        h=tuple(high(*k) for k in six.bits3)
        p=((1-H)*(1-B)-J)*(1-C)
    if a==888:
        assert b==0
        p*=Q(112,200)
    assert 0<=p<=1
    return H,h,p,surplus


def install():
    n.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={n.request(k,code,cut) for k,v in keys}
    jobs={r:n.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*prev.t.envelope(z,l,u,(d,e,f),code)[3]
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
    for tag,cert in weights().items():run(tag,bounds,cert)
