"""Reconstruct the physical marks and compressed lengths."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    q,path,_=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    zones[270]={0}
    binary[250]=(2,int(path=="3"))
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))}
        assert actual==expected
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    dest[270]=(0,0)
    if tag[1]!='3':dest[250]=(0,0)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    omit=270 in active
    dropped=(active&{100,150}) if omit else set()
    path=tag[1]
    if ((path=="N" and omit) or (path=="C" and not z and 40 in active)
        or (path=="S" and 60 in active) or (path=="W" and 40 in active)):
        assert 250 in active
        dropped.add(250)
    s=40*len(dropped&{100,150})+8*(250 in dropped)
    active-=dropped
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),s,omit,t%2,tag
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,odd,tag=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and 2*r<=1
    M=max(Q(),min(Q(1),Q(1000-a,1000-d)))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(7-b-(0 if omit else 1+z)))
    low=200+8*(tag[1]!="3" and not(not z and odd and tag[1] in "CS"))+240*(not z)+odd*(40+200*(not z))
    unsuppressed=25-5*(1-z+odd)-int(tag[1]=="N")
    target=unsuppressed*v/25 if d<=low else max(v/5,v-max(0,d-a)*v/200)
    if a>=880:target=U
    widths={}
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-v-target)*(V-r)+target*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        widths[i,j,k]=(xy if k else xy*(W-w)/(1-w)) if M else Q()
    pure=(max(Q(),M-target)*V+min(M,target)*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d)+max(0,a-1000),1000-d)
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    cases=Counter()
    # Digit names 10,30,40,60,F correspond to 0,1,2,3,4.
    # Inside F choose lifts 4 for 150 and 9 for 100. A negative p
    # represents the opposite parity or absence of 250.
    for q,p,i,j in product((0,2,3),(*range(125),-1,-2),range(3),range(9)):
        if p<0:path="3"
        elif p%5==4 and p%25 not in (4,9):path="N"
        elif q!=3:path="C"
        elif p%5!=2:path="S"
        else:path="W"
        tag=str(q if q==3 else 0)+path+"9"
        if path=="C":assert p%5 in (0,1,2,3) or p%25 in (4,9)
        if path=="S":assert p%5 in (0,1,3) or p%25 in (4,9)
        if path=="W":assert p%5==2
        if path=="N":assert p%5==4 and p%25 not in (4,9)
        cases[tag]+=1
    assert set(cases)==set(check.tags)
    print("placements",sorted(cases.items()))
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        assert code[0]!=code[1]
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            zone,r,job=check.request(key,code,check.cut)
            assert z==zone and l>=2
            support[z,r]+=1
            for t in range(u,8,2**(l-1)):
                cells=[counts(z,t,j,tag) for j in range(9)]
                assert sum(row[4] for row in cells)==1-z
                odd=t%2
                low=200+8*(tag[1]!="3" and not(not z and odd and tag[1] in "CS"))+240*(not z)+t%2*(40+200*(not z))
                assert min(row[0] for row in cells)>=low
                short=(5*(t%2+1-z)+int(tag[1]=="N") if d<=low else 0)
                assert r==short
                for k5 in {x[2] for x in check.core.mixed.values()}-{0}:
                    for side in (min,max):
                        a=Q(1,5**k5)
                        assert 20*side(a,Q(25-r,125))==(20-r)*side(a,Q(1,5))+r*side(a,Q(1,25))
                if not z:
                    for k3 in {x[1] for x in check.core.mixed.values()}:
                        for side in (min,max):
                            a=Q(1,3**k3)
                            assert 6*side(a,Q(8,27))==5*side(a,Q(1,3))+side(a,Q(1,9))
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
