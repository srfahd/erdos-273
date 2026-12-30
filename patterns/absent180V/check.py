"""Omit 180 in each regional comparison."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from anchor02 import check as base
from halves02.check import bound

prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=tuple(f"{k:03b}" for k in range(8))


def code_for(tag):
    return prev.code_for(tag+"-0123-0123")


def allowed(m,r,code,u,c):
    if m in (150,210):return r%6 in (0,4)
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    return L-40*(z==0),b,c,1


def cell(z,caps,a,b,c,n):
    return bound(0,caps,a,b,c,n,False)


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    perm=tuple(m for m in order if m!=180)+(180,)
    caps=d,e,f
    return (core.geometry(z,l,u,c)[0],caps,perm,prev.b.envelope(z,l,u,caps,code)[0])


def price(job):
    return core.task(job) | {180:0}


def install():
    base.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def run(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    return tag,count,val,extra,val+extra


def verify(c):
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    c.install()
    bounds=core.revised(note,update)
    cert=base.certificates(c.here,c.tags)
    print("case tests base credit margin")
    for tag in c.tags:
        row=c.run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0


if __name__=="__main__":
    verify(sys.modules[__name__])
