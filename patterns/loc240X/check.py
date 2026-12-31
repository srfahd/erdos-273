"""Locate 240 in the progression of 30 for even 270."""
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
request,price,cell=prev.request,prev.price,prev.cell
cases=tuple(k+h+d for k,h,d in product(("0XL0","0XL2","3XL0"),"01","AD"))


def code_for(tag):
    assert tag[:-1] in cases and tag[-1] in "01234567"
    code=prev.prev.m.m.code_for(tag[:4])
    slot="I" if tag[:5]=="3XL01" else "U"
    return (*code[:14],9,9,int(tag[4]),0,tag[5],slot,int(tag[-1]),*code[14:])


def allowed(n,a,code,v,c):
    if n==240:return a%6==4 and a%16==2*code[20]
    if n==352 and code[19]=="U":return a%8==2*int(code[-2][0])
    return prev.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    a,b,c,omit=prev.position(z,t,j,k,(*params[:6],*params[7:]))
    if z and t%8==params[6]:
        assert not omit
        a+=200
    return a,b,c,omit


def install():
    prev.install()
    prev.prev.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:selection,data=json.load(stream)
    assert set(data)==set(selection.values())
    assert set(selection)=={k+str(i) for k in cases for i in range(8)}
    for k in cases:
        for i in "01234567":yield k+i,data[selection[k+i]]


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
