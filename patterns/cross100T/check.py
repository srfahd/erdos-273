"""Contradict agreement of 100 and 40 when 270 lies with 30."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from anchor02 import check as base
from halves02.check import bound
from pairedFast import accel

prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=tuple(x+q for x in "DF" for q in "013")+("L0","L1","LD3","LF3")


def code_for(tag):
    code=prev.code_for("111-0123-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(m,r,code,u,c):
    if m==88:return r%8==2*int(code[-3][-1])
    if m in (250,280,420):return r%2==0
    if m==270:return r%6==0
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    mode,q=params[3][:-1],params[3][-1]
    Y=z==0 and j==0
    a=L+8-40*(t%4==1)+200*Y-40*(Y and mode.endswith("F"))
    n=1+e-int(z==0 and t%2==1 and not mode.startswith("L"))
    return a,b,c+int(t%4==int(q)),n,mode


@cache
def cell(z,caps,a,b,c,n,mode):
    result=bound(0,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if z:return result
    H,F,P,C=result
    d,e,f=caps
    if mode.endswith("D") and a==1048:
        assert b==0 and n<=1 and C>=Q(48,1000-d)
        C+=Q(152,1000-d)
    if not mode.startswith("L"):
        return H,F,P,C
    assert n==1
    v,x,y=(Q(1000,t*(1000-r)) for t,r in zip((5,7,11),caps))
    w=Q(200-min(160,max(0,d-a)),1000-d)
    shrink=min(v/5,w-v/5)
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    K=Q(max(0,1000*c-11*f),11*(1000-f))
    J=(w-shrink)*(B(1)-B(0))
    def high(i,j,k):
        if i or j or max(v,x,y)==1:
            return F[six.bits3.index((i,j,k))]
        Z=1 if k else 1-K/(1-y)
        return max(0,((1-H-v)*(1-B(0)-x)-J)*Z/((1-v)*(1-x)))
    P+=shrink*(B(1)-B(0))*(1-K)
    C+=shrink*(B(1)-B(0))*(1-K)
    return H,tuple(high(*bits) for bits in six.bits3),P,C


def request(key,code,c):
    _,z,l,u=key[:4]
    mode=code[-3][:-1]
    absent,depths,job=prev.request(key,code,c)
    drop=[]
    if z<2 and (3-u)%min(4,2**(l-1))!=0:
        drop.append(100)
    if not mode.startswith("L") and z==0 and l>=2 and u%2==1:
        drop.append(70)
    shape,caps,order,bands=job
    perm=tuple(m for m in order if m not in drop+list(absent))+tuple(drop)+absent
    return mode,z,tuple(drop),(absent,depths,(shape,caps,perm,bands))


def price(req):
    mode,z,drop,row=req
    old={m:core.mixed[m] for m in (70,100,150)}
    if z<2:
        core.mixed[100]=(3,0,2,0,0)
    if z==0 and not mode.startswith("L"):
        core.mixed[70]=(2,0,1,1,0)
    def run():
        vals=base.price(row)
        base.price.cache_clear()
        prev.prev.price.cache_clear()
        return vals
    try:
        vals=run()
        if z==0 and mode.endswith("F"):
            core.mixed[150]=(1,2,2,0,0)
            short=run()
            vals={m:(5*vals[m]+short[m]+5)//6 for m in vals}
    finally:
        core.mixed.update(old)
    return vals | {m:0 for m in drop}


def install():
    base.install()
    assert accel.mixed is core.mixed
    assert core.mixed[70]==(1,0,1,1,0)
    assert core.mixed[100]==(2,0,2,0,0)
    six.positions=position
    six.cell=cell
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
    together=sum(z==1 and base.paired(job[1][1]) for _,z,_,(_,_,job) in req)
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
