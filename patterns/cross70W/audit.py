"""Reconstruct transports, counts, event widths and projected addresses."""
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
from lift270W import audit as base
from avoid270W import audit as prior
from octQ0 import audit as octets
Q=check.Q


def cases():
    codes=Counter()
    for x,e,j in product(range(32),range(8),range(0,8,2)):
        inside=x%8==6
        odd=(x//2)^3 if inside else 0
        def perm(t):
            if t%4==3:return t^odd
            if t%4==1 and e==5:return t^4
            if t%4==2 and (e==6 or (e not in (2,6) and j==6)):return t^4
            return t
        assert perm(0)==0 and perm(1)%4==1 and perm(3)%4==3
        assert all(((a-b)%n==0)==((perm(a)-perm(b))%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        tag="o99"
        if inside:
            assert perm(x//2)==3
            q=perm(e)%8
            tag=f"i{q}{perm(j)%8 if q in (0,3,7) else 9}"
        codes[tag]+=1
        code=check.code_for(tag)
        assert check.allowed(352,x%16 if x%2 else 2*perm(x//2)%16,code,None,check.cut)
        a=next(r for r in range(48) if r%16==2*perm(e)%16 and r%6==0)
        b=next(r for r in range(48) if r%16==2*perm(j)%16 and r%6==4)
        assert check.allowed(240,a,code,None,check.cut)
        assert check.allowed(336,b,code,None,check.cut)
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=prior.directions(code)
    e=int(code[-3][1])
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==240:assert actual=={r for r in range(0,48,6) if e==9 or (r-2*e)%16==0}
        else:assert actual=={r for r in range(g) if prior.check.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,params):
    tag,slot,case=params
    assert (slot,case)==(int(tag[2]),"101L03")
    a,b,c=previous.counts(z,t,j,(slot,case))
    c+=int(tag[0]=="i" and (2*t-6)%gcd(352,32)==0)
    if tag[1]!="9" and (2*t-2*int(tag[1]))%gcd(240,32)==(3*j+z)%gcd(240,27)==0:
        a+=1000//gcd(125,240)
    active100=(2*t-2)%gcd(100,32)==0
    omit=(3*j+z)%gcd(270,27)==0
    s=1000//gcd(125,100) if active100 and omit else 0
    entry=a-s,b,c,s,active100,omit
    assert check.position(z,t,j,0,params)==entry
    return entry


@cache
def direct(z,caps,entry):
    a,b,c,s,frac,omit=entry
    if not omit:return base.direct(z,caps,entry[:-1])
    d,e,f=caps
    assert not z and d<=a
    v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    U,V,W=max(v,Q(1000-a,1000-d)),min(1,r*(7-b)),min(1,w*(11-c))
    rates={}
    for i,j,k in octets.bits:
        rates[i,j,k]=(1 if i else (U-v)/(1-v))*(1 if j else (V-r)/(1-r))*(1 if k else (W-w)/(1-w))
    credit=Q(a+s-d,1000-d)-min(1,Q(a-d,1000-d))
    assert check.cell(z,caps,*entry)==(1-U,tuple(rates.values()),U*V*W,credit)
    return 1-U,rates,U*V*W,credit


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    how,(_,_,union)=check.request(key,code,check.cut)
    if z!=1:
        assert how==int(z==0 and u%2 and l>=2)
        return
    plus,plain=union
    v=Q(200,1000-d)
    rows=[]
    for q in range(u,8,2**(l-1)):
        a,b,c,s,single,_=counts(z,q,0,code[-3:])
        U=min(Q(1),Q(1000-a,1000-d))
        T=min(U,(10-single)*v/5)
        assert v<=T<=U
        rows.append((T-v,U-T))
    for k in range(l,5):
        h=2**(4-k)
        for t in (0,1):
            values=sorted((x[t] for x in rows),reverse=True)[h//2:h]
            expected=sum(values)/len(values)
            for j in (0,1):
                assert expected==(plain[j][k-1] if t else 1-v-plus[j][k-1])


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
            strips(key,code)
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])[:-1]))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(base.test(*p)[0] for p in sorted(profiles)))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        assert all(int(b)+int(c)==int(r)>0 and int(c)>0 for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
