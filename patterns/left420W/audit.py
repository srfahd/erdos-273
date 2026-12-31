"""Independent orbit and profile checks and literal integration of the five increments."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from support101W import audit as previous
from half280W import audit as parent
from meetDistinctV.reviewMeet import test
from octQ0 import audit as octets
Q=check.Q


def cases():
    codes=Counter()
    for i,e,b in product(range(0,8,2),(3,7),range(3,16,4)):
        def transport(t):
            if t%2==0:return t^i
            return t^(b^3) if t%4==3 else t
        assert transport(i)==0 and transport(1)==1 and transport(b)==3
        assert all(((a-c)%n==0)==((transport(a)-transport(c))%n==0)
                   for a,c,n in product(range(16),range(16),(1,2,4,8,16)))
        for y,j,w,h in product(range(3),range(3),range(3),range(2)):
            order=list(dict.fromkeys((j,y,w,0,1,2)))
            assert order.index(j)==0
            tag=str(transport(e)%8)+str(order.index(y))+str(h)+str(order.index(w) if h else 9)
            codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    y,h,w=code[-4]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        expected={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
        if m==396:expected={r for r in expected if r%4==2*h}
        if m==352:expected={6}
        if m==420:expected={0}
        if m==240:expected={r for r in range(g) if r%16==2*code[-3][2] and r%6==0}
        if m==280:expected={0,4}
        assert actual==expected
    return n


@cache
def counts(z,t,j,params):
    (y,h,w),spec,k,case=params
    assert spec[:2]==("D",3) and case=="101L03" and k==9
    a,b,c=previous.counts(z,t,j,(k,case))
    if z==0 and t%8==spec[2]:a+=200
    if (2*t-6)%gcd(352,32)==0:c+=1
    if y!=9 and (z+3*j-1-3*y)%gcd(198,27)==0:c+=1
    if w!=9 and t%2==h and (z+3*j-1-3*w)%gcd(396,27)==0:c+=1
    entry=a,b,c,0,200 if j else 0
    assert check.position(z,t,j,0,params)==entry
    return entry


@cache
def direct(z,caps,entry):
    a,b,c,s,width=entry
    assert b<=4 and c<=6 and s==0
    H,widths,pure,_=parent.direct(z,caps,(a,b,c,width))
    if not z and not width and a>800:pure*=Q(1000-a,200)
    credit=Q()
    if z:
        d,e,f=caps
        v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
        U=1-H
        L=min(U,2*v)
        V=min(1,r*(7-b))
        W=min(1,w*(11-c))
        credit=(U-L)*(1-V)*(1-W)+(L-v)*(1-min(1,r*(6-b)))*(1-W)
        credit+=v*((1-min(1,r*(6-b)))*(1-W)+(1-V)*(W-min(1,w*(10-c))))
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


if __name__=="__main__":
    check.install()
    octets.geometry=parent.previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    cases()
    expected=[]
    profiles=set()
    addresses=cells=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=directions(code)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            parent.previous.previous.strips(key,code)
            assert check.request(key,code,check.cut)[0]==("-" if z else "T")
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])[:3]))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        for tag,n,*values in rows:
            *terms,total=map(int,values)
            assert len(terms)==2 and min(terms[1:])>=0 and sum(terms)==total>0
        print(mode,min((int(r[-1]),r[0]) for r in rows))
    print("PASS")
