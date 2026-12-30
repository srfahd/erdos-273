"""Restrict 70 to two thirds on one half of the progression of 30."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from high180T.check import prev,core,base,six,cut,halves,envelope,cell
tags=("0","1","3")


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+(int(tag),)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12==0
    if m==88:return r%8==2*int(tag)
    if m==280 and tag=="3":return r%8==0
    if m in (112,240,250,280,420):return r%2==0
    if m in (198,270,330,336,378,396,462):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q=params[3]
    Y=z==0 and t%2==0 and j%3==0
    a=L+8+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    c+=int(t%4==q)
    n=min(6-b,1-Y+e+int(q==3 and t%4==0))
    return a,b,c,n,0


def request(key,code,c):
    _,z,l,u=key[:4]
    return (z==0 and l>=2 and u%2==0),prev.request(key,code,c)


def price(req):
    short,row=req
    if not short:return base.price(row)
    assert row[:2]==((210,),(2,))
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    broad=base.price(row)
    base.price.cache_clear()
    prev.prev.price.cache_clear()
    try:
        core.mixed[70]=(1,2,1,1,0)
        narrow=base.price(row)
    finally:
        core.mixed[70]=old
        base.price.cache_clear()
        prev.prev.price.cache_clear()
    return {m:(v+narrow[m]+1)//2 for m,v in broad.items()}


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope
    core.request=request


def run(tag,cert,bounds):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:allowed(tag,m,r,x,u,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    grouped=sum(210 not in missing and base.paired(job[1][1]) for _,(missing,depth,job) in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,grouped,val,extra,val+extra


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
