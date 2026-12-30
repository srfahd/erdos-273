"""Location of 240 when 270 shares the digit of 40 in region 0."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from leftDigitsV import check as base

Q,t,core,cut,prev=base.Q,base.t,base.core,base.cut,base.prev
tags=tuple(str(q)+d for q in (0,1,2,3,4,7)
           for d in ("F" if q==1 else "DF" if q%2 else "DSF"))


def code_for(tag):
    assert tag in tags
    code=prev.code_for("L30")
    return (1,0,*code[2:-1],tag,code[-1])


def allowed(m,r,code,u,c):
    if m==352:return r%16==6
    if m==240:return r%6==0 and r%16==2*int(code[-2][0])
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    q,digit=params[-2]
    a,b,c=prev.position(z,t,j,k,params)
    c+=int(t==3)
    s=200*int(z==j==0 and t%4==1)
    present=z==0 and t%8==int(q)
    if present:
        a+=200
        if digit=="D" and j==0:s+=200
        if digit=="F":s+=40*(1+t%2)
    omit=z==0 and (t%2==1 or (present and digit=="S"))
    return a-s,b,c,s,omit


@cache
def cell(z,caps,a,b,c,s,omit):
    if z:return base.pair.cell(z,caps,a,b,c)
    d,e,f=caps
    assert d<=448<=a
    credit=Q(s+max(0,a-1000),1000-d)
    if a==1008:
        assert omit and not b
        return Q(800-d,1000-d),(Q(),)*8,Q(),credit
    if not omit:
        assert a in (448,608,648,808)
        return (*prev.prev.cell(z,caps,a,b,c)[:3],credit)
    assert a in (648,688,808,848,888)
    H=Q(min(a,800)-d,1000-d)
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    def ratio(p,loss,cap,bit):
        alpha=1-Q(1000,p*(1000-cap))
        return 1-loss/alpha if alpha and not bit else Q(1)
    coeff=tuple(ratio(5,H,d,i)*ratio(7,B,e,j)*ratio(11,C,f,k)
                for i,j,k in t.prev.bits3)
    pure=Q(1000-a,1000-d)*(1-B)*(1-C)
    return H,coeff,pure,credit


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    depths=(1,)
    if z==0:
        q,digit=code[-2]
        assert l>=2
        if u%2:
            depths=()
        elif digit=="S" and int(q)%2**(l-1)==u:
            depths={2:(2,3),3:(4,),4:()}[l]
        if not depths:assert order[-1]==70
    return depths,prev.prev.request(k,code,cut)


@cache
def price(req):
    depths,data=req
    if not depths:
        return prev.prev.price(data)|{70:0}
    if depths==(1,):
        return prev.prev.price(data)
    original=core.mixed[70]
    assert original==(1,0,1,1,0) and data[0]==0
    values=[]
    try:
        for depth in depths:
            core.mixed[70]=(depth,*original[1:])
            values.append(prev.prev.price(data))
    finally:
        core.mixed[70]=original
    n=len(values)
    return {m:(sum(r[m] for r in values)+n-1)//n for m in core.mixed}


def install():
    prev.install()
    from row270 import sieve
    assert sieve.mixed is core.mixed
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    if "--fast" in sys.argv:
        from spot240 import four
        core.task=four.accelerate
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
