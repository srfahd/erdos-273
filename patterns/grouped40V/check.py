"""A common digit of 40, 70 and 210. First place 270."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from union126 import check as prev
from fifth180V import weighted3
from pairedFast import accel
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
ordinary=six.cell
tags=tuple(q+x for q in "013" for x in "XBC")


def code_for(tag):
    return (*prev.code_for("111")[:-1],tag,"111")


def allowed(m,r,code,u,c):
    q,_=code[-2]
    if m==88:return r%8==2*int(q)
    if m==126:return r%6==4
    if m==270:return r%2==1 if code[-2][1]=="X" else r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    q,_=params[-2]
    a,b,c=prev.position(z,t,j,k,params)
    b+=z*int(j%3==0)
    c+=int(t%4==int(q))
    path=params[-2][1]
    if z==1 and path in ("B","C") and j==int(path=="C"):a+=200
    return a,b,c,t%4==1


@cache
def cell(z,caps,a,b,c,omit):
    d,e,f=caps
    assert a<=880 and (not z or 7*(1000-e)>=2000)
    if not omit:
        return (*ordinary(z,caps,a,b,c,0,0)[:3],Q())
    H=Q(max(0,min(a,800)-d),1000-d)
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    def ratio(p,loss,cap,bit):
        alpha=1-Q(1000,p*(1000-cap))
        return 1-loss/alpha if alpha and not bit else Q(1)
    coeff=tuple(ratio(5,H,d,i)*ratio(7,B,e,j)*ratio(11,C,f,k)
                for i,j,k in six.bits3)
    pure=min(1,Q(1000-a,1000-d))*(1-B)*(1-C)
    return H,coeff,pure,Q()


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    job,strip,delta=prev.x.request(k,code,cut)
    assert not strip and not delta
    depths=(1,)
    if z<2:
        if l==1:depths=(1,2)
        elif l==2 and u==1:depths=(3,)
        elif l>=3 and u%4==1:
            depths=()
            missing=[70,210] if z else [70]
            assert order[-len(missing):]==missing
    if z==1:assert depths in ((),(1,))
    return z,depths,job


@cache
def price(req):
    z,depths,job=req
    if not depths:
        omit=(70,210) if z else (70,)
        return core.task(job)|{m:0 for m in omit}
    if z==1:return accel.task(job)
    values=[]
    origin=core.mixed[70]
    assert origin==(1,0,1,1,0)
    try:
        for depth in depths:
            core.mixed[70]=(depth,*origin[1:])
            values.append(core.task(job))
    finally:
        core.mixed[70]=origin
    n=len(values)
    return {m:(sum(r[m] for r in values)+n-1)//n for m in core.mixed}


def install():
    t.install()
    weighted3.install(core)
    from row270 import sieve
    assert sieve.mixed is core.mixed is accel.mixed
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={s.replace("C","B") for s in tags}
    return {t:data[t.replace("C","B")] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
