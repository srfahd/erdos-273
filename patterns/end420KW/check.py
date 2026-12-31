"""Eliminate 420 on the half of 100 in R1 using the two disjoint-support unions."""
from functools import cache
from pathlib import Path
from math import gcd
from collections import Counter
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restrict70W import check as m
from spot240.four import accelerate
first,prev,core,cut,Q,t=m.first,m.prev,m.core,m.cut,m.Q,m.t
prefixes=tuple(e+ih for e in "37" for ih in ("90","01","21","41"))


def cases():
    for k in prefixes:
        for tail in ("9919","0199","1099","1299","0009","1109"):
            if k+tail=="7211109":
                for q in "02":yield k+tail[:3]+q
            else:yield k+tail


tags=tuple(cases())


def code_for(tag):
    code=first.code_for("L30"+tag[1])
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    e,i,h,y,p,j,q=map(int,code[-3])
    if n==240:return r%6==0 and r%16==2*e
    if n==280:return r%4==0 and (q==9 or r%8==2*q)
    if n==352:return r%16==6
    if n==396:return r%12==4+6*h
    if n==420:return r%12==10
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    e,i,h,y,p,u,q=map(int,params[-3])
    a,b,c=first.position(z,t,j,k,params)
    c+=int(t==3)
    if z:
        c+=int(j%3==y)+int(j%3==p and t%2==h)
        b=min(5,b+int(j==u))
        return a,b,c,0,200,"S" if t%2 else "P"
    a+=200*int(t%8==e)
    return a,b,c,0,200*int(j!=0),"R" if j and t%4==q else "P"


@cache
def cell(z,caps,a,b,c,s,width,mode):
    d,e,f=caps
    r=Q(200,1000-d)
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    if z==0:
        H,high,pure,credit=m.cell(z,caps,a,b,c,s,width)
        if mode=="R":
            assert b<=4 and width==200
            v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((7,11),(e,f)))
            H=Q(min(800,a)-d,1000-d)
            J=r*(B(2)-B(0))
            pure=((1-H)*(1-B(0))-J)*(1-C(0))
            def coeff(i,j,k):
                U,V,W=[1-l/n if n and not q else Q(1) for q,l,n in zip((i,j,k),(H,B(0),C(0)),(1-r,1-v,1-w))]
                if not i and not j:return max(Q(),U*V-J/((1-r)*(1-v)))*W
                return U*V*W
            high=tuple(coeff(*bits) for bits in t.prev.bits3)
        T=Q(width,1000-d)
        initial=C(0)*(B(0)*(1-H)+T*(B(2 if mode=="R" else 1)-B(0)))
        return H,high,pure,credit+initial
    assert a<=448 and b<=5 and c<=6 and not s

    d,e,f=caps
    r,v,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    H=Q(max(0,a-d),1000-d)
    U=1-H
    T=min(U,2*r)
    M=Q(200-min(160,max(0,d-a)),1000-d) if mode=="S" else Q()
    def B(i):
        return max(0,b+i-Q(7*e,1000))*v
    def C(i):
        return max(0,c+i-Q(11*f,1000))*w
    def k(i,j):
        return v*w*max(0,1-max(0,Q(7*e,1000)-b-i)-max(0,Q(11*f,1000)-c-j))
    V,W=B(0),C(0)
    D,F=B(1)-V,C(1)-W
    G=B(2)-B(1) if mode=="S" else Q()
    assert 0<=D+G<=1-v-V and 0<=F<=1-w-W and r<=T<=U
    k0=k(0,0)
    kL=k(0,1)-k0
    kE=k(1,0)-k0
    budget=(1-V-D-G)*(1-W-F)
    assert 0<=k0<=k0+kL<=k0+kL+kE<=v*w<=budget
    slack=budget-k0-kL
    cross=min((D+G)*F,slack)
    kE=min(kE,slack-cross)
    assert k0+kL+kE+cross<=budget
    def joint(X,Y,Z):
        return max(Q(),(Y*Z-k0)*X-(Z*D+kE)*T-Z*G*M-(Y*F+kL-(D+G)*F+cross)*r)
    def high(i,j,l):
        normal=1-r,1-v,1-w
        widths=tuple(p-(0 if bit else loss) for p,bit,loss in zip(normal,(i,j,l),(H,V,W)))
        X,Y,Z=widths
        if not all(normal):return core.prod(x/y if y else 1 for x,y in zip(widths,normal))
        if not j and not l:
            if i:return max(Q(),Y*Z-k0)/((1-v)*(1-w))
            return joint(X,Y,Z)/core.prod(normal)
        mass=X*Y*Z
        if not i and not j:mass-=(T*D+M*G)*Z
        if not i and not l:mass-=r*F*Y
        return max(Q(),mass)/core.prod(normal)
    coeff=tuple(high(*bits) for bits in t.prev.bits3)
    pure=joint(U,1-V,1-W)
    credit=C(0)*(V*U+T*D+M*G)+V*r*F
    assert 0<=pure<=1 and all(0<=x<=1 for x in coeff)
    return H,coeff,pure,credit



