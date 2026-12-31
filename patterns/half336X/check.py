"""Place 336 on the half of 28 in the region of 42 for even 270."""
from pathlib import Path
from itertools import product
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterX import check as prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
price,request,cell=prev.m.price,prev.m.request,prev.cell
tags=tuple(head+h+y+y for head,h,y in product(("0XL0","0XL2","3XL0"),"01","012"))


def code_for(tag):
    h,y,w=map(int,tag[4:])
    assert tag in tags and y==w
    code=prev.m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,w,*code[14:])


def allowed(n,a,code,v,c):
    return prev.allowed(n,a,code,v,c) and (n!=336 or a%12!=4)


def position(z,t,j,k,params):
    a,b,c,omit=prev.position(z,t,j,k,params)
    if z and j==0:b=min(4,b+1)
    return a,b,c,omit


def install():
    prev.m.install()
    prev.m.six.positions=position
    prev.m.six.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={tag[:5] for tag in tags}
    for tag in tags:yield tag,data[tag[:5]]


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
