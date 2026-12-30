"""Delete the entire trace of 40 from either large region."""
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
tags=tuple(f"{k:03b}-{z}" for k in range(8) for z in range(2))


def code_for(tag):
    bits,zone=tag.split("-")
    code=prev.code_for(bits+"-0123-0123")
    return code[:-2]+(int(zone),)+code[-2:]


def allowed(m,r,code,u,c):
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    if z==params[3] and t%4==params[0]:
        L-=200
    return L,b,c,1+e


def cell(z,caps,a,b,c,n):
    return bound(0,caps,a,b,c,n,False)


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    drop=z==code[-3]
    perm=tuple(m for m in order if m!=40)+(40,) if drop else tuple(order)
    caps=d,e,f
    return drop,(core.geometry(z,l,u,c)[0],caps,perm,prev.b.envelope(z,l,u,caps,code)[0])


def price(req):
    drop,job=req
    vals=core.task(job)
    return vals | {40:0} if drop else vals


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
