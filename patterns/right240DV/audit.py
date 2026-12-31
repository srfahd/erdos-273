"""Verify the address transport, mixed supports and marked coefficients."""
from collections import Counter
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from fourOddDV.audit import saving
from small280V import audit as first
from thirdX.audit import coefficients
from quarterDistinctV import audit as geometry
from octQ0 import audit as octets


def orbits():
    frequencies=Counter()
    for prefix in check.m.tags:
        if prefix[0]!='0':continue
        w=int(prefix[3])
        for e,s,i,j in product(range(8),range(0,16,4),range(0,8,2),range(0,9,3)):
            # Apply exchanges simultaneously to all binary descendants.
            flip={e%4} if e>=4 and e%4!=w else set()
            if e%4==1 and w==2 and s%8==4:flip.add(0)
            def perm(t):
                x=t^(4 if t%4 in flip else 0)
                return x^(8 if e%4==1 and s>=8 and t%8==s%8 else 0)
            pts=list(map(perm,range(16)))
            assert len(set(pts))==16
            assert perm(w)%8==w
            assert all((perm(t)-t)%4==0 for t in range(16))
            assert all(((a-b)%d==0)==((perm(a)-perm(b))%d==0)
                       for a,b,d in product(range(16),range(16),(8,16)))
            E=perm(e)%8
            if E!=1:
                key=prefix+str(E)+'999'
            else:
                u=3*bool(j and prefix[1]=='B')
                # A permutation within third 0, fixing ninth 0 in B.
                swap={j:u,u:j}
                p=[swap.get(x,x) for x in range(9)]
                assert p[j]==u and len(set(p))==9
                assert all((k-p[k])%3==0 for k in range(9))
                assert prefix[1] not in 'BC' or p[int(prefix[1]=='C')]==int(prefix[1]=='C')
                key=prefix+str(E)+str(perm(s))+str(perm(i)%8 if w==2 else 9)+str(u)
            frequencies[key]+=1
    assert set(frequencies)==set(check.tags)
    print("raw positions",sum(frequencies.values()),"cases",len(frequencies))


def run():
    orbits()
    check.install()
    octets.geometry=geometry.geometry
    octets.check=check.t
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert len(labels)==544
    projections=cells=tests=0
    events=Counter()
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        E,S,I,J=map(int,tag[4:])
        assert first.directions(code)==sum(gcd(n,144) for n in labels)
        for n in labels:
            for x in range(gcd(n,144)):
                yes=check.m.allowed(n,x,code,None,check.cut)
                if n in (198,396):yes&=x%6==5
                if n in (378,462):yes&=x%6==4
                if n==280:yes&=x%4==0
                if n==336:yes&=x%6==4 and (x%4==0 if I==9 else x%16==2*I)
                if n==352:yes&=x%8==0 if S==9 else x%16==2*S
                if n==400:yes&=x%2==0
                if n==240:yes&=x%6==4 and x%16==2*E
                assert check.allowed(n,x,code,None,check.cut)==yes
                projections+=1
        start=tests
        for key,w in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            tests+=1
            if z>=3:continue
            for t,j in product(range(u,16,2**(l-1)),range(9)):
                a,b,c,s,omit=first.counts(z,t,j,tag[:4])
                def meets(n,x0,y0):
                    return (2*t-x0)%gcd(32,n)==0 and (3*j+z-y0)%gcd(27,n)==0
                if meets(240,2*E,1):
                    if a==648:assert E==1 and tag[1] in 'BC'
                    else:a+=200
                if I!=9:b+=meets(336,2*I,1)
                if J!=9:b+=meets(378,0,1+3*J)
                if S!=9:c+=meets(352,2*S,0)
                assert not z or a<=648
                assert b<=6 and c<=4
                if b==6:assert J!=9 and meets(378,0,1+3*J)
                b=min(b,5)
                assert z==meets(330,0,1)==meets(462,0,1)
                assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True)
                events[z,(d,e,f),(a,b,c,s,omit)]+=1
                cells+=1
        expected.append((tag,tests-start))
    for z,caps,entry in events:
        a,b,c,s,omit=entry
        result=check.cell(z,caps,a-8,b,c,s,omit,True)
        if z:
            assert result[:3]==coefficients(z,caps,a,b,c,0,True)
            assert result[3]==saving(caps,a,b,c)
        else:
            H,W,p,credit=first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in check.m.six.bits3),p,credit)
    print("tests",tests,"projections",projections,"cells",cells,"coefficient checks",len(events))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(tag,int(n)) for tag,n,*_ in rows]
        assert all(int(x)+int(y)==int(r)>0 for tag,n,x,y,r in rows)
        print(mode,min((int(r),tag) for tag,n,x,y,r in rows))
    print("PASS")


if __name__=="__main__":run()
