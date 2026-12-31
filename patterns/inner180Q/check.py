"""Exclude the second half for 180 in 22 positions with 352 on the quarter of 88."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
from all296DV.check import gains
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price=prev.request,prev.price
raw=tuple(tag for tag in prev.cases if tag[0]=='3' and tag[4]==tag[6] and tag[5] in '03')
assert len(raw)==22


def split(tag):
    y,u,e,h=map(int,tag[4:8])
    return tuple(s+j for s in ('H137' if h and y else 'R') for j in '012')


cases=tuple(tag+s for tag in raw for s in split(tag))
assert len(cases)==len(set(cases))==120


def source(tag):
    y,u,e,h=map(int,tag[4:8])
    d=m.source(tag[1])
    if tag[8]=='R':return d+'R'+str(h)
    return d+tag[8]+str(int(tag[9]=='1' and tag[8] in 'H13'))


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def code_for(tag):
    assert tag in cases
    a=prev.code_for(tag[:8])
    return (*a[:18],tag[8:],*a[18:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,(*params[:4],*params[5:]))
    s400=params[4]
    if z:
        if t%2==1 and j%3==int(s400[1]) and a+8<=448:a+=200
        if str(t%8)==s400[0]:a+=40
    return a,b,c+int(t==3),s,omit,large


def allowed(n,a,code,u,c):
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12==4
    if n==180:return a%12==10
    if n==352:return a%16==6
    if n==400:
        if code[18][0]=='R':return a%2==0
        if code[18][0]=='H':return a%4==0
        return a%16==2*int(code[18][0])
    return prev.allowed(n,a,(*code[:18],*code[19:]),u,c)


@cache
def markcell(caps,a,b,c):
    d,e,f=caps
    assert a<=688 and b<=5 and c<=6
    v,x,y=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    alpha,beta,eta=1-v,1-x,1-y
    assert 2*x<=1
    H=Q(max(0,a-d),1000-d)
    U=1-H
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def C(i):
        return Q(max(0,1000*(c+i)-11*f),11*(1000-f))
    def W(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    T=W(1)
    g=min(2,6-b)
    V,L=B(0),C(0)
    D=B(g)-V
    J=T*D
    F=C(1)-L
    assert 0<=J<=v*D and 0<=D<=beta-V and 0<=F<=eta-L
    def k(i,j):
        return x*y*max(Q(),1-max(Q(),Q(7*e,1000)-b-i)-max(Q(),Q(11*f,1000)-c-j))
    k0=k(0,0)
    kL=k(0,1)-k0
    slack=(1-V-D)*(1-L-F)-k0-kL
    h=min(D*F,slack)
    kE=min(k(g,0)-k0,slack-h)
    assert min(k0,kL,h,kE)>=0
    def joint(X,Y,Z):
        return max(Q(),(Y*Z-k0)*X-(Z-F+(h/D if D else 0))*J-kE*T-(Y*F+kL)*v)
    pure=joint(U,1-V,1-L)
    def high(i,j,l):
        X=1 if i or not alpha else 1-H/alpha
        Y=1 if j or not beta else 1-V/beta
        Z=1 if l or not eta else 1-L/eta
        if not alpha*beta*eta:return X*Y*Z
        if not j and not l:
            if i:return max(Q(),(beta-V)*(eta-L)-k0)/(beta*eta)
            return joint(U-v,beta-V,eta-L)/(alpha*beta*eta)
        value=X*Y*Z
        if not i and not j:value-=J*Z/(alpha*beta)
        if not i and not l:value-=v*F*Y/(alpha*eta)
        return max(Q(),value)
    return H,tuple(high(*bits) for bits in six.bits3),pure



@cache
def cell(z,caps,a,b,c,s,omit,large):
    if not z:return prev.pair.cell(z,caps,a,b,c,s,omit,large)
    assert large and not s and not omit and a<=680 and b<=5 and c<=6
    H,high,pure=markcell(caps,a+8,b,c)
    d,e,f=caps
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    W=Q(200-min(160,max(0,d-a-8)),1000-d)
    v=Q(200,1000-d)
    assert 0<W<=v<=1-H
    saving=C(0)*((1-H)*B(0)+W*(B(2)-B(0)))+B(0)*v*(C(1)-C(0))
    return H,high,pure,saving


def install():
    prev.pair.install()
    six.positions=position
    core.allowed=allowed
    six.cell=cell


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,allowed,position,omit=(352,)))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    return n,val,credit,sum(delta),val+credit+sum(delta)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit increments margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