def request(key,code,cut):
    _,z,l,u=key[:4]
    how="T" if not z else 0
    e,i,h,y,p,j,q=map(int,code[-3])
    if z==1:
        if j==1:how=2
        if l>=2 and u%2==h and y!=p:
            assert how==0
            how=1
    return how,prev.request(key,code,cut)


@cache
def price(row):
    how,data=row
    if not how:return prev.price(data)
    if how in (1,2):
        z,(job,flag,delta),extra=data
        shape,caps,order,bands=job
        assert z==1 and all(lo==hi for lo,hi in extra)
        missing=(396,)*(how&1)+(378,)*(how>>1)
        order=tuple(n for n in order if n not in missing)+missing
        choices={1:((3,2,2),(3,1,2)),2:((5,2,2),(1,2,1))}
        old=core.mixed[198],core.mixed[126]
        try:
            def trial(a,b):
                core.mixed[198]=(1,a,0,0,1)
                core.mixed[126]=(1,b,0,1,0)
                return first.x.union(((shape,caps,order,bands),flag,delta,extra))
            rows=[(d,trial(a,b)) for d,a,b in choices[how]]
            return {n:0 if n in missing else (sum(d*f[n] for d,f in rows)+5)//6 for n in order}
        finally:
            core.mixed[198],core.mixed[126]=old
    if how=="T":
        z,(job,flag,delta),extra=data
        shape,caps,order,bands=job
        old=core.mixed[70],core.mixed[280]
        try:
            def endpoint(a):
                core.mixed[70]=(1,a,1,1,0)
                core.mixed[280]=(3,a,1,1,0)
                return core.task(job)
            A,B=endpoint(1),endpoint(2)
            return {n:(5*A[n]+B[n]+5)//6 for n in order}
        finally:
            core.mixed[70],core.mixed[280]=old

    raise ValueError(how)


def install():
    m.install()
    if "--fast" in sys.argv:core.task=accelerate
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


fixed=(22,28,42,66,70,88,112,126,198,210,330,378,396)
labels=tuple(sorted(n for n,(_,_,h,b,c) in core.mixed.items()
                    if bool(b)!=bool(c) and n not in fixed))
types=tuple(sorted({core.mixed[n][2:] for n in labels}))
scale=10**24
assert len(labels)==296 and sum(n%5==0 for n in labels)==193
assert all(2**a*3**b*5**h*7**i*11**j==n for n in labels
           for a,b,h,i,j in [core.mixed[n]])


@cache
def rates(z,a,b,c,d,e,f,width):
    a=min(a,800)
    assert 0<=a<=800 and 0<=b<=5 and 0<=c<=6
    v=Q(200,1000-d)
    W=Q(200-min(160,max(0,d-a)),1000-d)
    U=min(Q(1),Q(1000-a,1000-d))
    assert 0<v/5<=W<=v<=U
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    T=min(U,2*v) if z else v if width else Q()
    def calc(h,i,j):
        w=U if not h else W if h==i==1 else v/5**(h-1)
        if i:
            q=Q(1,7**(i-1))
            p=min(w,T)
            return C(0)*(p*(B(1+q)-B(1))+(w-p)*(B(q)-B(0)))
        q=Q(1,11**(j-1))
        p=min(w,v) if z else Q()
        return B(0)*(p*(C(1+q)-C(1))+(w-p)*(C(q)-C(0)))
    return tuple((typ,g) for typ in types if (g:=calc(*typ)*scale//1))


def fees(keys,code,allowed,position,omit=()):
    assert set(omit)<=set(labels)
    rows={typ:[0]*864 for typ in types}
    for x in range(0,864,2):
        if x%3==2:continue
        reg=x%3
        a,b,c,s,width,mode=position(reg,x//2%16,x%27//3,0,code[14:])
        for (_,z,l,u,d,e,f,order),w in keys:
            if z!=reg or x%(1<<l)!=2*u:continue
            for typ,q in rates(reg,a,b,c,d,e,f,width):
                rows[typ][x]+=w*q
    charges={}
    for n in labels:
        if n in omit:continue
        i,j,h,b,c=core.mixed[n]
        r=2**i*3**j
        k,g=gcd(r,864),gcd(r,144)
        assert k%g==0
        row=rows[h,b,c]
        subtotals=[sum(row[y::k]) for y in range(k)]
        charges[n]={y:Q(min(subtotals[y::g])*k,r*864*scale)
                    for y in range(g) if allowed(n,y,code,None,m.cut)}
    return charges


def gains(keys,code,prices,w,allowed,position,omit=()):
    assert sum(v for _,v in keys)==w
    charges=fees(keys,code,allowed,position,omit)
    delta=Counter()
    for n,row in charges.items():
        P={y:Q(prices[n][y],core.S) for y in row}
        old=max(P.values())
        new=max([Q()]+[P[y]-v for y,v in row.items()])
        assert old>=new
        delta[n]=(old-new)*10**15//w
    return tuple(delta[n] for n in labels)



omit=(280,336,352,420)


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


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(prefixes)
    return {tag:data[tag[:3]] for tag in tags}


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
