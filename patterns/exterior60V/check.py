"""Sequential tests of 330 and 378 with 270 small or discarded."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request,factors=m.price,m.request,m.factors


def code_for(tag):
    a=m.code_for(tag[:3])
    return (*a[:-4],tag[-1],*a[-4:])


def allowed(n,r,code,u,c):
    if n in (280,420):return r%2==0
    if n==330:return (r%6==4)==(code[-5]=="B")
    if n==378 and code[-5]=="B":return r%6!=4
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    return (*m.position(z,t,j,k,params),params[-5])


@cache
def cell(z,caps,a,b,c,s,omit,large,stage,maximum=448):
    original=m.cell(z,caps,a,b,c,s,omit,large)
    if not z or stage=="A":return original
    H,before,pure,credit=original
    d,e,f=caps
    assert a+8*large<=maximum<=648 and not omit and b+2<=6 and c+1<=10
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
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={a+q for a in "AB" for q in "013"}
    for stage in "AB":
        for q in "013":
            for path in "LS":yield q+"X"+path+stage,data[stage+q]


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
    for tag,cert in weights():run(tag,bounds,cert)
