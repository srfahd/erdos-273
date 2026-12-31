"""Nested comparison intervals for the remaining quarter 3 with 270 by 30."""
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
from functools import cache
from collections import Counter
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restore112DV import check as m
core,t,cut=m.core,m.t,m.cut
request,price=m.m.request,m.m.price
cases=tuple('3DL9'+h+j for h in '012' for j in '012')
labels=490,990,1050,1470,4950
assert [core.mixed[n] for n in labels]==[
    (1,0,1,2,0),(1,2,1,0,1),(1,1,2,1,0),(1,1,1,2,0),(1,2,2,0,1)]


def code_for(tag):
    assert tag in cases
    a=m.m.code_for(tag[:4])
    return (*a[:14],int(tag[4]),int(tag[5]),*a[14:])


def position(z,t,j,k,params):
    h,u=params[:2]
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[2:])
    if z:
        b+=(j==u)+(t%8==0)
        c+=j%3==h
    assert b<=5 and c<=4
    return a,b,c,s,omit,large


def allowed(n,r,code,u,c):
    if n==336:return r%6==4 and r%16==0
    if n in (432,576,1152):return r%6 in (3,5)
    return m.allowed(n,r,(*code[:14],*code[16:]),u,c)


def cell(z,caps,a,b,c,s,omit,large):
    if not z:return m.cell(z,caps,a,b,c,s,omit,large)
    assert large and not s and not omit and b<=5 and c<=4
    return m.mark.cell(1,caps,a+8,b,c,s,omit,0,(0,None),shorten=False,rectangle=True)


def install():
    old=m.install()
    m.restore(old,'S')
    m.six.positions=position
    m.six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:cert=json.load(stream)
    for tag in cases:yield tag,cert


@cache
def rates(a,b,c,d,e,f):
    v=Q(200,1000-d)
    U=Q(1000-max(d,a),1000-d)
    W=Q(200-min(160,max(0,d-a)),1000-d)
    assert v/5<=W<=v<=U
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    V,L=B(0),C(0)
    base=L*(U*V+W*(B(2)-V))+V*v*(C(1)-L)
    extra7=L*(W*(B(2+Q(1,7))-B(2))+(v-W)*(B(Q(1,7))-V))
    extra11=V*v*(C(2)-C(1))
    return base,(extra7,extra11,L*v/5*(B(3)-B(2)),extra7,extra11/5)


def reductions(keys,code):
    fees=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,omit,large=position(1,i,j,0,code[14:])
                fixed,extra=rates(a+8,b,c,d,e,f)
                fees[0]+=w*fixed
                for n,x in zip(labels,extra):
                    fees[n,j%3 if n%9==0 else 0]+=w*x
    def cost(n,r):
        if (r-4)%gcd(6,n):return Q()
        if n%9==0:return min(fees[n,j] for j in range(3))
        return fees[n,0]
    return fees[0]/864,{n:{r:cost(n,r)*Q(1,864) for r in range(gcd(n,144))
                           if allowed(n,r,code,None,cut)} for n in labels}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    credit=sum(w*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),w in keys)
    constant,fees=reductions(keys,code)
    result=[]
    def report(prices,w,g):
        assert w==sum(v for k,v in keys)
        result.extend((len(keys),(g+credit)*10**15//w,constant*10**15//w))
        for n in labels:
            original={r:Q(prices[n][r],core.S) for r in fees[n]}
            new=max([Q()]+[original[r]-fees[n][r] for r in original])
            gain=max(original.values())-new
            assert gain>=0
            result.append(gain*10**15//w)
        result.append(sum(result[1:]))
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return result


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print('case tests base intersection',*labels,'margin')
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
