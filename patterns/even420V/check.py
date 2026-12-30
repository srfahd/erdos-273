"""Location of 420 with 70, 210 and 60 on one digit."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from pilot60V import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six


def allowed(m,r,code,u,c):
    if m==420:return r%2==1
    if m==250 and code[-3] in ("large","small"):return r%2==int(code[-3]=="small")
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit=prev.position(z,t,j,k,params)
    return a,b,c,s,omit,params[-3]=="large"


@cache
def cell(z,caps,a,b,c,s,omit,large):
    if not large:return prev.cell(z,caps,a,b,c,s,omit)
    if z:return prev.cell(z,caps,a+8,b,c,s,omit)
    d,e,f=caps
    assert a in (440,640,680,880)
    credit=Q(max(0,a+8+s-d)-max(0,a+8-d),1000-d)
    if a==880:
        assert omit
        H,h,p,_=prev.prev.cell(z,caps,a,b,c,omit)
        return H,h,p*Q(112,120),credit
    H,h,p,_=prev.prev.cell(z,caps,a+8,b,c,omit)
    return H,h,p,credit


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


request=prev.request
price=prev.price


def code_for(tag):
    size={"3DL":"large","3DS":"small"}.get(tag,"free")
    return (*prev.code_for(tag[:2])[:-2],size,tag[:2],"111")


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


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("0B 0C 0D 0F 1B 1C 1D 3B 3C 3D 3F".split())
    orders=prev.weights() | data
    for tag in prev.tags:
        if tag=="3D":
            for case in ("3DS","3DL"):yield case,orders[tag]
        else:
            yield tag,orders[tag]


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights():run(tag,bounds,cert)
