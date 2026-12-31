"""Exclude 810 in the progression of 30 by counting its private lifts."""
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportDKX import check as m
core,cut,t,source=m.core,m.cut,m.t,m.source
price,request,cell,factors=m.price,m.request,m.cell,m.factors
cases=tuple(tag+kind+i for tag in m.cases for kind in "DF" for i in
            ("0246" if tag+kind=="3XL017F" else "9"))


def position(z,t,j,k,params):
    a,b,c,omit=m.position(z,t,j,k,params)
    if z and t%8==params[8]:b=min(5,b+1)
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==336 and code[22]!=9:return a%12==4 and a%16==2*code[22]
    return m.allowed(n,a,code,v,c)


def code_for(tag):
    assert tag in cases
    code=m.code_for(tag[:6])
    return (*code[:22],int(tag[7]),*code[22:])


def install():
    m.install()
    m.dg.prev.prev.prev.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    old=dict(m.weights())
    assert len(data)==9 and set(data)<=set(cases)
    for tag in cases:yield tag,data[tag] if tag in data else old[tag[:6]]


def available(l,u,kind):
    return sum((19-5*(i%2) if kind=="F" else 25*(i%2==0 or i==7))
               for i in range(u,8,2**(l-1)))


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    cost=sum(v*Q(1000,1000-d)*available(l,u,tag[6])
             for (_,z,l,u,d,e,f,order),v in keys if z==0)/(810*8*25)
    result=[]
    def report(prices,w,gap):
        assert w==sum(v for k,v in keys)
        M=max(prices[810][r] for r in range(gcd(810,144)) if allowed(810,r,code,None,cut))
        value=(gap+credit+Q(M,core.S))*10**15//w
        bound=-((-cost)*10**15//w)
        result.extend((len(keys),value,bound,value-bound))
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return result


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests deletion exceptions margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
