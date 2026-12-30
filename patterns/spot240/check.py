"""Restrict 40 to a single binary eighth within the progression of 30."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from anchor02 import check as base
from spot40 import check as ordinary

prev,core,six=base.prev,base.core,base.six
cell=ordinary.cell
cut=base.cut
tags=tuple(f"{k:03b}-49" for k in range(7))+("111-09","111-19","111-30","111-33")


def code_for(tag):
    bits,tail=tag.split("-")
    code=prev.code_for(bits+"-0123-0123")
    return code[:-2]+tuple(map(int,tail))+code[-2:]


def allowed(m,r,code,u,c):
    q,v=code[-4:-2]
    if m==88 and q<4:return r%8==2*q
    if m==250 and v!=9:return r%2==v%2
    return prev.allowed(m,r,code[:-4]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    s,_,_,q,v=params[:5]
    if z==0 and t%8==s+4:
        L-=200
    return L+8*(v==0),b,c+(t%4==q),1+e


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    drop=z==0 and code[7]%(2**(l-1))!=u
    perm=tuple(m for m in order if m!=40)+(40,) if drop else tuple(order)
    caps=d,e,f
    return drop,4 if z==0 else 3,(core.geometry(z,l,u,c)[0],caps,perm,prev.b.envelope(z,l,u,caps,code)[0])


def price(req):
    drop,depth,job=req
    original=core.mixed[40]
    assert original==(3,0,1,0,0)
    try:
        core.mixed[40]=(depth,*original[1:])
        vals=core.task(job)
    finally:
        core.mixed[40]=original
    return vals | {40:0} if drop else vals


def install():
    base.install()
    if "--fast" in sys.argv:
        if __package__:
            from .four import accelerate
        else:
            from four import accelerate
        core.task=accelerate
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


if __name__=="__main__":
    ordinary.verify(sys.modules[__name__])
