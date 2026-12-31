"""Check the simultaneous placements, deleted lengths and both rank profiles."""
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
    codes=Counter()
    for q,i,k,x in product(range(4),range(0,8,2),range(0,8,2),range(32)):
        even=i if q%2 else q+(i&4)
        inside=x%8==6 and q==3
        odd=(x//2)^3 if inside else 0
        assert odd%4==0
        def perm(u):
            y=u^(even if u%2==0 else odd if u%4==3 else 0)
            return y^4 if q==3 and y%4==2 and k^even==6 else y
        assert perm(i)%8 in (0,2)
        assert not inside or perm(x//2)==3
        assert perm(1)==1 and perm(3)%4==3
        assert all(((a-b)%n==0)==((perm(a)-perm(b))%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        suffix=str(perm(q)%4)+str(perm(i)%8)
        tags=["A"+suffix,"D"+suffix]
        if q==3:
            tags=["A30i"+str(perm(k)%8),"F30"] if inside else ["A30o","D30o"]
        for tag in tags:
            codes[tag]+=1
            code=check.code_for(tag)
            assert check.allowed(352,x%16 if x%2 else 2*perm(x//2)%16,code,None,check.cut)
            assert check.allowed(88,2*perm(q)%8,code,None,check.cut)
            assert check.allowed(112,2*perm(i)%16,code,None,check.cut)
            t=next(r for r in range(48) if r%16==2*perm(k)%16 and r%6==4)
            assert check.allowed(336,t,code,None,check.cut)
    assert set(codes)==set(check.tags)
    print("placements for A and D",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    tag=code[-3]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352 and "i" in tag:assert actual=={6}
        elif m==352 and "o" in tag:assert actual==set(range(16))-{6,14}
        else:assert actual=={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,params):
    tag,slot,case=params
    a,b,c=previous.counts(z,t,j,(slot,case))
    c+=int("i" in tag and (2*t-6)%gcd(352,32)==0)
    active=(3*j+z)%gcd(270,27)==0
    remove=0
    if active:
        if tag[0]=="A":
            if (2*t-2)%gcd(40,32)==0:remove=1000//gcd(125,40)
        else:
            assert (3*j+z)%gcd(150,27)==0
            remove=1000//gcd(125,150)
    assert check.position(z,t,j,0,params)==(a-remove,b,c,remove,tag[0]=="F")
    return a-remove,b,c,remove,tag[0]=="F"


@cache
def direct(z,caps,entry):
    a,b,c,s,frac=entry
    H,widths,pure,_=old(z,caps,(a,b,c))
    if z:return H,widths,pure,Q()
    d,e,f=caps
    assert a>=d
    v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    U,V,W=1-H,min(1,r*(7-b)),min(1,w*(11-c))
    Y=min(1,r*(6-b))
    if frac:
        T=4*v/5
        pure=((U-T)*V+T*Y)*W
        widths=dict(widths)
        for k in (0,1):
            value=max(0,(U-v)*(Y-r)+(U-v-T)*(V-Y))/((1-v)*(1-r))
            widths[0,0,k]=value*(1 if k else (W-w)/(1-w))
    credit=Q(a+s-d,1000-d)-Q(a-d,1000-d)
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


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
            assert check.request(key,code,check.cut)[0]==int(z==0 and tag=="F30")
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])[:3]))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        assert all(int(b)+int(c)==int(r)>0 and int(c)>0 for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
