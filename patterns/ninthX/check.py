"""Combine 126 and 378 when the two classes at 11 are in one third."""
from pathlib import Path
from itertools import product
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from doubleX import check as prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
m,cell,price,allowed=prev.m,prev.cell,prev.price,prev.allowed
tags=tuple(head+h+y+y+s for head,h,y in product(("0XL0","0XL2","3XL0"),"01","012")
           for s in ("HO" if head+h+y=="3XL012" else "N"))


def code_for(tag):
    h,y,w=map(int,tag[4:7])
    assert tag in tags and y==w
    code=m.m.code_for(tag[:4])
    return (*code[:14],9,9,h,y,w,tag[-1],*code[14:])


def position(z,t,j,k,params):
    q,i,h,y,w,s=params[:6]
    assert q==i==9 and y==w
    a,b,c,omit=prev.prev.position(z,t,j,k,(*params[:5],*params[6:]))
    if z and j==1:b+=1
    assert b<=4
    if s=="H" and not z and not t%2 and not j%3:
        assert a==440 and not omit
        a+=200
    return a,b,c,omit


def request(key,code,cut):
    return 2*int(key[1]==1),m.request(key,code,cut)


def install():
    prev.install()
    m.six.positions=position
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[:5]+k[-1] for k in tags}
    for tag in tags:yield tag,data[tag[:5]+tag[-1]]


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests combined base intersection margin")
    for tag,cert in weights():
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
        print(tag,n,sum(k==2 for k,r in req),val,credit,val+credit,flush=True)
        assert val+credit>0
