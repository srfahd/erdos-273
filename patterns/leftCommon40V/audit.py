"""Independent CRT, band, overlap and support checks in the common-digit cases."""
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
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150,270)}
    zones.update({m:{4} for m in (42,66,126,210)})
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
          60:(2,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0),270:(0,0)}
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    dropped=set()
    if 270 in active:
        if tag[1]=="D" and {40,60}<=active:dropped={270}
        if tag[1]=="F" and 40 not in active:dropped=active&{100,150}
    low=[gcd(m,385**3) for m in active-dropped]
    total=sum(1000//w for w in low if w%5==0)
    s=sum(1000//gcd(m,125) for m in dropped)
    result=total,low.count(7),low.count(11),s,40 in active
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and 2*r<=1
    M=max(Q(),min(Q(1),Q(1000-a,1000-d)))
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
    for q,d in product(range(4),("40","60","F")):
        tag=str(0 if q==2 else q)+("F" if d=="F" else "D")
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
            zone,depths,job=check.request(key,code,check.cut)
            assert z==zone
            hits=list(range(u,8,2**(l-1)))
            size=sum(not counts(z,t,0,tag)[-1] for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not size and order[-(1+z):]==[70,210][:1+z]
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if len(depths)>1:assert size==6 and depths==(1,2) and (l,u)==(1,0)
            if z:assert size in (0,len(hits))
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
