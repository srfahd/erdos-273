"""Simultaneous requirements on four moduli outside one placement of 198."""
from functools import cache
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as m
from exterior60V import check as mark
core,t,cut,six,Q=m.core,m.t,m.cut,m.six,m.Q
request,price,code_for=m.request,m.price,m.code_for
tags=tuple(q+d+"L"+i for q,i in ("00","02","10","30") for d in "BCDF")
targets=(280,336,378,462)


def allowed(n,a,code,v,c):
    if n==198:return a%6!=4
    if n==330:return a%6==4
    if n in (240,280):return a%2==0
    if n==420:return a%12 in (0,4,10)
    return m.allowed(n,a,code,v,c)


def violation(n,a):
    if n==280:return a%4!=0
    if n==336:return a%12!=4
    return a%6!=4


@cache
def cell(z,caps,a,b,c,s,omit,large):
    H,high,pure,credit=mark.cell(z,caps,a,b,c,s,omit,large,"B",648)
    if not z:return H,high,pure,credit
    assert large and not credit and b<=4 and c<=3 and a+8<=648
    d,e,f=caps
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    W=Q(200-min(160,max(0,d-a-8)),1000-d)
    v=Q(200,1000-d)
    assert 0<W<=v<=1-H
    saving=C(0)*((1-H)*B(0)+W*(B(2)-B(0)))+B(0)*v*(C(1)-C(0))
    return H,high,pure,saving


def install():
    m.install()
    six.cell=cell
    core.allowed=allowed


def source(tag):
    return tag.replace("C","B").replace("F","D")


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in tags}
    for tag in tags:yield tag,data[source(tag)]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    requests={request(k,code,cut) for k,v in tests}
    jobs={r:price(r) for r in requests}
    total=sum(v for k,v in tests)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in targets:
            f=prices[n]
            R=[r for r in range(gcd(n,144)) if allowed(n,r,code,None,cut)]
            assert min(f[r] for r in R)>=0
            gain=max(f[r] for r in R)-max(f[r] for r in R if violation(n,r))
            gains.append(gain*10**15//(w*core.S))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)*10**15//total
    assert n==len(tests) and credit>=0 and len(gains)==len(targets)
    return n,val,credit,*gains,val+credit+min(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit 280 336 378 462 margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
