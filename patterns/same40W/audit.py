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
    q,path=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    zones[270]={1,3,5} if path=="X" else {4} if path in "BC" else {0}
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
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    if tag[1] in 'BC':dest[270]=(0,1 if tag[1]=='B' else 4)
    if tag[1] in 'LEDSF':dest[270]=(0,0)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    mode=tag[1]
    overlap={"D":40,"S":60,"F":150}.get(mode)
    s=1000//gcd(overlap,125) if overlap in active and 270 in active else 0
    omit=40 in active or (mode=="E" and 60 in active)
    result=total-s,low.count(7),low.count(11),omit,s
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,omit,s=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and 2*r<=1
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(7-b-(0 if omit else 1+z)))
    target=max(v/5,v-max(0,d-a)*v/200)
    widths={}
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-v-target)*(V-r)+target*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        widths[i,j,k]=xy if k else xy*(W-w)/(1-w)
    pure=((M-min(M,target))*V+min(M,target)*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def cases():
    from itertools import product, permutations
    records=Counter()
    for q,r,j in product(range(4),range(3),range(9)):
        m=0 if q==2 else q
        terr=lambda t:(t-r)%3
        assert sorted(terr(z) for z in range(3))==[0,1,2]
        for case in ("X","B" if not terr(j) else "C"):
            records[str(m)+case]+=1
        for d10,d30,d40,g in permutations(range(5),4):
            for d60,d270 in product(range(5),repeat=2):
                if d60 in (d10,d30,g) or d270 in (d10,d30):continue
                if m==1:c="L"
                elif d60==d40:c="E"
                elif d270==d40:c="D"
                elif d270==d60:c="S"
                else:
                    assert d270==g
                    c="F"
                records[str(m)+c]+=1
    assert set(records)==set(check.tags)
    print("case checks",sum(records.values()),"tags",len(records))


def run():
    cases()
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    support=Counter()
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
            if z>=2:continue
            zone,depths,job=check.request(key,code,check.cut)
            assert z==zone
            hits=[t for t in range(u,8,2**(l-1))]
            size=sum(not counts(z,t,0,tag)[3] for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not size and order[-(1+z):]==[70,210][:1+z]
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if len(depths)>1:assert size==6 and depths==(1,2) and (l,u)==(1,0)
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,b,c,r in rows]
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
        assert all(int(b)+int(c)==int(r)>0 for t,n,b,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
