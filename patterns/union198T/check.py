"""Coalescing singleton columns on disjoint ternary supports."""
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same100T import check as prev
from half280T.check import envelope
from even270T.check import cell
from pairedFast import accel
base,cut=prev.base,prev.cut
core,six=base.core,base.six
tags=tuple(f"{r}{h}" for r in (0,1,3) for h in range(2))

def code_for(tag):
    return prev.code_for(tag[0])

def allowed(tag,m,r,code,u,c):
    if m==396:return r%6==4 and r%4==2*int(tag[-1])
    return prev.allowed(tag,m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,(c,e)=base.prev.position(z,t,j,k,params[:3]+params[-2:])
    a=L+8+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    c+=int(t%4==params[3])
    return a,b,c,1+e,z

def selector(tag,z,l,u):
    if z==1 and l>=2 and u%2==int(tag[-1]):
        return 198,396,2

def request(choose,tag,key,code,c):
    _,z,l,u=key[:4]
    absent,depths,job=base.prev.request(key,code,c)
    pair=choose(tag,z,l,u)
    if pair:
        kept,missing,D=pair
        assert z==1 and absent==(150,)
        shape,caps,order,bands=job
        perm=tuple(m for m in order if m not in absent+(missing,))+(missing,)+absent
        job=shape,caps,perm,bands
    return pair,(absent,depths,job)

def price(req):
    pair,row=req
    if not pair:return base.price(row)
    kept,missing,D=pair
    old=core.mixed[kept]
    assert old[1]==2 and D in (2,6)
    def run(bands):
        (lo,hi)=row[2][-1]
        job=(*row[2][:-1],(lo,bands))
        result=base.price((*row[:2],job))
        base.price.cache_clear()
        base.prev.prev.price.cache_clear()
        return result
    lo,hi=row[2][-1]
    outer=tuple((D*b-a)/(D-1) for a,b in zip(lo,hi))
    initial=run(outer)
    try:
        core.mixed[kept]=(old[0],1,*old[2:])
        broad=run(lo)
    finally:
        core.mixed[kept]=old
    return {m:0 if m==missing else ((D-1)*initial[m]+broad[m]+D-1)//D for m in initial}

def install():
    base.install()
    assert accel.mixed is core.mixed
    six.positions=position
    six.cell=cell
    base.prev.b.envelope=envelope

def run(tag,cert,bounds,code,rule,choose):
    core.allowed=lambda m,r,x,u,c:rule(tag,m,r,x,u,c)
    core.request=lambda key,x,c:request(choose,tag,key,x,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[core.request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*base.prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    together=sum(210 not in absent and base.paired(job[1][1]) for _,(absent,_,job) in req)
    base.prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,together,val,extra,val+extra

def verify(folder,variants,setup,code,rule,choose):
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    setup()
    bounds=core.revised(note,update)
    cert=base.certificates(folder,variants)
    print("case tests grouped base credit margin")
    for tag in variants:
        row=run(tag,cert[tag],bounds,code(tag),rule,choose)
        print(*row,flush=True)
        assert row[-1]>0

if __name__=="__main__":
    verify(here,tags,install,code_for,allowed,selector)
