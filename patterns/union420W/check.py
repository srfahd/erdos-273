"""One extra digit at 5 on the half of 100 when 420 is in the progression of 42."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restrict70W import check as m
first,prev,core,cut,Q,t=m.first,m.prev,m.core,m.cut,m.Q,m.t
tags=("T30",)
request=m.request


def code_for(tag):
    assert tag in tags
    code=first.code_for("L309")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    if n==420:return r%12==10
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    return (*m.position(z,t,j,k,params),2+t%2)


@cache
def cell(z,caps,a,b,c,s,width,n):
    if z==0:return m.cell(z,caps,a,b,c,s,width)
    assert z==1 and not s and a<=448 and b<=5 and c<=3 and n in (2,3)
    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=min(U,n*r)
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
        T=min(U,entry[-1]*v)
        assert v<=T<=U
        pairs.append((1-T,U-T))
    def matrix(k):
        ordered=sorted((x[k] for x in pairs),reverse=bool(k))
        row=tuple(core.band(ordered,a) for a in range(1,5))
        return prev.prev.correct((row,row),l)
    return matrix(0),matrix(1)



@cache
def price(row):
    how,data=row
    z,(job,flag,delta),extra=data
    if z!=1:return m.price(row)
    assert how=="-" and not flag and not delta and extra is not None
    shape,caps,order,bands=job
    assert 420 in order
    order=tuple(x for x in order if x!=420)+(420,)
    return prev.price((z,((shape,caps,order,bands),flag,delta),extra))|{420:0}


def install():
    m.install()
    t.prev.positions=position
    t.prev.cell=cell
    prev.strips=strips
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    return {tags[0]:data}


def compare(tag,cert,bounds):
    code=code_for(tag)
    req={request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    assert count==sum(k[0]=="p" for k,v in cert)
    assert all(not t.envelope(z,l,u,(d,e,f),code)[3]
               for (p,z,l,u,d,e,f,order),v in [(k,v) for k,v in cert if k[0]=="p"])
    return count,val


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
