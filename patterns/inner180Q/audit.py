"""Audit all ternary placements, addresses, physical counts and coefficients."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from octQ0 import audit as octets
from small280V import audit as counts280
from even112DV import audit as previous
from quarterDistinctV import audit as quarter
stats=Counter()


def placements():
    seen=set()
    for prefix in check.raw:
        special=prefix in ('3BL01011','3BL01311','3CL01011','3CL02021','3DL01011','3FL01011')
        for s,t,j in product(range(3,16,4),range(8),range(3)):
            # Swap eighths and sixteenths inside the quarter of 88.
            # Then normalize fifth eighth 5 to 1 if it holds 400.
            def perm(a):
                if a%4==3:a=a^(s^3)
                if a%4==1 and t==5:a=a^4
                return a
            assert {perm(a) for a in range(16)}==set(range(16))
            assert perm(0)==0 and perm(s)==3
            assert all(perm(a)%4==a%4 and perm(a)%8==perm(a+8)%8 for a in range(8))
            if not special:code='R'
            elif not t%2:code='H'
            else:code=str(perm(t)%8)
            seen.add(prefix+code+str(j))
            stats['placements']+=1
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    c+=int(x%32==6)
    if z:
        if x%4==2 and x%9==1+3*int(tag[-1]) and a!=648:a+=200
        if tag[8].isdigit() and x%16==2*int(tag[8]):a+=40
        assert a<=688
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True)
    return a,b,c,s,omit


@cache
def coefficients(z,caps,a,b,c,p,rectangle):
    d,e,f=caps
    v,x,y=(Q(1000,prime*(1000-cap)) for prime,cap in zip((5,7,11),caps))
    assert 0<max(v,x,y)<1 and a<=688
    U=min(Q(1),Q(1000-a,1000-d))
    assert U>=v and (not z or 2*x<=1)
    def seven(i):return min(Q(1),x*(7-b-i))
    def eleven(i):return min(Q(1),y*(11-c-i))
    V,W=seven(0),eleven(0)
    common=min(1+z,6-b)
    assert b+common<=6 and c+z<=10
    changes=[V-seven(common)]+[V-seven(1)]*min(p,6-b-common)
    D=sum(changes)
    F=W-eleven(z)
    lengths=[max(v/5,min(v,Q(a+200+160*j-d,1000-d))) for j in range(len(changes))]
    assert lengths==sorted(lengths) and V-D>=x and W-F>=y
    assert D<=V-seven(common+len(changes)-1)
    k0=kE=kL=cross=Q()
    if rectangle:
        assert z==1
        def penalty(i,j):
            missing7=max(0,Q(7*e,1000)-b-i)
            missing11=max(0,Q(11*f,1000)-c-j)
            return x*y*max(0,1-missing7-missing11)
        k0=penalty(0,0)
        kL=penalty(0,1)-k0
        remaining=(V-D)*(W-F)-k0-kL
        cross=min(D*F,remaining)
        kE=min(penalty(common,0)-k0,remaining-cross)
        assert min(k0,kL,cross,kE)>=0 and kE+cross<=remaining
        assert k0+kL+kE<=penalty(common,1)
    def nested(X,Y,Z):
        # The shorter events are placed inside the longer ones.
        value=(X-v)*Y*Z
        wall=v
        for width,dec in reversed(list(zip(lengths,changes))):
            value+=(wall-width)*Y*(Z-F)
            Y-=dec
            wall=width
        value+=wall*Y*(Z-F)
        loss=k0*X+kE*lengths[0]+kL*v
        if D:loss+=sum(width*dec*cross/D for width,dec in zip(lengths,changes))
        return max(Q(),value-loss)
    def high(i,j,k):
        X,Y,Z=U-v,V-x,W-y
        if not (i or j or k):
            return nested(X,Y,Z)/((1-v)*(1-x)*(1-y))
        if not (j or k):
            return max(Q(),Y*Z-k0)/((1-x)*(1-y))
        A,B,C=(1 if i else X),(1 if j else Y),(1 if k else Z)
        if not (i or j):
            A=A*B-sum(w*h for w,h in zip(lengths,changes))
            B=1
        if not (i or k):
            A=A*C-v*F
            C=1
        return max(Q(),A*B*C)/(1 if i else 1-v)/(1 if j else 1-x)/(1 if k else 1-y)
    return 1-U,tuple(high(*t) for t in octets.bits),nested(U,V,W)

@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    if not z:return previous.direct(z,caps,(a,b,c,s,omit,False))
    assert not omit and not s
    H,T,P=coefficients(1,caps,a,b,c,0,True)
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
        assert tag[4]==tag[6] and tag[5] in "03"
    return cells


def run():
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
                ok=check.m.allowed(n,x,code,None,check.cut)
                if n in (198,378):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==462:ok=x%6==4
                if n==280:ok=x%4==0
                if n==336:ok=x%12==4
                if n==180:ok=x%6==4 and x%4==2
                if n==352:ok=x%16==6
                if n==400:ok=x%2==0
                if n==400 and tag[8]!='R':
                    ok=x%4==0 if tag[8]=='H' else x%16==2*int(tag[8])
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        stats['fees']+=intervals.audit(keys,code,check.allowed,check.position,omit=(352,))
        expected.append((tag,len(keys)))
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    stats['rates']=intervals.direct.cache_info().misses*len(intervals.check.types)
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(len(terms)==3 and sum(map(int,terms))==int(v)>0 for k,n,*terms,v in rows)
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
