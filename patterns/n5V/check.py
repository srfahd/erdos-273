"""Loss of available lifts for 70 on the fifth digit."""
from functools import cache
from pathlib import Path
from copy import copy
from types import FunctionType
import gzip,json,sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterDistinctV import check as prev
from row270.sieve import accelerated
Q,core,six,cut=prev.Q,prev.core,prev.t.prev,prev.cut

def reduce5(l,u,d):
    assert l>=2 and d<=448
    return 1+u%2

@cache
def cell(z,caps,a,b,c):
    if z!=0:return prev.prev.cell(z,caps,a,b,c)
    assert a in (448,688,888)
    r=1+(a!=448)
    d,e,f=caps
    assert d<=448
    alpha=[1-Q(1000,p*(1000-t)) for p,t in zip((5,7,11),caps)]
    H=Q(min(a,800)-d,1000-d)
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    T=Q(200-40*r,1000-d) if a<800 else 1-H
    assert a<800 or 1000-a<=200-40*r
    J=T*(Q(max(0,1000*(b+1)-7*e),7*(1000-e))-B)
    def high(i,j,k):
        X,Y,Z=[Q(1) if p or not w else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
        if not i and not j and alpha[0]*alpha[1]:
            return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
        return X*Y*Z
    pure=((1-H)*(1-B)-J)*(1-C)
    assert 0<=pure<=1
    return H,tuple(high(*k) for k in six.bits3),pure,Q()

def request(k,code,cut):
    _,z,l,u,d,*_=k
    return (reduce5(l,u,d) if z==0 else 0),prev.prev.request(k,code,cut)

def virtual(req):
    shape,caps,order,bands=req
    assert core.mixed[70]==(1,0,1,1,0)
    exponents=core.mixed|{70:(1,0,2,1,0)}
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.task is core.task
        f=FunctionType(signed.task.__code__,dict(signed.task.__globals__,mixed=exponents))
        return f(req)
    p=copy(accelerated(shape))
    p.labels=exponents
    delta=dict(zip(core.P,caps))
    gross=p.prices(None,delta,0,order)
    perm=sorted(order,key=lambda m:m%5==0)
    for t,line in enumerate(bands):
        assert line[2]==line[3]
        for j,d in enumerate(line[:3]):
            if not d:continue
            val=p.prices((t,j),delta,0,perm)
            for m in order:
                if m%5:
                    gross[m]-=max(0,val[m]-1)*d.numerator//d.denominator
                    assert gross[m]>=0
    return gross

def price(req):
    r,data=req
    base=prev.prev.price(data)
    if not r:return base
    z,(job,strip,delta),extra=data
    assert z==0 and not strip and not delta and extra is None
    other=virtual(job)
    return {m:((4-r)*base[m]+r*other[m]+3)//4 for m in base}

def install():
    prev.install()
    six.cell=cell
    core.request=request

def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    return dict(B=data,C=data)

def run(tag,bounds,cert):
    code=prev.code_for(tag+'30')
    req={request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0

if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
