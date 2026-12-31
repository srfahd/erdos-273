"""Five placements when 378 is outside the progression of 42."""
from functools import cache
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourOddDV import check as m
from end0BCDV import check as rect
core,t,cut,six,Q=m.core,m.t,m.cut,m.six,m.Q
request,price=m.request,m.price
targets={'A':(280,336,396,462),'P':(280,336),'Q':(396,462),'T':(400,)}


def trials(prefix):
    base=m.source(prefix)
    if base in ('0BL0','0BL2'):return ('P0','P1','P2','Q','T')
    if base=='0DL2':return ('P9','Q','T')
    return ('A','T')


cases=tuple(tag+s for tag in m.tags for s in trials(tag))


def code_for(tag):
    assert tag in cases
    a=m.code_for(tag[:4])
    return (*a[:14],tag[4],int(tag[5]) if len(tag)==6 else 9,*a[14:])


def violation(n,r):
    if n==400:return r%2==1
    return m.violation(n,r)


def allowed(n,a,code,u,c):
    if n==198:return a%6==4
    if n==378:return a%6!=4
    if code[14]=='T' and n in targets['A']:return not violation(n,a)
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[2:])
    c+=int(z==1 and j%3==params[1])
    return a,b,c,s,omit,large,params[0]


@cache
def cell(z,caps,a,b,c,s,omit,large,stage):
    if stage=='T':return rect.cell(z,caps,a,b,c,s,omit,large)
    H,high,pure,credit=m.mark.cell(z,caps,a,b,c,s,omit,large,"B",648)
    if not z:return H,high,pure,credit
    assert large and not credit and b<=4 and c<=4 and a+8<=648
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
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def source(tag):
    return m.source(tag[:5])


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for tag in cases:yield tag,data[source(tag)]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    total=sum(v for _,v in tests)
    gains=[]
    def report(prices,w,g):
        assert total==w
        for n in targets[tag[4]]:
            f=prices[n]
            R=[r for r in range(gcd(n,144)) if allowed(n,r,code,None,cut)]
            assert min(f[r] for r in R)>=0
            gain=max(f[r] for r in R)-max(f[r] for r in R if violation(n,r))
            gains.append(gain*10**15//(w*core.S))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)*10**15//total
    assert n==len(tests) and credit>=0 and len(gains)==len(targets[tag[4]])
    return n,val,credit,*gains,val+credit+min(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit gains[280,336,396,462,400 by stage] margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
