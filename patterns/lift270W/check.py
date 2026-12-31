"""Exclude the digit of 150 at 270 using the two possible digits at 100."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rightDistinctW import check as first
from n5V import check as lift
Q,t,prev,core,cut=first.Q,first.t,first.prev,first.core,first.cut

from avoid270W import check as base
tags=("E30i9","M30i9")
allowed=base.allowed


def code_for(tag):
    assert tag in tags
    code=first.code_for("L309")
    return (*code[:-2],tag,*code[-2:])


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=first.position(z,t,j,k,params)
    c+=int(t==3)
    s=40*int(z==j==0)*(1+int(tag[0]=="E" and t%2))
    return a-s,b,c,s,tag[0]=="M" and bool(t%2)


@cache
def cell(z,caps,a,b,c,s,fractional):
    if z==0:return base.cell(z,caps,a,b,c,s,fractional)
    assert not s
    assert z==1 and a<=800 and b<=5 and c<=9
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=min(U,(9*r/5 if fractional else 2*r))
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
    coeff=tuple(high(*bits) for bits in t.prev.bits3)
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
        T=min(U,9*v/5 if entry[-1] else 2*v)
        assert v<=T<=U
        pairs.append((1-T,U-T))
    def matrix(k):
        ordered=sorted((x[k] for x in pairs),reverse=bool(k))
        row=tuple(core.band(ordered,a) for a in range(1,5))
        return prev.prev.correct((row,row),l)
    return matrix(0),matrix(1)


def request(key,code,cut):
    _,z,l,u=key[:4]
    r=int(code[-3][0]=="M" and z==0 and l>=2 and u%2)
    return r,prev.request(key,code,cut)


def install():
    base.install()
    t.prev.positions=position
    t.prev.cell=cell
    prev.strips=strips
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {tag:data[tag] for tag in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in tests}
    jobs={r:lift.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
