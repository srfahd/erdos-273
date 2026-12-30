"""The ninth of 270 in the progression of 30 with common digit 40."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from grouped40V import check as prev

Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=tuple(q+d for q in "013" for d in "DF")
code_for,request,price=prev.code_for,prev.request,prev.price


def allowed(m,r,code,u,c):
    if m==270:return r%6==0
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,omit=prev.position(z,t,j,k,params)
    s=0
    if not z and not j:
        a+=200
        if params[-2][1]=="D":
            if t%4==1:s=200
        elif t%4!=1:s=40*(1+t%2)
    return a-s,b,c,s,omit


@cache
def cell(z,caps,a,b,c,s,omit):
    d,e,f=caps
    if z:return prev.cell(z,caps,a,b,c,omit)
    assert a in (440,600,640,680,800,880,1080)
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if a==1080:
        assert omit
        return Q(max(0,800-d),1000-d),(Q(),)*8,Q(),credit
    H,h,p,_=prev.cell(z,caps,a,b,c,omit)
    if a==880 and not omit:
        assert b==0 and d<=800
        p*=Q(120,200)
    return H,h,p,credit


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
