"""Locate 352 when 396 is on the half of 28."""
from itertools import product
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from place180X import check as prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
request,price,position,cell=prev.request,prev.price,prev.position,prev.cell
cases=tuple(k+"0"+d+s+"0" for k,d in product(("0XL0","0XL2","3XL0"),"AD")
            for s in ("LS" if k+d=="0XL2D" else "W"))


def code_for(tag):
    assert tag in cases
    code=prev.prev.m.m.code_for(tag[:4])
    return (*code[:14],9,9,0,0,tag[5],tag[6],*code[14:])


def allowed(n,a,code,v,c):
    if n==352:
        q=int(code[-2][0])
        return dict(W=a%8!=2*q,L=a%8 in (2,4,6),S=a%2==1)[code[19]]
    return prev.allowed(n,a,code,v,c)


def install():
    prev.install()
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
