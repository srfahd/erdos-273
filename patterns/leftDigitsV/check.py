"""Two digits of 270 in the remaining region with 70 by 60."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterDistinctV import check as prev
from meetDistinctV import check as pair

Q,t,core,cut=prev.Q,prev.t,prev.core,prev.cut
tags=("S00","S02","S30","F00","F02","F30o","F30i0","F30i2","F30i4")


def code_for(tag):
    assert tag in tags
    code=prev.code_for("L"+tag[1:3])
    return (1,0,*code[2:-1],tag,code[-1])


def allowed(m,r,code,u,c):
    tag=code[-2]
    if m==352:
        if "i" in tag:return r%16==6
        if "o" in tag:return r%8!=6
    if m==336 and "i" in tag:return r%16==2*int(tag[-1]) and r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-2]
    a,b,c=prev.position(z,t,j,k,params)
    if "i" in tag:
        c+=int(t==3)
        b+=int(z==1 and t%8==int(tag[-1]))
    s=0
    if z==j==0:
        if tag[0]=="S" and t%2:s=200
        if tag[0]=="F" and t%4!=1:s=40*(1+t%2)
    return a-s,b,c,s,t%2


@cache
def cell(z,caps,a,b,c,s,odd):
    if z:return pair.cell(z,caps,a,b,c)
    d,e,f=caps
    assert d<=448<=a
    credit=Q(s+max(0,a-1000),1000-d)
    if a==1088:
        return Q(800-d,1000-d),(Q(),)*8,Q(),credit
    if not odd:
        assert a in (448,608,648)
        return (*prev.prev.cell(z,caps,a,b,c)[:3],credit)
    assert a in (688,808,888) and b==0
    H=Q(min(a,800)-d,1000-d)
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    def ratio(p,loss,cap,bit):
        alpha=1-Q(1000,p*(1000-cap))
        return 1-loss/alpha if alpha and not bit else Q(1)
    coeff=tuple(ratio(5,H,d,i)*ratio(11,C,f,k) for i,j,k in t.prev.bits3)
    pure=Q(1000-a,1000-d)*(1-C)
    return H,coeff,pure,credit


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    if z==0:assert l>=2
    omit=z==0 and u%2==1
    if omit:assert order[-1]==70
    return omit,prev.prev.request(k,code,cut)


def price(req):
    omit,data=req
    vals=prev.prev.price(data)
    if omit:vals[70]=0
    return vals


def install():
    prev.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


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
