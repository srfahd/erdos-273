"""Two ternary unions and nested increments for a small 240 and 270 by 30."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
from collections import Counter
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from zone240X import check as m
from end0BCDV import check as prior
core,t,cut,six=m.core,m.t,m.cut,m.six
price,request,cell=prior.price,prior.request,prior.cell
labels=490,660,990,1050,1470,4950
assert [core.mixed[n] for n in labels]==[
    (1,0,1,2,0),(2,1,1,0,1),(1,2,1,0,1),
    (1,1,2,1,0),(1,1,1,2,0),(1,2,2,0,1)]


def cases_for(prefix):
    for h in '01':
        for y,e in ('00','10','01','11','12'):
            for j in '012':
                for state in ('NS' if prefix[0]=='3' and y+j+e+h=='1011' else 'R'):
                    yield prefix+y+j+e+h+state


cases=tuple(tag for prefix in m.m.first if prefix[1] in 'DF' for tag in cases_for(prefix))
assert len(cases)==len(set(cases))==242


def code_for(tag):
    assert tag in cases
    old=m.m.m.code_for(tag[:4]+'R')
    return (*old[:14],*map(int,tag[4:8]),tag[8],*old[15:])


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prior.position(z,t,j,k,(*params[:4],*params[5:]))
    if params[4]=='S' and t==3:c+=1
    assert b<=5 and c<=6
    return a,b,c,s,omit,large


def allowed(n,a,code,u,c):
    if n==240:return a%6==5
    if n==400:return a%2==0
    if n==396:return a%12==4+6*code[17]
    if n==352:
        if code[18]=='N':return a%8!=6
        if code[18]=='S':return a%16==6
    return m.allowed(n,a,(*code[:14],'B',*code[19:]),u,c)


def install():
    prior.install()
    six.positions=position
    core.allowed=allowed


def source(tag):
    return tag[0]+tag[3]+tag[7:]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(data)==10 and set(data)=={source(k) for k in cases}
    for tag in cases:yield tag,data[source(tag)]


@cache
def rates(a,b,c,d,e,f):
    v=Q(200,1000-d)
    W=Q(200-min(160,max(0,d-a)),1000-d)
    assert v/5<=W<=v<=min(Q(1),Q(1000-a,1000-d))
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    p=C(0)*(W*(B(2+Q(1,7))-B(2))+(v-W)*(B(Q(1,7))-B(0)))
    q=B(0)*v*(C(2)-C(1))
    return p,q,q,C(0)*v/5*(B(3)-B(2)),p,q/5


def fees(keys,code):
    charges=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,omit,large=position(1,i,j,0,code[14:])
                assert not omit and large and not s
                for n,value in zip(labels,rates(a+8,b,c,d,e,f)):
                    slot=i%2 if n==660 else j%3 if n%9==0 else 0
                    charges[n,slot]+=w*value
    def cost(n,r):
        if (r-4)%gcd(6,n):return Q()
        if n%9==0:return min(charges[n,j] for j in range(3))
        return charges[n,r//2%2 if n==660 else 0]
    return {n:{r:cost(n,r)*Q(1,864) for r in range(gcd(n,144))
               if allowed(n,r,code,None,cut)} for n in labels}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    charges=fees(keys,code)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in labels:
            original={r:Q(prices[n][r],core.S) for r in charges[n]}
            best=max(original.values())
            other=max([Q()]+[value-charges[n][r] for r,value in original.items()])
            assert best>=other
            gains.append((best-other)*10**15//w)
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(gains)==len(labels)
    return n,val,credit,*gains,val+credit+sum(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit",*labels,"margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
