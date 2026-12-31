"""The digits of 60 and 40 for distinct digits of 70 and 210 in 101."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rightDistinctW import check as base
from grouped40V.check import cell as unmarked

Q,t,core,cut,six=base.Q,base.t,base.core,base.cut,base.t.prev
tags=tuple("L"+qi+d for qi in ("00","02","10","30") for d in "BNW")


def code_for(tag):
    assert tag in tags
    code=base.code_for(tag[:3]+"9")
    return (*code[:-2],tag,*code[-2:])


def allowed(m,r,code,u,c):
    if m==600:return True
    return base.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=base.position(z,t,j,k,params)
    tag=params[-3]
    s=0
    if not z and not j:
        if tag[-1]=="B" and t%2==0:s=200
        if tag=="L30W":s=40
    omit=(not z and tag[-1]=="N" and t%2==0)
    single=(z==1 and tag[-1]=="W" and t%4==1)
    return a-s,b,c,s,omit,single


@cache
def cell(z,caps,a,b,c,s,omit,single):
    if not z:
        assert caps[0]<=a
        if omit:return unmarked(0,caps,a,b,c,True)
        return (*base.cell(0,caps,a,b,c)[:3],Q(s,1000-caps[0]))
    if not single:return base.cell(1,caps,a,b,c)
    # The joint 330/462 cap of meetDistinctV with one remaining digit.
    assert z==1 and a==448 and b<=5 and c<=9
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=r

    def B(i):
        return max(0,b+i-Q(7*e,1000))*v
    def C(i):
        return max(0,c+i-Q(11*f,1000))*w
    def k(i,j):
        return v*w*max(0,1-max(0,Q(7*e,1000)-b-i)-max(0,Q(11*f,1000)-c-j))
    V,W=B(0),C(0)
    D,F=B(1)-V,C(1)-W
    assert 0<=D<=1-v-V and 0<=F<=1-w-W and r<=T<=U
    k0=k(0,0)
    kL=k(0,1)-k0
    kE=k(1,0)-k0
    budget=(1-V-D)*(1-W-F)
    assert 0<=k0<=k0+kL<=k0+kL+kE<=v*w<=budget
    slack=budget-k0-kL
    cross=min(D*F,slack)
    kE=min(kE,slack-cross)
    assert k0+kL+kE+cross<=budget
    def joint(X,Y,Z):
        return max(Q(),(Y*Z-k0)*X-(Z*D+kE)*T-(Y*F+kL-D*F+cross)*r)
    def high(i,j,l):
        normal=1-r,1-v,1-w
        widths=tuple(p-(0 if bit else loss) for p,bit,loss in zip(normal,(i,j,l),(H,V,W)))
        X,Y,Z=widths
        if not all(normal):return core.prod(x/y if y else 1 for x,y in zip(widths,normal))
        if not j and not l:
            if i:return max(Q(),Y*Z-k0)/((1-v)*(1-w))
            return joint(X,Y,Z)/core.prod(normal)
        mass=X*Y*Z
        if not i and not j:mass-=T*D*Z
        if not i and not l:mass-=r*F*Y
        return max(Q(),mass)/core.prod(normal)
    coeff=tuple(high(*bits) for bits in six.bits3)
    pure=joint(U,1-V,1-W)
    credit=Q()
    assert 0<=pure<=1 and all(0<=x<=1 for x in coeff)
    return H,coeff,pure,credit


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    pairs=[]
    for q in range(u,8,2**(l-1)):
        entry=position(1,q,0,0,code)
        U=1-cell(1,caps,*entry)[0]
        T=v if entry[-1] else min(U,2*v)
        assert v<=T<=U
        pairs.append((1-T,U-T))
    def matrix(k):
        ordered=sorted((x[k] for x in pairs),reverse=bool(k))
        row=tuple(core.band(ordered,a) for a in range(1,5))
        return base.prev.prev.correct((row,row),l)
    return matrix(0),matrix(1)


def request(key,code,cut):
    _,z,l,u,d,e,f,order=key
    req=base.x.request(key,code,cut)
    assert req[1:]==(0,Q())
    job=z,req,strips(l,u,(d,e,f),code) if z==1 else None
    if not z and code[-3][-1]=="N":
        if l==1:return "half",job
        if not u%2:return "omit",job
    return "full",job


@cache
def price(row):
    how,req=row
    if how=="full":return base.prev.price(req)
    z,(job,_,_),_=req
    assert z==0
    shape,caps,order,bands=job
    if how=="omit":
        rank=tuple(n for n in order if n!=70)+(70,)
        return core.task((shape,caps,rank,bands))|{70:0}
    assert how=="half"
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        core.mixed[70]=(2,0,1,1,0)
        return core.task(job)
    finally:
        core.mixed[70]=old


def install():
    base.install()
    core.allowed=allowed
    t.prev.positions=position
    t.prev.cell=cell
    core.request=request


def weights():
    with gzip.open(here.parent/"support101W/weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[1:3] for k in tags}
    return {k:data[k[1:3]] for k in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    print(tag,n,val,credit,val+credit,flush=True)
    assert val+credit>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():compare(tag,cert,bounds)
