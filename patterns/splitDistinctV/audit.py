"""Enumerate the two placements left in a common eighth and the earlier half test."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from meetDistinctV import audit as previous
from octQ0 import audit as octets
from quarterDistinctV.audit import geometry

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    step=code[-3]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
              88:(8,6),100:(4,2),112:(16,0),240:(2,0),250:(2,0),
              280:(2,0),336:(4,0),396:(4,2),420:(2,0),600:(2,0)}
    zones = {m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,270,330,336,378,396,462)})
    if step=='H':binary[180]=(4,2)
    if step=='S':binary[180]=(4,0)
    zones[180]={5 if step=='X' else 0}
    if step!='H':
        binary[336]=(16,0)
        binary[280]=(8,4)
        zones[420]={0,4}
    labels=set(check.core.mixed)|set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary)|set(zones)<=labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        k,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,144,k) if x%6 in zones.get(m,range(6))}
        if m==420 and step!='H':
            expected={x for x in expected if (x%3==0)==(x%4==0)}
        assert expected=={r for r in range(g) if check.allowed(m,r,code,None,"555T")}
        total+=g
    return total


def cases():
    cases=Counter()
    for j,k,h,i,s,d,r in product(range(9),range(3),range(3),range(0,8,2),range(0,8,2),range(0,4,2),range(144)):
        if r%6 in (1,2,3) or r%3==2 and r%2==0:continue
        case="B" if j%3==k else "C"
        image=[(x^i if x%2==0 else x) for x in range(16)]
        if r%12==6:
            tag=case+"H"
        else:
            if i!=s or d==i%4 or r%6==4:continue
            assert image[d]%4==2
            tag=case+("X" if r%6==5 else "S")
        code=check.code_for(tag)
        assert check.allowed(180,r%gcd(180,144),code,None,"555T")
        assert check.allowed(280,2*image[d]%8,code,None,"555T")
        assert check.allowed(336,next(a for a in range(48) if a%6==4 and a%16==2*image[s]),code,None,"555T")
        cases[tag]+=1
    assert set(check.tags)==cases.keys()
    print("placements",sum(cases.values()),"cases",sorted(cases.items()))


@cache
def counts(z,t,j,tag):
    a,b,c=previous.counts(z,t,j,tag)
    p=0
    if step=='S' and not z:
        if 2*t%gcd(180,32)==0 and (3*j+z)%gcd(180,27)==0:a+=200
        p=int((2*t-4)%gcd(280,32)==0)
    assert (a,b,c,p)==check.position(z,t,j,0,(step,(previous.mode,None,None),tag))
    return a,b,c,p


@cache
def direct(z,caps,entry):
    a,b,c,p=entry
    if not p:return previous.direct(z,caps,(a,b,c))
    assert z==0 and b==1 and a in (448,648)
    d,e,f=(Q(x,1000) for x in caps)
    r,v,w=(1/(n*(1-t)) for n,t in zip((5,7,11),(d,e,f)))
    U=min(Q(1),5*r*(1-Q(a,1000)))
    V=min(Q(1),v*(7-b))
    W=min(Q(1),w*(11-c))
    D=V-min(Q(1),v*(6-b))
    spare=max(Q(),d-Q(a,1000))/(1-d)
    width=2*r-min(8*r/5,spare)
    pure=(U*V-width*D)*W
    widths={}
    for i,j,l in octets.bits:
        X=1-r if i else U-r
        Y=1-v if j else V-v
        Z=1-w if l else W-w
        assert max(r,v,w)<1
        raw=X*Y if i or j else max(Q(),X*Y-width*D)
        widths[i,j,l]=raw*Z/((1-r)*(1-v)*(1-w))
    assert (1-U,tuple(widths.values()),pure,0)==check.cell(z,caps,*entry)
    return 1-U,widths,pure,Q()


def excess(keys):
    d=Q()
    labels=(10,30,40,60,100,150,180,250)
    total=sum(Q(1,gcd(m,125)) for m in labels)
    assert total-1==Q(88,1000)
    for (_,z,l,u,cap,*rest),wt in keys:
        if z!=0:continue
        for third in range(3):
            count=sum(t%4==1 and t%2**(l-1)==u and j%3==third
                      for t,j in product(range(8),range(9)))
            if third==0:d+=wt*count*(total-1)/432/(1-Q(cap,1000))
            else:assert count==sum(t%4==1 and t%2**(l-1)==u for t in range(8))*3
    assert d==check.overlap(keys)
    return d*10**15//sum(v for k,v in keys)


def run():
    global step
    check.install()
    octets.geometry=geometry
    octets.check=check.t
    octets.counts=counts
    octets.direct=direct
    cases()
    records=Counter()
    locations=full=0
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        step=code[-3]
        previous.mode=code[-2][0]
        counts.cache_clear()
        previous.counts.cache_clear()
        locations+=directions(code)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key,v in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.strips(key,code)
        saved=excess(keys) if step=="H" else 0
        expected.append((tag,len(keys),saved))
        print(tag,len(keys),saved)
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mechanism in ("fast","signed"):
        path=check.here/(mechanism+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(c)) for t,n,r,c,m in rows]
        print(mechanism,min((int(m),t) for t,n,r,c,m in rows))
        assert all(int(r)+int(c)==int(m)>0 for t,n,r,c,m in rows)
    print("PASS")


if __name__=="__main__":
    run()
