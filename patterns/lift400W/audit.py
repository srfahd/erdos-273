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

from support101W import audit as previous
from lift270W import audit as joint
from octQ0 import audit as octets
Q=check.Q


@cache
def verify(odd,k2,k1):
    def perm(t):
        if t%4==3:return t^odd
        if t%4==2:return t^k2
        if t%4==1:return t^k1
        return t
    assert perm(0)==0 and perm(1)%4==1 and perm(3)%4==3
    assert all(((a-b)%n==0)==((perm(a)-perm(b))%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    return tuple(map(perm,range(16)))


def cases(module):
    codes=Counter()
    for x,e,j,y,d in product(range(32),(3,7),range(0,8,2),range(16),"GJ"):
        inside=x%8==6
        odd=(x//2)^3 if inside else e^3
        k2=4*int(j==6 or (j!=2 and y==12))
        k1=4*int(y==10)
        perm=verify(odd,k2,k1)
        i=perm[j]%8
        h=perm[e]%8
        f=8 if y%2 else perm[y//2]%8
        if not inside:tag=f"o{i}{h}"
        elif i==0:tag=f"i{i}{h}9"
        else:tag=f"i{i}{h}{f}"+(d if f==1 else "")
        if inside:assert perm[x//2]==3
        if (tag in check.tags)!=(module is check):continue
        code=check.code_for(tag)
        assert check.allowed(352,x%16 if x%2 else 2*perm[x//2]%16,code,None,check.cut)
        a=next(r for r in range(48) if r%16==2*h and r%6==0)
        b=next(r for r in range(48) if r%16==2*i and r%6==4)
        assert check.allowed(240,a,code,None,check.cut)
        assert check.allowed(336,b,code,None,check.cut)
        assert check.allowed(400,y if y%2 else 2*f,code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(module.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    tag=code[-3]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==240:expected={r for r in range(0,48,6) if (r-2*int(tag[2]))%16==0}
        elif m==352:expected={6} if tag[0]=="i" else {r for r in range(g) if r%8!=6}
        elif m==400 and len(tag)>3 and tag[3]!="9":
            expected={2*int(tag[3])} if tag[3]!="8" else set(range(1,16,2))
        else:expected={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
        assert actual==expected
    return n


@cache
def counts(z,t,j,params):
    tag,slot,case=params
    assert (slot,case)==(int(tag[1]),"101L03")
    a,b,c=previous.counts(z,t,j,(slot,case))
    at100=(2*t-2)%gcd(100,32)==0
    at240=(2*t-2*int(tag[2]))%gcd(240,32)==(3*j+z)%gcd(240,27)==0
    at270=(3*j+z)%gcd(270,27)==0
    at400=len(tag)>3 and int(tag[3])<8 and (2*t-2*int(tag[3]))%gcd(400,32)==0
    if tag[0]=="i" and (2*t-6)%gcd(352,32)==0:c+=1
    if at240:a+=1000//gcd(240,125)
    if at400:a+=1000//gcd(400,125)
    r=int(not z)+int(at100)+int(at400 and z and tag[-1]=="G")
    s=40*int(at270 and at400 and tag[-1]=="J")
    entry=a-s,b,c,s,r
    assert check.position(z,t,j,0,params)==entry
    return entry


@cache
def intervals(z,caps,a,b,c,r):
    d,e,f=caps
    v=Q(200,1000-d)
    U=max(v,min(Q(1),Q(1000-a,1000-d)))
    T=min(U,(10-r)*v/5) if z else (5-r)*v/5
    W=max(v/5,min(v,Q(a+200-d,1000-d)))
    marks=(W,W,v,v/5,v)
    assert check.labels==(420,630,990,1050,2970)
    initial,extra=check.rates(z,caps,a,b,c,r)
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
def direct_without_fees(z,caps,entry):
    if z:return joint.direct(z,caps,entry)
    a,b,c,s,r=entry
    d,e,f=caps
    assert d<=448<=a<=928 and r in (1,2)
    v,p,q=(Q(1000,k*(1000-x)) for k,x in zip((5,7,11),caps))
    U=max(v,min(Q(1),Q(1000-a,1000-d)))
    V=min(Q(1),p*(7-b))
    W=min(Q(1),q*(11-c))
    Y=min(Q(1),p*(6-b))
    T=v*(5-r)/5
    widths={}
    assert max(v,p,q)<1
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-p)/(1-p)
        elif j:xy=(U-v)/(1-v)
        else:
            width=(U-v-T)*(V-p)+T*(Y-p)
            xy=max(Q(),width)/((1-v)*(1-p))
        widths[i,j,k]=xy if k else xy*(W-q)/(1-q)
    pure=((U-T)*V+T*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    return 1-U,widths,pure,credit


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    r,(_,_,union)=check.request(key,code,check.cut)
    if z!=1:
        if z==0:assert l>=2 and r==1+int(u%2)
        return
    plus,plain=union
    v=Q(200,1000-d)
    rows=[]
    for q in range(u,8,2**(l-1)):
        a,b,c,s,single=counts(z,q,0,code[14:])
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



@cache
def direct(z,caps,entry):
    H,widths,pure,credit=direct_without_fees(z,caps,entry)
    a,b,c,s,r=entry
    credit+=intervals(z,caps,a,b,c,r)[0]
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


def fees(keys,code):
    paid=check.charges(keys,code)
    refs={n:[Q() for i in range(gcd(n,864))] for n in check.labels}
    for (_,z,l,u,d,e,f,order),v in keys:
        if z>1:continue
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,r=counts(z,t,j,code[14:])
                x=next(x for x in range(2*t,864,32) if x%27==z+3*j)
                for n,g in zip(check.labels,intervals(z,(d,e,f),a,b,c,r)[1]):
                    refs[n][x%gcd(n,864)]+=v*g
    for n,row in refs.items():
        assert row==[864*x for x in paid[n]]
    return sum(map(len,refs.values()))


def run(module):
    check.install()
    joint.check.cell=check.rcell
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    cases(module)
    expected=[]
    profiles=set()
    addresses=cells=charges=0
    for tag,cert in module.weights().items():
        code=check.code_for(tag)
        addresses+=directions(code)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            strips(key,code)
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])))
        charges+=fees(keys,code)
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(joint.test(*p)[0] for p in sorted(profiles)))
    print("subset inequalities",32*intervals.cache_info().misses,"fees",charges)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (module.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        for tag,n,*values in rows:
            *terms,total=map(int,values)
            assert len(terms)==7 and min(terms[1:])>=0 and sum(terms)==total>0
        print(mode,min((int(r[-1]),r[0]) for r in rows))
    print("PASS")

if __name__=="__main__":run(check)
