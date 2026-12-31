"""Independent placements, projections, widths and intersection arithmetic."""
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


@cache
def transport(i,e,x,k):
    odd=(x//2)^3 if x%8==6 else (e^3 if e%4==3 else 0)
    one=e^1 if e%4==1 else 0
    even=4 if (e^i)==6 or e%4==1 and (k^i)==6 else 0
    def move(n):
        if n%4==1:return n^one
        if n%4==3:return n^odd
        t=n^i
        return t^even if t%4==2 else t
    row=[move(r) for r in range(16)]
    assert set(row)==set(range(16))
    assert all(((a-b)%n==0)==((row[a]-row[b])%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    assert move(i)==0 and move(1)%4==1 and move(3)%4==3
    return move(e)%8,x if x%2 else 2*move(x//2),move(k)


def cases():
    codes=Counter()
    left=Counter()
    for i,e,x,k in product(range(0,8,2),range(8),range(32),range(0,8,2)):
        r,b,v=transport(i,e,x,k)
        s=3 if b%8==6 else 8
        if s==3:assert b==6
        for d in ("GJD" if e%4==3 else "GJ"):
            if d=="D" or d=="J" and r%4==3 and s==3:
                left[d]+=1
                continue
            j=v if d=="J" and s==3 and r==1 else 9
            tag=f"{d}{s}{r}{j}"
            code=check.code_for(tag)
            assert check.allowed(352,b,code,None,check.cut)
            for n,t,z in ((336,v,4),(240,r,0),(112,0,0),(88,3,4)):
                y=next(y for y in range(48) if y%16==2*t and y%6==z)
                assert check.allowed(n,y,code,None,check.cut)
            codes[tag]+=1
    assert set(codes)==set(check.tags)
    assert left=={"D":4*2*32*4,"J":4*2*4*4}
    print("placements tested",sum(codes.values()),"retained",sorted(left.items()))
    print("tests by tag",sorted(codes.items()))


def directions(code):
    previous.directions(code)
    total=0
    d,s,e=code[-3]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352:assert actual==({6} if s==3 else set(range(16))-{6,14})
        elif m==240:assert actual=={r for r in range(g) if r%6==0 and r%16==2*e}
        else:assert actual=={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
        total+=g
    return total


@cache
def counts(z,t,j,params):
    (d,s,e),k,case=params
    a,b,c=previous.counts(z,t,j,(k,case))
    c+=int(s==3 and (2*t-6)%gcd(352,32)==0)
    y=3*j+z
    active=(y%gcd(240,27)==0 and (2*t-2*e)%gcd(240,32)==0)
    a+=active*(1000//gcd(240,125))
    remove=0
    if active:
        candidates=(270,) if d=="J" else (100,150)
        for n in candidates:
            if y%gcd(n,27) or n==100 and 2*t%4!=2:continue
            remove+=1000//gcd(125,n)
    width=200*int(j!=0 and not (d=="J" and active))
    row=a-remove,b,c,remove,width
    assert check.position(z,t,j,0,params)==row
    return row


@cache
def direct(z,caps,entry):
    a,b,c,s,width=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    if z:
        H,widths,pure,_=old(z,caps,(a,b,c))
        U=1-H
        L=min(U,2*v)
        V=min(1,r*(7-b))
        W=min(1,w*(11-c))
        credit=(U-L)*(1-V)*(1-W)+(L-v)*(1-min(1,r*(6-b)))*(1-W)
        credit+=v*((1-min(1,r*(6-b)))*(1-W)+(1-V)*(W-min(1,w*(10-c))))
    else:
        assert d<=448<=a
        H=max(Q(),1-max(v,Q(1000-a,1000-d)))
        V=min(1,r*(7-b))
        W=min(1,w*(11-c))
        Y=min(1,r*(6-b))
        T=Q(width,200)*v
        pure=((1-H-T)*V+T*Y)*W if width else Q(max(0,1000-a),1000-d)*V*W
        widths={}
        for i,j,k in octets.bits:
            if i:xy=Q(1) if j else (V-r)/(1-r)
            elif j:xy=(1-H-v)/(1-v)
            else:xy=max(Q(),(1-H-v-T)*(V-r)+T*(Y-r))/((1-v)*(1-r))
            widths[i,j,k]=xy*(1 if k else (W-w)/(1-w)) if a<1000 else Q()
        credit=Q(a+s-d,1000-d)-Q(min(a,1000)-d,1000-d)
    assert (H,tuple(widths[k] for k in octets.bits),pure,credit)==check.cell(z,caps,*entry)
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
