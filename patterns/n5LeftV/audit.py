"""Reconstruct the contacts at 5, all transports and the regional bounds."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from n5V import audit as other
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    codes=Counter()
    for q,i,digit,slot in product((0,2,3),range(0,8,2),("40","60","F"),range(32)):
        # slot records the residue of 352 modulo 32. Odd residues also
        # represent an unused class. Keep all other binary addresses.
        even=i if q==3 else q+(i&4)
        split=q==3 and digit!="F"
        inside=split and slot%8==6
        move=(slot//2)^3 if inside else 0
        assert move%4==0
        image=[t^(even if not t%2 else move if t%4==3 else 0) for t in range(16)]
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert image[1]==1 and image[i] in (0,2)
        assert not inside or image[slot//2]==3
        tag=("F" if digit=="F" else "D")+str(image[q]%4)+str(image[i])
        if split:tag+=("i" if inside else "o")
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        assert check.allowed(352,slot if slot%2 else 2*image[slot//2],code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements before choosing the ninth",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352 and code[-2]=="D30i":assert actual=={6}
        elif m==352 and code[-2]=="D30o":assert actual==set(range(16))-{6,14}
        else:assert actual=={r for r in range(g) if check.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    s=0
    if not z and not j:
        # Count actual nested residue classes on the active binary slice.
        for digit in (("40","60") if tag[0]=="D" else ("F",)):
            shared=(digit=="F" or t%4==1 or (t%2 and digit=="60"))
            if not shared:continue
            if digit=="F" and t%4!=1:s=40*(1+int(t%2==1))
            if digit!="F" and t%4==1:s=200
    c+=int(tag=="D30i" and 2*t%32==6)
    assert (a-s,b,c,s)==check.position(z,t,j,0,code[14:])
    return a-s,b,c,s


@cache
def direct(z,caps,entry):
    a,b,c,s=entry
    if z:return other.direct(z,caps,(a,b,c))
    d,e,f=caps
    assert d<=448<=a
    v,r,t=[Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps)]
    U=max(v,(1000-a)*v/200)
    V,W=min(Q(1),r*(7-b)),min(Q(1),t*(11-c))
    Y=min(Q(1),r*(6-b))
    L=(4 if a in (448,608,648) else 3)*v/5
    M=max(Q(),(1000-a)*v/200)
    outside=Q() if M<=L else U-L
    widths={}
    for bits in octets.bits:
        i,k,m=bits
        xy=Q(1)
        if not i and v<1:xy*=(U-v)/(1-v)
        if not k and r<1:xy*=(V-r)/(1-r)
        if not i and not k and v<1 and r<1:
            xy=max(Q(),(U-v)*(Y-r)+(outside-v)*(V-Y))/((1-v)*(1-r))
        if not m and t<1:xy*=(W-t)/(1-t)
        widths[bits]=xy if M else Q()
    pure=(outside*V+(U-outside)*Y)*W if outside else M*Y*W
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.prev.t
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
        expected.append((tag,len(keys)))
        print(tag,len(keys),"shortened",sum(other.test_lifts(k,code) for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
