"""Reconstruct the physical cells, the mixed saving and the three envelopes."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from types import SimpleNamespace
import sys
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
from markSmall60V import audit as basic
from batch420DV import audit as prior
from octQ0 import audit as octets
m=check.m
stats=Counter()


def addresses(code):
    q,i,r,h=code[14]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,6),100:(4,2),112:(16,0),250:(2,1),240:(2,0),
            280:(8,2*q),336:(16,2*i),420:(4,r%4),180:(4,0)}
    zones={n:0 for n in (30,60,150,180,270)}
    zones.update({n:4 for n in (42,66,126,198,210,330,336,378,462)})
    zones[420]=r%6
    support={}
    lines=(m.here/'support.txt').read_text().splitlines()
    for line in lines[3:-1]:
        n,d,*rest=map(int,line.split())
        assert 24%d==0 and n%d==0 and n not in support
        support[n]=d,set(rest)
    assert len(support)==39 and lines[-1]=='PASS'
    ns=set(m.core.mixed)|set(m.core.domain(m.cut)[0][1])
    for n in ns:
        g=gcd(n,144)
        v,j=binary.get(n,(1,0))
        d,S=support.get(n,(1,{0}))
        desired={x%g for x in range(j,144,v)
                 if (n not in zones or x%6==zones[n]) and x%d in S}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,m.cut)}
        stats['addresses']+=g


@cache
def counts(z,t,j,code):
    q,i,r,h=code[14]
    u,y=code[15:17]
    a,b,c,s,omit=basic.counts(z,t,j,'3FS0')
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    hit=lambda n,u:(v-u)%gcd(864,n)==0
    lift=lambda x,d,a,k:next(n for n in range(x,d*k,d) if n%k==a)
    a+=200*hit(180,lift(0,4,3*u,9))
    b+=hit(336,lift(2*i,16,1,3))
    if z:c+=hit(198,lift(0,2,1+3*y,9))
    p=int(hit(280,2*q))+hit(420,r)
    expected=(a,b,c,s,omit,False,p,int(hit(462,h)))
    assert check.position(z,t,j,0,code[14:])==expected
    return expected


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,large,p,rectangle=entry
    d,e,f=caps
    assert not large
    if omit:
        assert not z and not p
        H,widths,pure,credit=basic.direct(z,caps,entry[:5])
        assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
        return H,widths,pure,credit
    v=Q(200,1000-d)
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert not z or not credit
    if a==800:
        # Nominal length 800 gives selected mass at most v on axis 5.
        assert not z and s==40 and c==1 and b+1+p<=6 and v<1
        H=1-v
        def remaining(prime,n,cap):
            return 1-Q(max(0,1000*n-prime*cap),prime*(1000-cap))
        Y=remaining(7,b,e)
        Z=remaining(11,c,f)
        pure=v*remaining(7,b+1+p,e)*Z
        x=Q(1000,7*(1000-e))
        y=Q(1000,11*(1000-f))
        coeff=tuple((1 if j else (Y-x)/(1-x))*(1 if k else (Z-y)/(1-y)) if i else Q()
                    for i,j,k in octets.bits)
        stats['saturated profiles']+=1
    else:
        H,coeff,pure=prior.coefficients(z,caps,a,b,c,p,rectangle)
    if z:
        # Integrate the difference of the original and corrected pair
        # losses on the three subintervals of the comparison at 5.
        V=lambda k:max(Q(),Q(1000*k-7*e,7*(1000-e)))
        L=lambda k:max(Q(),Q(1000*k-11*f,11*(1000-f)))
        W=min(v,max(v/5,Q(200+a-d,1000-d)))
        def difference(b1,c1):
            return L(c)*V(b1)+V(b)*L(c1)-V(b)*L(c)
        assert 0<=W<=v<=1-H
        credit=(W*difference(b+2,c+1)+(v-W)*difference(b,c+1)
                +(1-H-v)*difference(b,c))
        assert credit>=0
        stats['positive intersection profiles']+=int(credit>0)
    assert check.cell(z,caps,*entry)==(H,coeff,pure,credit)
    return H,dict(zip(octets.bits,coeff)),pure,credit


def compare(key,code):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    if z!=1:
        octets.counts=lambda z,t,j,slot:counts(z,t,j,code)
        stats['cells']+=octets.compare(z,l,u,caps,code)
        if not z and l>=3 and u%4==1:
            w,fixed,(region,depths,job)=m.request(key,code,m.cut)
            assert w==80 and fixed==(10,30,40,60,100,150,270)
            assert not depths and order[-1]==70
            assert all(counts(z,t,j,code)[4] for t in range(u,16,2**(l-1)) for j in range(9))
            stats['clipped']+=1
        return
    original=[]
    for y in range(3):
        concrete=(*code[:16],y,*code[17:])
        octets.counts=lambda z,t,j,slot:counts(z,t,j,concrete)
        stats['cells']+=octets.compare(z,l,u,caps,concrete)
        original.append(check.original(z,l,u,caps,concrete))
    actual=check.envelope(z,l,u,caps,code)
    for k in original:
        assert k[0]==actual[0] and k[3]>=actual[3]
        assert all(k[r][x]<=actual[r][x] for r in (1,2) for x in k[r])
    assert min(k[3] for k in original)==actual[3]


def run():
    assert sys.argv[3:] in (['--signed'],['--fast'])
    _,cert=check.install()
    octets.geometry=basic.previous.geometry
    octets.check=SimpleNamespace(envelope=check.original)
    octets.direct=direct
    keys=[key for key,w in cert if key[0]=='p']
    cases=list(product((0,1),(0,2),(2,4,6),(0,4,10)))
    assert cases==list(check.cases())
    for args in cases:
        code=check.code_for(*args)
        addresses(code)
        for key in keys:compare(key,code)
    print('cases',len(cases),'tests',len(cases)*len(keys))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ('fast','signed'):
        data=(check.here/(mode+'.txt')).read_text().splitlines()[1:]
        rows=[tuple(map(int,line.split())) for line in data]
        assert [r[:4] for r in rows]==cases
        assert all(r[4]==len(keys) and sum(r[5:8])==r[8]>0 for r in rows)
        print(mode,min(r[-1] for r in rows))
    print('PASS')
if __name__=='__main__':run()
