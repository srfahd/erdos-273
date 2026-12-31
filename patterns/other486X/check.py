"""Exclude region 5 for 180 in the other five normalized placements."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from mark1008X import check as m
prev=m.prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
request,cell=prev.request,prev.cell
price5,layers,correction=m.price5,m.layers,m.correction
cases=tuple(k+sr for k in ("0XL00","0XL01","0XL20","0XL21","3XL00")
            for sr in (("99",) if k in ("0XL01","3XL00") else
                       ("90","92","94","06","46") if k=="0XL21" else
                       ("09","49")))


def position(z,t,j,k,params):
    a,b,c,omit=m.position(z,t,j,k,params)
    if params[6]!=9 and t%16==params[6]:c+=1
    return a,b,c,omit


def code_for(tag):
    assert tag in cases
    code=prev.code_for(tag[:5])
    return (*code[:20],*map(int,tag[5:]),*code[20:])


def allowed(n,a,code,v,c):
    if n==352 and code[20]!=9:return a%16==2*code[20]
    return m.allowed(n,a,code,v,c)


def install():
    m.install()
    core.allowed=allowed
    prev.prev.prev.m.six.positions=position


@cache
def price(req):
    # No support restriction or discount at 1008.
    w,fixed,(z,depths,job)=req
    if z==5:return price5(req)
    if z==3:
        assert not w and not fixed
        return core.task(job)
    return prev.prev.price(req)


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:yield k,data[k]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    adjustment=correction(cert,None)
    original=core.high_total
    def adjusted(X,*args):
        X.subtract(adjustment)
        return original(X,*args)
    try:
        core.high_total=adjusted
        n,val=core.check(code,cut,None,cert,bounds,jobs)
    finally:
        core.high_total=original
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
