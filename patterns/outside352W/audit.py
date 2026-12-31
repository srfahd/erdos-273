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
    for i,e,k in product(range(0,8,2),(3,7),range(0,8,2)):
        def transport(t):
            if t%2:return t^(e^3 if t%4==3 else 0)
            return (t^i)^(4 if (t^i)%4==2 and k^i==6 else 0)
        assert transport(i)==0 and transport(e)==3 and transport(1)==1 and transport(k) in (0,2,4)
        assert all(((a-b)%n==0)==((transport(a)-transport(b))%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        for x in range(32):
            if x%8==6:continue
            u=x if x%2 else 2*transport(x//2)
            assert u%8!=6
            for y,j,w,h in product(range(3),range(3),range(3),range(2)):
                order=list(dict.fromkeys((j,y,0,1,2)))
                assert order.index(j)==0
                tag="9909" if not h else "0919" if not transport(k) else str(transport(k))+(
                    "019" if j==y else "11"+str(order.index(w)))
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
        if m==352:expected={r for r in expected if r%8!=6}
        if m==240:expected={r for r in range(g) if r%16==6 and r%6==0}
        if m==280:expected={0,4}
        assert actual==expected
    return n


@cache
def counts(z,t,j,params):
    (y,h,w),spec,k,case=params
    assert spec==("D",8,3) and case=="101L03"
    a,b,c=previous.counts(z,t,j,(k,case))
    if z==0 and t%8==3:a+=200
    if y!=9 and (z+3*j-1-3*y)%gcd(198,27)==0:c+=1
    if w!=9 and t%2==h and (z+3*j-1-3*w)%gcd(396,27)==0:c+=1
    entry=a,b,c,0,200 if j else 0
    assert check.position(z,t,j,0,params)==entry
    return entry


@cache
def intervals(z,caps,a,b,c,width):
    d,e,f=caps
    v=Q(200,1000-d)
    U=max(v,min(Q(1),Q(1000-a,1000-d)))
    T=min(U,2*v) if z else Q(width,1000-d)
    assert check.labels==(990,1050,2970,4950,14850)
    marks=(v,v/5,v,v/5,v/5)
    initial,extra=check.rates(z,caps,a,b,c,width)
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
    a,b,c,s,width=entry
    H,widths,pure,_=parent.direct(z,caps,(a,b,c,width))
    if not z and not width and a>800:pure*=Q(1000-a,200)
    credit=intervals(z,caps,a,b,c,width)[0]
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


def fees(keys,code):
    paid=check.charges(keys,code)
    refs={n:[Q() for i in range(gcd(n,864))] for n in check.labels}
    for (_,z,l,u,d,e,f,order),v in keys:
        if z>1:continue
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,_,width=counts(z,t,j,code[14:])
                x=next(x for x in range(2*t,864,32) if x%27==z+3*j)
                for n,g in zip(check.labels,intervals(z,(d,e,f),a,b,c,width)[1]):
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
        charges+=fees(keys,code)
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    print("subset inequalities",32*intervals.cache_info().misses,"fees",charges)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        for tag,n,*values in rows:
            *terms,total=map(int,values)
            assert len(terms)==7 and min(terms[1:])>=0 and sum(terms)==total>0
        print(mode,min((int(r[-1]),r[0]) for r in rows))
    print("PASS")
