"""Five additional mixed intersection savings in the progression of 42."""
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
from functools import cache
from collections import Counter
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from mark400DKX import check as m
core,t,cut=m.core,m.t,m.cut
install,position,code_for=m.install,m.position,m.code_for
price,request,allowed,cell=m.price,m.request,m.allowed,m.cell
labels=(490,630,660,1050,1470)
assert [gcd(144,n) for n in labels]==[2,18,12,6,6]
assert [core.mixed[n] for n in labels]==[
    (1,0,1,2,0),(1,2,1,1,0),(2,1,1,0,1),(1,1,2,1,0),(1,1,1,2,0)]
assert all(n in m.support for n in labels)
cases=tuple("3XL017"+r+e for r in "246" for e in "15")


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"2","4"}
    for tag in cases:
        r,e=tag[-2:]
        def address(u):
            if r=="6" and u in (2,6):return 8-u
            if e=="5" and u in (1,5):return 6-u
            return u
        cert=[]
        for k,v in data["2" if r=="6" else r]:
            if k[0]=="p" and k[1] in (0,1) and k[2]==4:
                k=[*k[:3],address(k[3]),*k[4:]]
            if k[0]=="D" and k[1] in (0,1) and core.cells[k[3]][0]==4:
                k=[*k[:2],address(k[2]),*k[3:]]
            cert.append((k,v))
        yield tag,cert


@cache
def rates(a,b,c,d,e,f):
    assert a<=488 and b<=5 and c<=6
    v=Q(200,1000-d)
    W=Q(200-min(160,max(0,d-a)),1000-d)
    assert v/5<=W<=v
    B=Q(max(0,1000*b-7*e),7*(1000-e))
    C=Q(max(0,1000*c-11*f),11*(1000-f))
    X=C*Q(1000,7*(1000-e))*(7*e<=1000*(b+2))
    Y=B*Q(1000,11*(1000-f))*(11*f<=1000*(c+1))
    return W*X/7,W*X,v*Y,v*X/5,W*X/7


def rebates(keys,code):
    amounts=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,omit=position(1,i,j,0,code[14:])
                assert not omit
                x,y,h,p,q=rates(a+8,b,c,d,e,f)
                amounts[490,0]+=w*x
                amounts[630,j%3]+=w*y
                amounts[660,i%2]+=w*h
                amounts[1050,0]+=w*p
                amounts[1470,0]+=w*q
    def amount(n,r):
        if (r-4)%gcd(6,n):return Q()
        if n==630:return min(amounts[n,j] for j in range(3))
        return amounts[n,(r//2)%2 if n==660 else 0]
    return {n:{r:amount(n,r)*Q(1,864) for r in range(gcd(n,144))
               if allowed(n,r,code,None,cut)} for n in labels}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    credit=sum(w*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),w in keys)
    reductions=rebates(keys,code)
    result=[]
    def report(prices,w,g):
        assert w==sum(v for k,v in keys)
        base=(g+credit)*10**15//w
        result.extend((len(keys),base))
        for n in labels:
            amounts=reductions[n]
            original={r:Q(prices[n][r],core.S) for r in amounts}
            new=max([Q()]+[original[r]-amounts[r] for r in amounts])
            gain=max(original.values())-new
            assert gain>=0
            result.append(gain*10**15//w)
        result.append(sum(result[1:]))
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return result


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base",*labels,"margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
