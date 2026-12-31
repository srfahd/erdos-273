"""Eliminate 420 on the half of 28 in R1 using the two disjoint-support unions."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from end420KW import check as prior
from restrict70W import check as m
from spot240.four import accelerate
first,prev,core,cut,Q,t=m.first,m.prev,m.core,m.cut,m.Q,m.t
def cases():
    for e in '37':
        for y in '01':yield e+'90'+y+'999'
        yield e+'910099'
        for i in '024':
            for tail in ('0199','1099','1299','1189','1109'):
                yield e+i+'1'+tail


tags=tuple(cases())


code_for,price,gains=prior.code_for,prior.price,prior.gains


def allowed(n,r,code,u,c):
    if n==420:return r%12==4
    return prior.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    e,i,h,y,p,u,q=map(int,params[-3])
    a,b,c=first.position(z,t,j,k,params)
    c+=int(t==3)
    if z:
        c+=int(j%3==y)+int(j%3==p and t%2==h)
        b=min(5,b+int(j==u and u==0))
        return a,b,c,0,200,"U" if not t%2 and b<5 else "P"
    a+=200*int(t%8==e)
    return a,b,c,0,200*int(j!=0),"P"


@cache
def cell(z,caps,a,b,c,s,width,mode):
    if mode=="P":return prior.cell(z,caps,a,b,c,s,width,mode)
    assert mode=="U" and z==1 and b<=4 and width==200
    assert a<=448 and b<=5 and c<=6 and not s

    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=min(U,2*r)
    M=Q(200-min(160,max(0,d-a)),1000-d)
    def B(i):
        return max(0,b+i-Q(7*e,1000))*v
    def C(i):
        return max(0,c+i-Q(11*f,1000))*w
    def k(i,j):
        return v*w*max(0,1-max(0,Q(7*e,1000)-b-i)-max(0,Q(11*f,1000)-c-j))
    V,W=B(0),C(0)
    D,F=B(1)-V,C(1)-W
    assert 0<=B(2)<=1-v and 0<=D<=1-v-V and 0<=F<=1-w-W and r<=T<=U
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
        return max(Q(),(Y*Z-k0)*X-(Z*D+kE)*T-D*(Z-F)*M-(Y*F+kL-D*F+cross)*r)
    def high(i,j,l):
        normal=1-r,1-v,1-w
        widths=tuple(p-(0 if bit else loss) for p,bit,loss in zip(normal,(i,j,l),(H,V,W)))
        X,Y,Z=widths
        if not all(normal):return core.prod(x/y if y else 1 for x,y in zip(widths,normal))
        if not j and not l:
            if i:return max(Q(),Y*Z-k0)/((1-v)*(1-w))
            return joint(X,Y,Z)/core.prod(normal)
        mass=X*Y*Z
        if not i and not j:mass-=((T+M)*D)*Z
        if not i and not l:mass-=r*F*Y
        return max(Q(),mass)/core.prod(normal)
    coeff=tuple(high(*bits) for bits in t.prev.bits3)
    pure=joint(U,1-V,1-W)
    credit=C(0)*(V*U+T*D)+V*r*F
    assert 0<=pure<=1 and all(0<=x<=1 for x in coeff)
    return H,coeff,pure,credit



def request(key,code,cut):
    _,z,l,u=key[:4]
    how="T" if not z else 0
    e,i,h,y,p,j,q=map(int,code[-3])
    if z==1:
        if j==8:how=2
        if l>=2 and u%2==h and y!=p and p!=9:
            assert how==0
            how=1
    return how,prev.request(key,code,cut)


def install():
    m.install()
    if "--fast" in sys.argv:core.task=accelerate
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


omit=(280,336,352)


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,allowed,position,omit))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and len(delta)==296
    return n,val,credit,sum(delta),val+credit+sum(delta)


def source(tag):
    e,i,h,y,p,j,q=tag
    if h=='0':return e+'H'
    if i=='9':return e+'K'
    if i=='0':return e+'0'
    if j=='0':return e+i+'0'
    return e+'M'


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(x) for x in tags} and len(data)==12
    return {tag:data[source(tag)] for tag in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit gains margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
