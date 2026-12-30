"""Quarter 1 of 88 with 270 on the common digit in the progression of 30."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from exteriorFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=("109","139")
code_for=prev.code_for


def allowed(m,r,code,u,c):
    if m==270:return r%6==0
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,_,_=prev.position(z,t,j,k,params)
    omit=z==0 and j==0
    s=40*(1+t%2) if omit else 0
    return a+200*omit-s,b,c,s,omit,t%2,params[-2]


def reduction(case,z,d,odd):
    minimum=200+240*(z==0)+odd*(40+200*(z==0))+8*(case=="109")
    return (1-z+odd) if d<=minimum else 0


@cache
def cell(z,caps,a,b,c,s,omit,odd,case):
    d,e,f=caps
    assert b+1+z<=6
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if a>=1000:
        assert omit and a in (1000,1008)
        return Q(max(0,800-d),1000-d),(Q(),)*8,Q(),credit
    if omit:
        assert a in (600,608,800,808)
        return (*prev.base.cell(z,caps,a,b,c,True)[:3],credit)
    assert not s
    if not reduction(case,z,d,odd):
        return prev.base.cell(z,caps,a,b,c,False)
    return prev.cell(z,caps,a,b,c,0,False)


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    job,strip,delta=prev.base.prev.x.request(k,code,cut)
    assert not strip and not delta
    assert z>=2 or l>=2
    return z,(reduction(code[-2],z,d,u%2) if z<2 else 0),job


@cache
def price(req):
    z,r,job=req
    if z:return prev.price(req)
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    rows=[]
    try:
        for j,w in ((1,5),(2,1)):
            for power,n in ((1,4-r),(2,r)):
                if not n:continue
                core.mixed[70]=(1,j,power,1,0)
                rows.append((w*n,core.task(job)))
    finally:
        core.mixed[70]=old
    return {m:(sum(w*v[m] for w,v in rows)+23)//24 for m in core.mixed}


def install():
    prev.install()
    if "--fast" in sys.argv:
        from spot240 import four
        core.task=four.accelerate
    six.positions=position
    six.cell=cell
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
    for tag,cert in weights().items():
        run(tag,bounds,cert)
