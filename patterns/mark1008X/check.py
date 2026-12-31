"""Two alternatives for the width of 1008 after removing 576 in region 3."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from third486X import check as prev
from fifth180V import weighted3 as wg
from restore112DV import check as renew
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
request,cell=prev.request,prev.cell
P=256*243
cases=tuple("3XL01"+x for x in ("L9","S0","S2","S4","S6"))


def position(z,t,j,k,params):
    a,b,c,omit=prev.position(z,t,j,k,(*params[:6],*params[8:]))
    if z and t%8==params[7]:b=min(5,b+1)
    return a,b,c,omit


def code_for(tag):
    assert tag in cases
    code=prev.code_for(tag[:5])
    return (*code[:20],tag[5],int(tag[6]),*code[20:])


def allowed(n,a,code,v,c):
    if n==240:return a%24 in (0,6,12)
    if n==336 and code[21]!=9:return a%12==4 and a%16==2*code[21]
    if n==1008 and code[20]=="L":return a%6==3
    return prev.allowed(n,a,code,v,c)


def weighted_pure(m,width=28):
    w=min(width,256//gcd(256,m))
    h=243//gcd(243,m)
    num=w*min(27,h)
    if m%8:num+=Q(3*min(54,h),2)
    return Q(num,lcm(m,P))


@cache
def histogram(I,J):
    assert I>=9 and J>=5
    h={}
    for a in range(2,I+1):
        width=2**(I-a-(a<I))
        for b in range(1,J+1):
            height=2*3**(J-b-1) if b<J else 1
            q=width*height
            used=q*wg.PROFILE[min(a,4),min(b,2)]
            assert 0<=used<=q and int(used)==used
            if used:h[a,b]=(int(used),q)
    assert sum(x for x,_ in h.values())==31*27*2**(I-8)*3**(J-5)
    return h


def install():
    wg.SHAPE=((31,)*27,5,"weighted3")
    wg.PROFILE=Counter({(2,1):Q(3,128),(2,2):Q(3,64),(3,2):Q(3,4),(4,2):1})
    wg.histogram=histogram
    wg.pure=weighted_pure
    prev.install()
    renew.shapes["L"]=(3,((31,)*27+(3,)*27,5))
    renew.restore(core.geometry,"L")
    saved=core.geometry
    @cache
    def geometry(z,l,u,c):
        shape,fees=saved(z,l,u,c)
        return shape,{**fees,576:0}
    core.geometry=geometry
    core.allowed=allowed
    prev.prev.prev.m.six.positions=position


def layers(d):
    s=max(0,200-d)
    return ((14,Q(s,1000-d)),(32,Q(max(0,400-d)-s,1000-d)))


@cache
def price5(req):
    w,fixed,(z,depths,job)=req
    original,caps,order,bands=job
    assert original==prev.shape(41) and depths==(1,) and not w and not fixed and z==5
    result=core.task(job).copy()
    d=caps[0]
    if d>=400:return result
    sub=tuple(sorted(order,key=lambda n:n%5==0))
    gross=core.task((original,caps,sub,bands))
    fees=prev.pure(41).copy()
    for h,loss in layers(d):
        if not loss:continue
        residual=core.task((prev.shape(h),caps,sub,bands))
        for n in result:
            if n%5:
                result[n]-=loss*max(0,gross[n]-residual[n]-1)
                assert result[n]>=0
        for n,v in prev.pure(41).items():
            fees[n]-=loss*(v-prev.pure(h)[n])
            assert fees[n]>=0
    return result|fees|{576:0}


@cache
def price(req,side=None):
    w,fixed,(z,depths,job)=req
    if z==5:return price5(req)
    if z!=3:return prev.prev.price(req)
    shape,caps,order,bands=job
    assert not w and not fixed
    assert side in ("S","L")
    full=core.task(job)
    if side=="S":
        assert core.mixed[1008]==(4,2,0,1,0)
        try:
            core.mixed[1008]=(5,2,0,1,0)
            short=core.task(job)
        finally:
            core.mixed[1008]=(4,2,0,1,0)
        return {n:(full[n]+short[n]+1)//2 for n in full}
    return full


def correction(cert,side):
    X=Counter()
    for key,v in cert:
        if key[0]!='p':continue
        _,z,l,u,d,e,f,order=key
        if z==5 and d<400:
            assert (l,u)==(1,0)
            F=core.refined_profile(prev.shape(41))
            terms=[(loss,core.refined_profile(prev.shape(h))) for h,loss in layers(d) if loss]
            axis=0
        elif z==3 and side=="L" and 7*e<1000:
            assert l==1 and u in (0,3)
            F=core.refined_profile(core.geometry(z,l,u,cut)[0])
            if u==0:G=core.refined_profile(((16,)*27+(3,)*27,5))
            else:
                G=core.refined_profile(((13,)*27,5)).copy()
                G[2,1]+=Q(3,128)
                G[2,2]+=Q(3,64)
            terms=[(Q(1000-7*e,7*(1000-e)),G)]
            axis=1
        else:continue
        gamma=[Q(1000,1000-q) for q in (d,e,f)]
        alpha=1-gamma[axis]/core.P[axis]
        assert 0<sum(loss for loss,_ in terms)<=alpha
        for loss,G in terms:
            for i in core.cells:
                if i[2+axis]:continue
                r=prod(y if bit else (p-y)/(p-1)
                       for p,y,bit in zip(core.P,gamma,i[2:]))
                X[core.group(z,i)]+=v*core.mass(i)*r*(F[i[:2]]-G[i[:2]])*loss/alpha
    return X


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:yield k,data[k]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r,tag[5]) for r in set(req)}
    adjustment=correction(cert,tag[5])
    original=core.high_total
    def adjusted(X,*args):
        X.subtract(adjustment)
        return original(X,*args)
    try:
        core.high_total=adjusted
        n,val=core.check(code,cut,None,cert,bounds,jobs)
    finally:
        core.high_total=original
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)

        assert result[-1]>0
