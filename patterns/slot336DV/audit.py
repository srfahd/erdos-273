"""Reconstruct the projected addresses and physical counts."""
from math import gcd
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
from restore112DV import audit as previous
m=check.m
core=check.core
bits=previous.bits


def run():
    m.install()
    old=m.m.code_for('3FL9')
    prior=[m.m.request(k,old,m.cut) for k,v in dict(m.weights('S'))['3FL9']
           if k[0]=='p' and k[1]<2]
    check.install()
    expected=[]
    events=Counter()
    addresses=0
    slots=set(range(4,48,12))
    for tag,cert in check.weights():
        code=check.code_for(tag)
        old=m.m.code_for(tag[:4])
        r=next(i for i in slots if i%16==2*int(tag[-1]))
        slots.remove(r)
        for n in set(core.mixed)|set(core.domain(m.cut)[0][1]):
            g=gcd(144,n)
            for x in range(g):
                ok=m.allowed(n,x,old,None,m.cut) and (n!=336 or x==r)
                assert check.allowed(n,x,code,None,m.cut)==ok
                addresses+=1
        tests=[k for k,v in cert if k[0]=='p']
        expected.append((tag,len(tests)))
        assert prior==[check.request(k,code,m.cut) for k in tests if k[1]<2]
        for key in tests:
            _,z,l,u,d,e,f,order=key
            if z>=3:continue
            for x in range(4*z,864,6):
                if x%2**l!=2*u:continue
                t,j=x//2%16,x%27//3
                a,b,c,s,omit,stage=previous.first.counts(z,t,j,tag[:4])
                assert not stage
                b+=int((x-r)%48==0)
                assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True)
                events[z,(d,e,f),(a,b,c,s,omit,stage)]+=1
    assert not slots and len(expected)==4
    for z,caps,entry in events:
        a,b,c,s,omit,stage=entry
        result=m.cell(z,caps,a-8,b,c,s,omit,True)
        if z:
            assert b<=4 and result[:3]==previous.coefficients(z,caps,a,b,c,0,True)
            assert result[3]==0
        else:
            H,W,p,credit=previous.first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in bits),p,credit)
    print('cases',len(expected),'tests',sum(n for _,n in expected))
    print('addresses',addresses,'cells',sum(events.values()),'unique',len(events))
    for mode in ('fast','signed'):
        rows=[s.split() for s in (check.here/(mode+'.txt')).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows)
        print(mode,min(int(v) for k,n,b,c,v in rows))
    print('PASS')


if __name__=='__main__':run()
