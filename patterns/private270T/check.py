"""Shortening 270 to a half independently of the omission at 150."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left198T import check as first
from thirds420.check import envelope
from pairedFast import accel
base,cut=first.base,first.cut
prev,core,six=first.prev,first.core,first.six
cell=first.cell
tags=tuple(f"{q}-{v}-{s}" for q in (0,1,3) for v in ("00","10","11")
           for s in ("01","10","11"))


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+tuple(map(int,tag.replace("-","")))+code[-2:]


def allowed(m,r,code,u,c):
    q,v,h,w,y=code[10:15]
    if m in (250,280):return r%2==0
    if m in (198,330):return r%6==4
    if m==270:return r%6==4*w
    if m==420:return r%6==4*v and r%4==2*h
    if m==88:return r%8==2*q
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,v,h,w,y=params[3:8]
    L+=8+200*(z==w and t%2==y and j==(k if z else 0))
    c+=int(t%4==q)
    n=1+e+int(z==v and t%2==h)
    return L,b,c,n,z


def request(key,code,c):
    _,z,l,u=key[:4]
    w,y=code[13:15]
    absent,depths,job=prev.request(key,code,c)
    drop=(z==w and l>=2 and u%2!=y)
    if drop:
        shape,caps,order,bands=job
        rest=tuple(m for m in order if m!=270 and m not in absent)
        job=shape,caps,rest+(270,)+absent,bands
    return z==w,drop,(absent,depths,job)


def price(req):
    clipped,drop,row=req
    old=core.mixed[270]
    if clipped:
        core.mixed[270]=(2,*old[1:])
    try:
        vals=base.price(row)
    finally:
        core.mixed[270]=old
        base.price.cache_clear()
        prev.prev.price.cache_clear()
    return vals | ({270:0} if drop else {})


def install():
    base.install()
    assert accel.mixed is core.mixed and core.mixed[270]==(1,3,1,0,0)
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope
    core.allowed=allowed
    core.request=request


def run(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    together=sum(210 not in missing and base.paired(job[1][1]) for _,_,(missing,_,job) in req)
    return tag,count,together,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=base.certificates(here,tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
