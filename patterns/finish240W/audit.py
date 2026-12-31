"""Independent placement, support and rank checks for finish240W."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from place240W import audit as previous
from meetDistinctV.audit import direct as old
from octQ0 import audit as octets
Q=check.Q


def cases():
    codes=Counter()
    for i,k,p,x,d in product(range(0,8,2),range(0,8,2),(1,5),range(3,16,4),"VJ"):
        def image(r):
            if r%4==1:return r^(p^1)
            if r%4==3:return r^(x^3)
            r^=i
            if r%4==2 and k^i==6:r^=4
            return r
        table=[image(a) for a in range(16)]
        assert set(table)==set(range(16))
        assert all(((a-b)%n==0)==((table[a]-table[b])%n==0)
                  for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert image(i)==0 and image(k) in (0,2,4)
        assert image(3)%4==3 and image(1)%4==1
        assert image(p)==1 and image(x)==3
        tag="V9" if d=="V" else "J"+str(image(k))
        code=check.code_for(tag)
        for n,r,z in ((352,x,0),(336,k,4),(240,p,4),(112,i,4),(88,3,4)):
            y=next(y for y in range(96) if y%32==2*image(r) and y%6==z)
            assert check.allowed(n,y,code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    previous.directions(check.base.code_for("301"))
    total=0
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352:assert actual=={6}
        elif m==336 and code[-2]!=9:
            assert actual=={r for r in range(g) if r%6==4 and r%16==2*code[-2]}
        else:assert actual=={r for r in range(g) if check.base.allowed(m,r,code,None,check.cut)}
        total+=g
    return total


@cache
def counts(z,t,j,params):
    d,e,k,case=params
    a,b,c=previous.counts(z,t,j,(e,case))
    c+=int((2*t-6)%gcd(352,32)==0)
    if k!=9 and (2*t-2*k)%gcd(336,32)==0 and (3*j+z-1)%gcd(336,27)==0:b+=1
    active=(3*j+z)%gcd(270,27)==0
    row=a,b,c,0,d=="V",d=="J" and active
    assert check.position(z,t,j,0,params)==row
    return row


@cache
def direct(z,caps,entry):
    a,b,c,s,frac,omit=entry
    H,widths,pure,_=old(z,caps,(a,b,c))
    if z:return H,widths,pure,Q()
    d,e,f=caps
    assert d<=448<=a and not s
    v,r,w=(Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    U,V,W=1-H,min(1,r*(7-b)),min(1,w*(11-c))
    Y=min(1,r*(6-b))
    T=4*v/5 if frac else Q() if omit else v
    pure=((U-T)*V+T*Y)*W
    widths=dict(widths)
    for k in (0,1):
        value=max(0,(U-v)*(Y-r)+(U-v-T)*(V-Y))/((1-v)*(1-r))
        widths[0,0,k]=value*(1 if k else (W-w)/(1-w))
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,Q())
    return H,widths,pure,Q()


if __name__=="__main__":
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    cases()
    expected=[]
    addresses=cells=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            previous.strips(key,code)
            assert check.request(key,code,check.cut)[0]==(tag[0] if not z else "-")
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,r in rows]
        assert all(int(r)>0 for t,n,r in rows)
        print(mode,min((int(r),t) for t,n,r in rows))
    print("PASS")
