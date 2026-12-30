"""A union at seven with a compulsory rectangle at seven and eleven."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterDistinctV import check as prev
Q,t,x,core,cut=prev.Q,prev.t,prev.x,prev.core,prev.cut
six=t.prev
tags=tuple((here/'cases.txt').read_text().split())


def code_for(tag):
    case,i,dest,m=tag.split('-')
    code=prev.code_for(case+'30')
    return (*code[:-1],(int(i),dest,int(m)),code[-1])


def allowed(m,r,code,u,c):
    i,d,n=code[-2]
    if m==n:
        if d=='3':return r%6==3
        if d=='5':return r%6==5
        if d=='1':return r%6==4
        if m==280:return r%8==2*int(d[1])
        return r%12==4*int(d[0])+6*int(d[1])
    if m==336 and i!=9:return r%6==4 and r%16==2*i
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c=prev.position(z,t,j,k,params)
    i,d,n=params[-2]
    return a,b+int(z==1 and t%8==i),c


@cache
def cell(z,caps,a,b,c):
    if z==0:return prev.prev.cell(z,caps,a,b,c)
    assert z==1 and a<=800 and b<=5 and c<=9
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=min(U,2*r)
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


def install():
    prev.install()
    core.allowed=allowed
    six.positions=position
    six.cell=cell


def weights():
    with gzip.open(here/'weights.gz') as stream:
        data=json.load(stream)
    assert set(data)=={t[1:] for t in tags}
    return {t:data[t[1:]] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req={core.request(k,code,cut) for k,v in keys}
    jobs={r:prev.prev.price(r) for r in req}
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
