"""Independent orbit enumeration and checks of physical and compressed cells."""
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
from meetDistinctV.audit import direct as old
from meetDistinctV.reviewMeet import test
from octQ0 import audit as octets
Q=check.Q


def cases():
    orbits=[]
    for q,r,s,t,u,v in product(range(2),repeat=6):
        def perm(x):
            if x%2==0:x^=2*q
            return x^(4*(r,s,t,u)[x%4])^(8*v)
        P=tuple(map(perm,range(16)))
        assert all(((a-b)%n==0)==((P[a]-P[b])%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert P[1]%4==1
        orbits.append(P)
    tags=Counter()
    for q,i,e,k,x,h in product((0,2),range(0,8,2),range(8),range(0,8,2),range(32),range(2)):
        for P in orbits:
            if P[q]%4 or P[i]%8 not in (0,2):continue
            y=x if x%2 else 2*P[x//2]
            a,b,c=P[i]%8,P[e]%8,P[k]%8
            tag=f"{a}{b}9x9"
            if tag not in check.tags:tag=f"{a}{b}{c}x9"
            if tag not in check.tags:
                dest=str(y//2) if y%8==0 else "o"
                tag=f"{a}{b}{c}{dest}{h if a==2 and dest!='o' else 9}"
            if tag not in check.tags:continue
            code=check.code_for(tag)
            assert check.allowed(352,y%16,code,None,check.cut)
            if tag[3] in "04":assert y==2*int(tag[3])
            assert check.allowed(88,2*P[q]%8,code,None,check.cut)
            assert check.allowed(112,2*a,code,None,check.cut)
            assert check.allowed(396,4+6*h,code,None,check.cut)
            for m,y0,j in ((240,b,0),(336,c,4)):
                pos=next(r for r in range(j,48,6) if r%16==2*y0)
                assert check.allowed(m,pos,code,None,check.cut)
            tags[tag]+=1
            break
        else:raise AssertionError((q,i,e,k,x,h))
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"transports",len(orbits))
    print("cases",sorted(tags.items()))


def directions(code):
    n=previous.directions(code)
    i,e,k,b,h=code[-3]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        expected={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
        if m==240:expected={r for r in range(0,48,6) if (r-2*int(e))%16==0}
        if m==396 and h!="9":expected={r for r in expected if r%4==2*int(h)}
        if m==352 and b!="x":
            expected=set(range(16))-{0,8} if b=="o" else {2*int(b)}
        assert actual==expected
    return n


@cache
def counts(z,t,j,params):
    tag,slot,case=params
    assert (slot,case)==(int(tag[2]),"101L"+tag[0]+"0")
    a,b,c=previous.counts(z,t,j,(slot,case))
    if (2*t-2*int(tag[1]))%gcd(240,32)==(3*j+z)%gcd(240,27)==0:
        a+=1000//gcd(125,240)
    if tag[3] in "04" and (2*t-2*int(tag[3]))%gcd(352,32)==0:c+=1
    entry=a,b,c,200 if j else 0
    assert check.position(z,t,j,0,params)==entry
    return entry


@cache
def direct(z,caps,entry):
    a,b,c,width=entry
    if z or width:return old(z,caps,(a,b,c))
    d,e,f=caps
    assert d<=a
    v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    U,V,W=max(v,Q(1000-a,1000-d)),min(1,r*(7-b)),min(1,w*(11-c))
    rates={}
    for i,j,k in octets.bits:
        rates[i,j,k]=(1 if i else (U-v)/(1-v))*(1 if j else (V-r)/(1-r))*(1 if k else (W-w)/(1-w))
    credit=Q(a-d,1000-d)-min(1,Q(a-d,1000-d))
    assert check.cell(z,caps,*entry)==(1-U,tuple(rates.values()),U*V*W,credit)
    return 1-U,rates,U*V*W,credit

if __name__=="__main__":
    check.install()
    octets.geometry=previous.geometry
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
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.strips(key,code)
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
        assert all(int(b)+int(c)==int(r)>0 and (int(c)>0)==(t[1]!="3") for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
