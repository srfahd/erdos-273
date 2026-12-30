"""Check the location of 240 and the shortening of 70 in each test."""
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
    for i,slot,e,digit in product(range(0,8,2),range(3,16,4),range(8),"DSF"):
        if (digit=="S" and e%2) or (digit=="D" and e%4==1):continue
        image=[t^(i if not t%2 else (slot^3) if t%4==3 else 0) for t in range(16)]
        if image[e]%8 in (5,6):
            image=[v^4 if v%4==image[e]%4 else v for v in image]
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert image[1]%4==1 and image[i]==0 and image[slot]==3
        tag=str(image[e]%8)+digit
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        assert check.allowed(352,2*image[slot],code,None,check.cut)
        assert any(check.allowed(240,r,code,None,check.cut) for r in range(2*image[e]%16,48,16))
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements before choosing the ninth",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352:assert actual=={6}
        elif m==240:assert actual=={r for r in range(0,48,6) if r%16==2*int(code[-2][0])}
        else:assert actual=={r for r in range(g) if check.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(6,0),100:(2,0),112:(0,0),126:(0,1),
          150:(0,0),240:(2*int(tag[0]),0),250:(0,0),270:(0,0),352:(6,0)}
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    digits={10:"A",30:"B",40:"D",60:"S",100:"F",150:"F",240:tag[1],270:"D"}
    full=[digits[m] for m in active if m in digits and m%25]
    lifts=[digits[m] for m in active if m in digits and m%25==0]
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    # Keep the 250 contribution even when its digit was already occupied.
    a=200*len(set(full))+40*sum(v not in full for v in lifts)+8
    b,c=low.count(7),low.count(11)
    assert (a>1000)==(set(full)==set("ABDSF"))
    result=a,b,c,total-a,"S" in full
    assert result==check.position(z,t,j,0,code[14:])
    return result


profiles=set()
@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    if z:
        profiles.add((caps,a,b,c))
        return pair.direct(z,caps,(a,b,c))
    d,e,f=caps
    assert d<=448<=a
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if not omit:
        H,widths,pure,_=previous.previous.direct(z,caps,(a,b,c))
    else:
        v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
        M=max(Q(),(1000-a)*v/200)
        U=max(M,v)
        V=min(Q(1),r*(7-b))
        W=min(Q(1),w*(11-c))
        def factor(u,r,i):return Q(1) if r==1 or i else (u-r)/(1-r)
        widths={(i,j,k):factor(U,v,i)*factor(V,r,j)*factor(W,w,k) if M else Q()
                for i,j,k in octets.bits}
        H,pure=1-U,M*V*W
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
    support=Counter()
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
            depths,data=check.request(key,code,check.cut)
            if z:
                assert depths==(1,)
                continue
            hits=[t for t in range(u,8,2**(l-1))]
            size=sum(not counts(0,t,0,tag)[-1] for t in hits)
            support[depths]+=1
            if not depths:
                assert order[-1]==70 and not size
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if len(depths)>1:assert size==3 and depths==(2,3) and (l,u)==(2,0)
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("region 0 support",sorted(support.items()))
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
