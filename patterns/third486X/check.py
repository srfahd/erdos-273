"""Locate 486 using two nested individual lengths in transformed region 5."""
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
from place180X import check as prev
core,cut,t,source=prev.core,prev.cut,prev.t,prev.source
request,position,cell=prev.request,prev.position,prev.cell
cases=tuple(k+h for k,h in product(("0XL0","0XL2","3XL0"),"01"))


def code_for(tag):
    assert tag in cases
    code=prev.prev.m.m.code_for(tag[:4])
    slot="I" if tag=="3XL01" else "U"
    return (*code[:14],9,9,int(tag[4]),0,"A",slot,*code[14:])


def allowed(n,a,code,v,c):
    if n==352 and code[19]=="U":
        return a%8==2*int(code[-2][0])
    return prev.allowed(n,a,code,v,c)


def install():
    prev.install()
    core.allowed=allowed


def shape(h):
    return ((47,)*h,5)


@cache
def pure(h):
    return {m:core.up(Q(min(47,256//gcd(256,m))*min(h,243//gcd(243,m)),
                        lcm(256*243,m)))
            for m in core.geometry(5,1,0,cut)[1]}


def layers(d):
    # Return the two complementary heights and singleton loss increments.
    s=max(0,200-d)
    return ((15,Q(s,1000-d)),(32,Q(max(0,400-d)-s,1000-d)))


@cache
def price(req):
    w,fixed,(z,depths,job)=req
    if z!=5:return prev.price(req)
    original,caps,order,bands=job
    assert original==shape(41) and depths==(1,) and not w and not fixed
    assert core.mixed[270]==(1,3,1,0,0) and core.mixed[180]==(2,2,1,0,0)
    full=core.task(job)
    try:
        core.mixed[180]=(2,3,1,0,0)
        short=core.task(job)
    finally:
        core.mixed[180]=(2,2,1,0,0)
    result={n:(17*full[n]+short[n]+17)//18 for n in full}
    d=caps[0]
    if d>=400:return result
    # Put the sublist with no factor of 5 first, in its inherited order.
    sub=tuple(sorted(order,key=lambda n:n%5==0))
    gross=core.task((original,caps,sub,bands))
    fees=pure(41).copy()
    assert fees==core.geometry(5,1,0,cut)[1]
    for h,loss in layers(d):
        if not loss:continue
        residual=core.task((shape(h),caps,sub,bands))
        for n in result:
            if n%5:
                result[n]-=loss*max(0,gross[n]-residual[n]-1)
                assert result[n]>=0
        for n,v in pure(41).items():
            fees[n]-=loss*(v-pure(h)[n])
            assert fees[n]>=0
    return result|fees


def correction(cert):
    # Subtract at rank zero of 5 before applying the common elimination.
    X=Counter()
    for key,v in cert:
        if key[0]!='p' or key[1]!=5:continue
        _,z,l,u,d,e,f,order=key
        assert (l,u)==(1,0)
        if d>=400:continue
        F=core.refined_profile(shape(41))
        gamma=[Q(1000,1000-q) for q in (d,e,f)]
        alpha=1-gamma[0]/5
        assert 0<sum(loss for _,loss in layers(d))<=alpha
        for h,loss in layers(d):
            if not loss:continue
            G=core.refined_profile(shape(h))
            for i in core.cells:
                if i[2]:continue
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
    jobs={r:price(r) for r in set(req)}
    adjustment=correction(cert)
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
