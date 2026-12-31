"""Reconstruct the physical cells, ternary permutations and discounts."""
from collections import Counter
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
from restore112DV import audit as previous
from thirdX.audit import coefficients
from fractions import Fraction as Q
m=check.m.m
core=check.core
bits=previous.bits


def placements():
    seen=set()
    count=0
    for d,h,y,j,e in product(sorted({k[1] for k in check.cases}),range(2),range(3),range(9),range(3)):
        for swap in (False,True):
            perm=[x%3 if not swap else (-x)%3 for x in range(9)]
            perm=[p+3*(x//3) for x,p in enumerate(perm)]
            triplet=perm[y],perm[j],perm[e]
            Y,J,E=triplet
            if (E,Y) in ((0,0),(1,0),(0,1),(1,1),(1,2)):break
        else:raise AssertionError
        assert perm[0]==0 and sorted(perm)==list(range(9))
        # Move the ninth of 378 to the first ninth of its third.
        final=[p-3*(J//3) if p%3==J%3 else p for p in perm]
        final=[p%9 for p in final]
        assert final[j]<3 and sorted(final)==list(range(9))
        assert all(final[x]%3==perm[x]%3 for x in range(9))
        seen.add(f'0{d}L9{Y}{final[j]}{E}{h}')
        count+=1
    assert seen==set(check.cases)
    return count


def saving(caps,a,b,c):
    d,e,f=caps
    U=min(Q(1),Q(1000-a,1000-d))
    V=Q(200,1000-d)
    W=max(V/5,min(V,Q(200+a-d,1000-d)))
    assert 0<W<=V<=U
    def loss(i,j):
        return Q(max(0,1000*i-7*e),7*(1000-e))*Q(max(0,1000*j-11*f),11*(1000-f))
    joint=W*loss(b+2,c+1)+(V-W)*loss(b,c+1)+(U-V)*loss(b,c)
    cross=W*(loss(b+2,c+1)-loss(b+2,c)-loss(b,c+1)+loss(b,c))
    assert 0<=cross<=joint
    return joint-cross


def run():
    print('placements',placements())
    check.install()
    expected=[]
    events=Counter()
    addresses=0
    for tag,cert in check.weights():
        code=check.code_for(tag)
        base=m.m.code_for(tag[:4])
        y,u,e,h=map(int,tag[-4:])
        for n in set(core.mixed)|set(core.domain(m.cut)[0][1]):
            g=gcd(144,n)
            for x in range(g):
                ok=m.allowed(n,x,base,None,m.cut)
                if n in (432,576,1152):ok=ok and x%2==1
                if n==396:ok=ok and x%6==4 and x%4==2*h
                assert check.allowed(n,x,code,None,m.cut)==ok
                addresses+=1
        tests=[k for k,v in cert if k[0]=='p']
        expected.append((tag,len(tests)))
        for key in tests:
            _,z,l,r,d,q,f,order=key
            if z>=3:continue
            if z:
                lo,hi=check.t.envelope(z,l,r,(d,q,f),code)[0]
                assert lo==hi
            for x in range(4*z,864,6):
                if x%2**l!=2*r:continue
                t,j=x//2%16,x%27//3
                a,b,c,s,omit,stage=previous.first.counts(z,t,j,tag[:4])
                assert not stage
                b+=int(x%6==4 and x%27==1+3*u)
                c+=int(x%6==4 and x%9==1+3*y)
                c+=int(x%6==4 and x%9==1+3*e and x%4==2*h)
                assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True)
                events[z,(d,q,f),(a,b,c,s,omit,stage)]+=1
    for z,caps,entry in events:
        a,b,c,s,omit,stage=entry
        result=check.cell(z,caps,a-8,b,c,s,omit,True)
        if z:
            assert b<=4 and c<=5 and not s and not omit
            assert result[:3]==coefficients(1,caps,a,b,c,0,True)
            assert result[3]==saving(caps,a,b,c)
        else:
            H,W,p,credit=previous.first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in bits),p,credit)
    print('cases',len(expected),'tests',sum(n for _,n in expected))
    print('addresses',addresses,'cells',sum(events.values()),'unique',len(events))
    for mode in ('fast','signed'):
        rows=[s.split() for s in (check.here/(mode+'.txt')).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows)
        print(mode,min((int(v),k) for k,n,b,c,v in rows))
    print('PASS')


if __name__=='__main__':run()
