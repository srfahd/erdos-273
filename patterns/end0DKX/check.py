"""Exclude quarter 0 of 88 by marking 400 and a sixteenth of 672."""
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from mark400DKX import check as prev
core,t,cut=prev.core,prev.t,prev.cut
price,request,cell,factors=prev.price,prev.request,prev.cell,prev.factors
heads=tuple(k+e for k in ("0XL0042","0XL2006","0XL2106") for e in "137")
cases=tuple(tag+f"{s:02d}" for tag in heads
            for s in (range(16) if tag[3]=="2" and tag[7]=="1" else (99,)))


def code_for(tag):
    assert tag in cases
    code=prev.code_for(tag[:8])
    return (*code[:25],int(tag[8:]),*code[25:])


def position(z,t,j,k,params):
    a,b,c,omit=prev.position(z,t,j,k,(*params[:11],*params[12:]))
    if z and t%16==params[11]:b=min(5,b+1)
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==672 and code[25]!=99:return a%6==4 and a%16==2*(code[25]%8)
    return prev.allowed(n,a,code,v,c)


def install():
    prev.install()
    prev.m.dg.prev.prev.prev.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(heads)
    for k in cases:yield k,data[k[:8]]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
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
