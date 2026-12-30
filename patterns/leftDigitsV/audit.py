"""Check the nine comparisons for 270 sharing the digit of 60 or 150."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from meetDistinctV import audit as pair, reviewMeet
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    codes=Counter()
    for q,i,k,digit,slot in product((0,2,3),range(0,8,2),range(0,8,2),"SF",range(32)):
        even=i if q==3 else q+(i&4)
        split=q==3 and digit=="F"
        inside=split and slot%8==6
        move=(slot//2)^3 if inside else 0
        assert move%4==0
        image=[t^(even if not t%2 else move if t%4==3 else 0) for t in range(16)]
        if inside and image[k]==6:
            image=[v^4 if v%4==2 else v for v in image]
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert image[1]==1 and image[i] in (0,2)
        assert not inside or image[slot//2]==3
        tag=digit+str(image[q]%4)+str(image[i])
        if split:tag+=("i"+str(image[k]) if inside else "o")
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        assert check.allowed(352,slot if slot%2 else 2*image[slot//2],code,None,check.cut)
        assert any(check.allowed(336,r,code,None,check.cut) for r in range(2*image[k],48,16))
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements before choosing the ninth",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352 and "i" in code[-2]:assert actual=={6}
        elif m==352 and "o" in code[-2]:assert actual==set(range(16))-{6,14}
        elif m==336 and "i" in code[-2]:
            assert actual=={r for r in range(4,48,6) if r//2%8==int(code[-2][-1])}
        else:assert actual=={r for r in range(g) if check.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    s=0
    if not z and not j:
        # Count exactly the deleted active classes by their periods.
        digits={"S":[60],"F":[100,150]}
        for m in digits[tag[0]]:
            if m!=150 and (2*t-2)%gcd(m,32):continue
            if tag[0]=="F" and t%4==1:continue
            s+=1000//gcd(m,125)
    if "i" in tag:
        c+=int(2*t%32==6)
        b+=int(z==1 and (2*t-2*int(tag[-1]))%gcd(336,32)==0)
    odd=int((2*t-2)%gcd(60,32)==0)
    assert (a-s,b,c,s,odd)==check.position(z,t,j,0,code[14:])
    return a-s,b,c,s,odd


profiles=set()
@cache
def direct(z,caps,entry):
    a,b,c,s,odd=entry
    if z:
        profiles.add((caps,a,b,c))
        return pair.direct(z,caps,(a,b,c))
    d,e,f=caps
    assert d<=448<=a
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if not odd:
        H,widths,pure,_=previous.previous.direct(z,caps,(a,b,c))
    else:
        assert b==0
        v=Q(200,1000-d)
        w=Q(1000,11*(1000-f))
        M=max(Q(),(1000-a)*v/200)
        U=max(M,v)
        W=min(Q(1),w*(11-c))
        def factor(u,r,i):return Q(1) if r==1 or i else (u-r)/(1-r)
        widths={(i,j,k):factor(U,v,i)*factor(W,w,k) if M else Q() for i,j,k in octets.bits}
        H,pure=1-U,M*W
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    cases()
    full=locations=0
    records=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.strips(key,code)
            omit,data=check.request(key,code,check.cut)
            assert omit==(not z and all(t%2 for t in range(u,16,2**(l-1))))
            if omit:assert order[-1]==70
        expected.append((tag,len(keys)))
        print(tag,len(keys),"omitted",sum(k[1]==0 and k[3]%2 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("profiles",len(profiles),"endpoints",sum(reviewMeet.test(*p)[0] for p in profiles))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
