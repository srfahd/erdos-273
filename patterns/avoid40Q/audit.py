"""Independent address, ninth and physical checks."""
from collections import Counter
from itertools import product,permutations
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


def run():
    assert {r for r in range(24) if r%6==0 and r%8==2}=={18}
    assert set(check.tags)=={"0"+d+"L"+i for d,i in product("BCDF","02")}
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
        assert first.directions(code)==sum(gcd(n,144) for n in labels)
        for n in labels:
            for x in range(gcd(n,144)):
                yes=check.m.m.allowed(n,x,code,None,check.cut)
                if n==240:yes&=x%6==0 and x%8==2
                if n==352:yes&=x%8==0
                if n==400:yes&=x%2==0
                if n==198:yes&=x%6==5
                if n==396:yes&=x%6==5
                if n in (378,462):yes&=x%6==4
                if n==280:yes&=x%4==0
                if n==336:yes&=x%4==0 and x%6==4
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
            assert result==(H,tuple(W[k] for k in check.m.m.six.bits3),p,credit)
    print("cases",len(check.tags),"tests",tests,"projections",projections,"cells",cells,"coefficient checks",len(events))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(tag,int(n)) for tag,n,*_ in rows]
        assert all(int(x)+int(y)==int(r)>0 for tag,n,x,y,r in rows)
        print(mode,min((int(r),tag) for tag,n,x,y,r in rows))
    print("PASS")


if __name__=="__main__":run()
