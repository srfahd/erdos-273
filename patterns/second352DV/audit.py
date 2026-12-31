"""Audit all ternary placements, addresses, physical counts and coefficients."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import gcd
from itertools import permutations
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from thirdX import audit as right
from octQ0 import audit as octets
from small280V import audit as counts280
from even112DV import audit as previous
from all296DV import intervals
from quarterDistinctV import audit as quarter
stats=Counter()


def placements():
    assert set(check.raw)=={k for k in check.m.cases if k[0]+k[3]=='02' and k[4]==k[6] and int(k[5])%3==0}
    seen=set()
    for tag in check.raw:
        for i,j in product(range(0,8,2),range(8)):
            if not int(tag[7]):
                if i==6:
                    suffix="63" if j%4==3 else "6N"
                else:
                    suffix="29" if i==2 else "09"
            elif not j%2:
                suffix="9"+str(0 if j==4 else j)
            elif i==2:
                suffix="29"
            else:
                suffix=str(0 if i==4 else i)+str(j%4)
            r,f=suffix
            swaps=set()
            if r!="9" and int(r)!=i:swaps.add(i%4)
            if f not in ("9","N") and int(f)!=j:swaps.add(j%4)
            def perm(t):
                return t^4 if t%4 in swaps else t
            assert perm(2)==2 and {perm(t) for t in range(8)}==set(range(8))
            assert all(t%4==perm(t)%4 for t in range(8))
            assert r=="9" or perm(i)==int(r)
            assert f=="9" or (f=="N" and perm(j)%4!=3) or perm(j)==int(f)
            seen.add(tag+suffix)
            stats['placements']+=1
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    if tag[8]!="9" and x%6==4 and x%16==2*int(tag[8]):b+=int(b<5)
    if z and tag[9] not in ("9","N") and x%16==2*int(tag[9]):
        if a==648:assert t%4==1 and tag[1] in 'BC'
        else:a+=40
        assert a<=648
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True)
    return a,b,c,s,omit


@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    if not z:return previous.direct(z,caps,(a,b,c,s,omit,False))
    assert not omit and not s
    H,T,P=right.coefficients(1,caps,a,b,c,0,True)
    from fourOddDV.audit import saving
    credit=saving(caps,a,b,c)
    assert check.cell(z,caps,a-8,b,c,s,omit,True)==(H,T,P,credit)
    return H,dict(zip(octets.bits,T)),P,credit


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
    cells=octets.compare(z,l,u,caps,code)
    if z==1:
        lo,hi=check.t.envelope(z,l,u,caps,code)[0]
        assert all(0<=a<=b<=1 for a,b in zip(lo,hi))
        if tag[1] in "DF":assert lo==hi
    return cells


def run():
    intervals.verify_types()
    placements()
    check.install()
    octets.check=check.t
    octets.geometry=quarter.geometry
    octets.direct=direct
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=check.m.m.allowed(n,x,code,None,check.cut)
                if n in (198,378):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==462:ok=x%6==4
                if n==336:ok=x%6==4 and x%4==0 and (tag[8]=="9" or x%16==2*int(tag[8]))
                if n==352:ok=x%8!=0
                if n==400:
                    ok=x%2==0
                    if tag[9]=='N':ok=ok and x%8!=6
                    elif tag[9]!='9':ok=x%16==2*int(tag[9])
                if n==280:ok=x%4==0
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        expected.append((tag,len(keys)))
        stats['charges']+=intervals.audit(keys,code,check.allowed,check.position,(336,) if tag[8]!="9" else ())
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
    print("increments",intervals.direct.cache_info().misses*len(check.types))
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        for k,n,b,c,t,g,v in rows:
            assert 0<=int(t)<=296-int(k[8]!="9") and int(g)>=0 and int(b)+int(c)+int(g)==int(v)>0
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
