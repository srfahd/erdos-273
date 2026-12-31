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


def cases():
    codes=Counter()
    for i,e,q in product(range(0,8,2),(3,7),(0,1)):
        def move(t):
            return t^(i if t%2==0 else e^3 if t%4==3 else 0)
        assert all(((a-b)%n==0)==((move(a)-move(b))%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert move(i)==0 and move(e)==3 and move(1)==1 and move(3)%4==3
        codes[str(move(e))+str(move(q)%2)]+=1
    assert set(codes)==set(check.tags)
    print("placements",sorted(codes.items()))
    total=0
    for d10,d30,D,G,J in product(range(5),repeat=5):
        if len({d10,d30,D,G,J})<5:continue
        for a,b in product(range(7),repeat=2):
            for d,c in product(range(5),range(7)):
                old=d in (d10,d30,D) or (d==G and c==a) or (d==J and c==b)
                new=d in (d10,d30,D) or c==(a if d==G else b)
                assert old==new
                total+=1
    print("column substitution checks",total)


def directions(code):
    previous.directions(code)
    total=0
    e,q=map(int,code[-3])
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==420:assert actual=={6*q}
        elif m==240:assert actual=={r for r in range(g) if r%6==0 and r%16==2*e}
        else:assert actual=={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
        total+=g
    return total


@cache
def counts(z,t,j,params):
    tag,k,case=params
    e,q=map(int,tag)
    a,b,c=previous.counts(z,t,j,(k,case))
    y=3*j+z
    active=(y%gcd(240,27)==0 and (2*t-2*e)%gcd(240,32)==0)
    a+=active*(1000//gcd(240,125))
    covered=(q==0 and y%3==0 and 2*t%gcd(420,32)==0)
    width=200*int(j!=0 and not covered)
    row=a,b+int(covered),c,0,width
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
        assert all(int(b)+int(c)==int(r)>0 and int(c)>=0 for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
