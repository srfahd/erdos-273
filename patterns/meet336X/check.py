"""Exclude a common eighth of 112 and 336 in the progression of 42."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from supportDKX import check as m
core,cut,t,source=m.core,m.cut,m.t,m.source
price,cell,request=m.price,m.cell,m.request
cases=tuple(tag+str(e) for tag in m.cases
            for e in (range(8) if tag=="0XL209" else (9,)))


def code_for(tag):
    assert tag in cases
    code=m.code_for(tag[:6])
    return (*code[:22],int(tag[3]),int(tag[6]),*code[22:])


def position(z,t,j,k,params):
    a,b,c,omit=m.position(z,t,j,k,(*params[:8],*params[10:]))
    i,e=params[8:10]
    if i==2 and t%16==0:c+=1
    if z and t%8==i:b=min(5,b+1)
    if z and t%8==e:a+=40
    return a,b,c,omit


def allowed(n,a,code,v,c):
    i,e=code[22:24]
    if n==336:return a%6==4 and a%16==2*i
    if n==352 and i==2:return a%16==0
    if n==400 and e!=9:return a%16==2*e
    return m.allowed(n,a,code,v,c)


def install():
    m.install()
    m.dg.prev.prev.prev.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:yield k,data[k]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
