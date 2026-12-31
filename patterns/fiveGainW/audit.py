"""Reconstruct the physical profiles and integrate all subsets of the extra labels."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from cross70W import audit as previous
from restrict70W import audit as parent
from octQ0 import audit as octets
Q=check.Q


def cases():
    codes=Counter()
    for x,e,j in product(range(32),(3,7),range(0,8,2)):
        inside=x%8==6
        odd=(x//2)^3 if inside else e^3
        def perm(t):
            if t%4==3:return t^odd
            if t%4==2 and j==6:return t^4
            return t
        assert perm(0)==0 and perm(1)==1 and perm(3)%4==3
        assert all(((a-b)%n==0)==((perm(a)-perm(b))%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        tag="o39"
        if inside:
            assert perm(x//2)==3
            tag=f"i{perm(e)%8}{perm(j)%8}"
        codes[tag]+=1
        code=check.code_for(tag)
        assert check.allowed(352,x%16 if x%2 else 2*perm(x//2)%16,code,None,check.cut)
        a=next(r for r in range(48) if r%16==2*perm(e)%16 and r%6==0)
        b=next(r for r in range(48) if r%16==2*perm(j)%16 and r%6==4)
        assert check.allowed(240,a,code,None,check.cut)
        assert check.allowed(336,b,code,None,check.cut)
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def counts(z,t,j,params):
    entry=previous.counts(z,t,j,params)[:4]+(160,)
    assert entry==check.position(z,t,j,0,params)
    return entry


@cache
def intervals(z,caps,a,b,c):
    d,e,f=caps
    v=Q(200,1000-d)
    U=max(v,min(Q(1),Q(1000-a,1000-d)))
    T=min(U,2*v) if z else Q(160,1000-d)
    W=max(v/5,min(v,Q(a+200-d,1000-d)))
    marks=(W,W,v,v/5,v)
    assert check.labels==(420,630,990,1050,2970)
    initial,extra=check.rates(z,caps,a,b,c)
    def B(i):return max(0,1-Q(1000*(7-b-i),7*(1000-e)))
    def C(i):return max(0,1-Q(1000*(11-c-i),11*(1000-f)))
    splits=sorted({Q(),*marks,T,U})
    assert splits[-1]==U
    for flags in product((0,1),repeat=5):
        val=Q()
        for lo,hi in zip(splits,splits[1:]):
            active=[n for n,bit,w in zip(check.labels,flags,marks) if bit and w>=hi]
            i=int(hi<=T)+sum(n%7==0 for n in active)
            j=int(z and hi<=v)+sum(n%11==0 for n in active)
            val+=(hi-lo)*(B(i)*C(0)+C(j)*B(0)-C(0)*B(0))
        floor=initial+sum(x for x,bit in zip(extra,flags) if bit)
        assert val>=floor
        if sum(flags)<=1:assert val==floor
    return initial,extra


@cache
def direct(z,caps,entry):
    H,widths,pure,credit=parent.direct(z,caps,entry)
    credit+=intervals(z,caps,*entry[:3])[0]
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


def fees(keys,code):
    paid=check.charges(keys,code)
    refs={n:[Q() for i in range(gcd(n,864))] for n in check.labels}
    for (_,z,l,u,d,e,f,order),v in keys:
        if z>1:continue
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c=counts(z,t,j,code[14:])[:3]
                x=next(x for x in range(2*t,864,32) if x%27==z+3*j)
                for n,g in zip(check.labels,intervals(z,(d,e,f),a,b,c)[1]):
                    refs[n][x%gcd(n,864)]+=v*g
    for n,row in refs.items():
        assert row==[864*x for x in paid[n]]
    return sum(map(len,refs.values()))


if __name__=="__main__":
    check.install()
    octets.geometry=parent.previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    cases()
    expected=[]
    profiles=set()
    addresses=cells=charges=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=previous.directions(code)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            parent.previous.previous.strips(key,code)
            assert check.request(key,code,check.cut)[0]==(z==0)
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])[:3]))
        charges+=fees(keys,code)
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(parent.test(*p)[0] for p in sorted(profiles)))
    print("subset inequalities",32*intervals.cache_info().misses,"fees",charges)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        for tag,n,*values in rows:
            *terms,total=map(int,values)
            assert len(terms)==7 and min(terms[1:])>=0 and sum(terms)==total>0
        print(mode,min((int(r[-1]),r[0]) for r in rows))
    print("PASS")
