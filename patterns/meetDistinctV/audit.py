"""Reconstruct the physical counts, binary transports, projections and event caps."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,prod

if __package__:
    from . import check
else:
    import check
from union198 import audit as previous
from octQ0 import audit as octets
from quarterDistinctV.audit import geometry
from fifth180V import audit3

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    i,d,n=code[-2]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
              88:(8,6),100:(4,2),112:(16,0),240:(2,0),250:(2,0),
              280:(2,0),336:(4,0),420:(2,0),600:(2,0)}
    zones = {m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,270,330,336,378,396,462)})
    if i==0:binary[336]=(16,0)
    if n==180:
        zones[n]={'1':{4},'3':{3}}[d]
    if n==280:binary[n]=(8,2*int(d[1]))
    if n in (396,420):
        zones[n]={4*int(d[0])}
        binary[n]=(4,2*int(d[1]))
    labels=set(check.core.mixed)|set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary)|set(zones)<=labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        k,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,144,k) if x%6 in zones.get(m,range(6))}
        assert expected=={r for r in range(g) if check.allowed(m,r,code,None,"555T")}
        total+=g
    return total


def cases():
    cases=set()
    count=0
    for j,k,h,i,s,d in product(range(9),range(3),range(3),range(0,8,2),range(0,8,2),range(4)):
        # j and k identify the ninth of 270 and the third of 126.
        # h is the third of 198, with its finer address unrestricted.
        case="B" if j%3==k else "C"
        image=[(x^i if x%2==0 else x) for x in range(16)]
        assert image[i]==0 and image[1]==1 and image[3]==3
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                  for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert (image[s]==0)==(s==i)
        assert (image[d]%4==0)==(d==i%4)
        for condition in ("9-3-180","9-01-420","9-10-396"):
            cases.add(case+"-"+condition)
        if d%2:cases.add(case+"-9-0"+str(image[d]%4)+"-280")
        if i==s:
            cases.update((case+"-0-1-180",case+"-0-10-420"))
            if d==i%4:cases.add(case+"-0-00-280")
        count+=1
    assert set(check.tags)==cases and len(cases)==len(check.tags)
    print("placements",count,"cases",len(cases))


@cache
def counts(z,t,j,tag):
    a,b,c=previous.counts(z,t,j,tag)
    if 2*t%gcd(112,32)==0:b+=1
    if mode==0 and 2*t%gcd(336,32)==0 and (3*j+z-1)%gcd(336,27)==0:b+=1
    assert (a,b,c)==check.position(z,t,j,0,((mode,None,None),tag))
    return a,b,c


@cache
def direct(z,caps,entry):
    if z==0:return previous.direct(z,caps,entry)
    a,b,c=entry
    d,e,f=[Q(y,1000) for y in caps]
    r,v,w=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    A=1-r,1-v,1-w
    H=max(Q(),(Q(a,1000)-d)/(1-d))
    assert H<=1-r
    U=1-H
    T=min(U,2*r)
    def loss(n,p,t):
        return max(Q(),(Q(n,p)-t)/(1-t))
    def k(i,j):
        return max(Q(),v*w
                   +min(Q(),Q(b+i,7)-e)*w/(1-e)
                   +min(Q(),Q(c+j,11)-f)*v/(1-f))
    B=loss(b,7,e)
    C=loss(c,11,f)
    D=loss(b+1,7,e)-B
    F=loss(c+1,11,f)-C
    baseline=k(0,0)
    L=k(0,1)-baseline
    budget=(1-B-D)*(1-C-F)-k(0,1)
    cross=min(D*F,budget)
    E=min(k(1,0)-baseline,budget-cross)
    assert min(T-r,U-T,E,L,baseline,cross)>=0
    for i,j in product((0,1),repeat=2):
        saving=baseline+E*i+L*j+cross*i*j
        assert 0<=saving<=(1-B-i*D)*(1-C-j*F)
        assert saving<=k(i,j)+D*F*i*j

    def both(X,Y,Z):
        empty=Y*Z-baseline
        on_union=(Y-D)*Z-baseline-E
        on_both=(Y-D)*(Z-F)-baseline-E-L-cross
        return max(Q(),(X-T)*empty+(T-r)*on_union+r*on_both)
    pure=both(U,1-B,1-C)
    widths={}
    for i,j,l in octets.bits:
        X,Y,Z=(width if bit else width-deduction for width,bit,deduction in zip(A,(i,j,l),(H,B,C)))
        if not all(A):
            q=prod(s/t if t else Q(1) for s,t in zip((X,Y,Z),A))
        elif not j and not l:
            if not i:q=both(X,Y,Z)/prod(A)
            else:q=max(Q(),Y*Z-baseline)/(A[1]*A[2])
        elif not i and not j:q=max(Q(),((X-T)*Y+T*(Y-D))*Z)/prod(A)
        elif not i and not l:q=max(Q(),((X-r)*Z+r*(Z-F))*Y)/prod(A)
        else:q=X*Y*Z/prod(A)
        widths[i,j,l]=q
    assert (H,tuple(widths.values()),pure,0)==check.cell(z,caps,*entry)
    return H,widths,pure,Q()


def run():
    global mode
    check.install()
    octets.geometry=geometry
    octets.check=check.t
    octets.counts=counts
    octets.direct=direct
    cases()
    print("region 3 masks and rank pairs",sum(audit3.audit_masks().values()),audit3.audit_ranks())
    records=Counter()
    locations=full=0
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        mode=code[-2][0]
        counts.cache_clear()
        locations+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            previous.strips(key,code)
        expected.append((tag,len(keys)))
        print(tag,len(keys),sum(k[1]==1 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mechanism in ("fast","signed"):
        path=check.here/(mechanism+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,r in rows]
        print(mechanism,min((int(r),t) for t,n,r in rows))
        assert all(int(r)>0 for t,n,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
