"""The lift of 250 with 270 by 30."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from evenLeftFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=("3S0","3W0")
code_for,request,price=prev.code_for,prev.request,prev.price
position,factors=prev.position,prev.factors


def allowed(m,r,code,u,c):
    if m==112:return r%16==0
    return prev.allowed(m,r,code,u,c)


@cache
def cell(z,caps,a,b,c,s,omit,odd,case):
    original=prev.cell(z,caps,a,b,c,s,omit,odd,case)
    if not z or case[1]=="W":return original
    H,before,pure,credit=original
    d,e,f=caps
    assert a<=448 and not omit and b+2<=6 and c+1<=10
    v=Q(200,1000-d)
    alpha=1-v
    beta=1-Q(1000,7*(1000-e))
    eta=1-Q(1000,11*(1000-f))
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    def C(n):return Q(max(0,1000*n-11*f),11*(1000-f))
    delta=C(c+1)-C(c)
    J=(1-H)*(1-B)-pure/(1-C(c))
    assert 0<=J<=v*(beta-B)
    updated=pure-(v*(1-B)-J)*delta
    assert updated>=0 and min(alpha,beta,eta)>0
    def high(i,j,k,value):
        if i or k:return value
        term=v if j else (v*(beta-B)-J)/beta
        return max(Q(),value-term*delta/(alpha*eta))
    return H,tuple(high(*bits,x) for bits,x in zip(six.bits3,before)),updated,credit


def install():
    prev.install()
    six.cell=cell
    core.allowed=allowed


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
