"""Audit projected violations, physical counts and the intersection saving."""
from collections import Counter
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from restore112DV import audit as previous
from small280V import audit as first
from fourOddDV.audit import saving


def run():
    check.install()
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert len(labels)==544
    projections=cells=tests=0
    events=Counter()
    expected=[]
    for base in check.m.tags:
        trials={v for v in check.cases if v.startswith(base)}
        assert base+'T' in trials
        for third in range(3):
            used=[n for tag in trials if tag[4]!='P' or tag[5] in ('9',str(third))
                  for n in check.targets[tag[4]]]
            assert sorted(used)==[280,336,396,400,462]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        assert first.directions(code)==sum(gcd(n,144) for n in labels)
        for n in labels:
            g=gcd(n,144)
            for x in range(g):
                yes=check.m.m.allowed(n,x,code,None,check.cut)
                if n in (240,280):yes=x%2==0
                if n==420:yes=x%6==4 or x%12==0
                if n==378:yes=x%6!=4
                if n in (198,330):yes=x%6==4
                if n in (280,336,396,400,462):
                    bad={280:x%4!=0,336:x%6!=4 or x%4!=0,
                         396:x%6!=4,462:x%6!=4,400:x%2!=0}[n]
                    assert bad==check.violation(n,x)
                    if tag[4]=='T' and n!=400:yes&=not bad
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
                if tag[4]=='P' and tag[5]!='9':
                    c+=meets(198,0,1+3*int(tag[5]))
                assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True,tag[4])
                events[z,(d,e,f),(a,b,c,s,omit),tag[4]]+=1
                cells+=1
        expected.append((tag,tests-start))
    for z,caps,entry,stage in events:
        a,b,c,s,omit=entry
        result=check.cell(z,caps,a-8,b,c,s,omit,True,stage)
        if z:
            assert result[:3]==previous.coefficients(z,caps,a,b,c,0,stage=='T')
            assert result[3]==saving(caps,a,b,c)
        else:
            H,W,p,credit=first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in previous.bits),p,credit)
    print("cases",len(check.cases),"tests",tests,"projections",projections,"cells",cells,"coefficient checks",len(events))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(tag,int(n)) for tag,n,*_ in rows]
        for tag,n,x,y,*v,r in rows:
            assert len(v)==len(check.targets[tag[4]])
            assert int(x)+int(y)+min(map(int,v))==int(r)>0
        print(mode,min((int(r),tag) for tag,n,*_,r in rows))
    print("PASS")


if __name__=="__main__":run()
