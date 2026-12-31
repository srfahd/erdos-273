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
    q,path,omit=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    binary[250]=(2,0)
    zones[270]={0}
    if path!="A":
        binary[280]=(2,0)
        zones[420]=zones[240]={0,4}
        zones[336]=zones[378]={4}
        zones[330]={0,1,2,3,5}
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
    dest[270]=dest[250]=(0,0)
    if tag[1] in "01":dest[378]=(0,1+3*int(tag[1]))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    if t%4==int(tag[-1]):active.discard(150)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),int(100 in active and (z==1 or 150 in active))
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,lost=entry
    if not z:
        from cut100W.audit import direct as left
        return left(z,caps,entry+(0,0,0))
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and 2*r<=1
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b-z))
    ordinary=max(v/5,v-max(0,d-a)*v/200)
    target=max(v/5,Q(5-lost,5)*v-max(0,d-a)*v/200)
    credit=(1-W)*((U-ordinary)*(1-V)+ordinary*(1-Y))
    credit+=W*(ordinary-target)*(V-Y)
    widths={}
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-v-target)*(V-r)+target*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        widths[i,j,k]=xy if k else xy*(W-w)/(1-w)
    pure=((M-target)*V+target*Y)*W
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def run():
    check.install()
    tags=Counter()
    for q,r,s in product(range(4),range(3),(0,2,3)):
        def flip(t):
            return t^2 if (s==2 or s==3 and q==2) and t%2==0 else t
        assert flip(1)==1 and flip(3)==3
        assert all((i-j)%d==0 if (flip(i)-flip(j))%d==0 else (i-j)%d!=0
                   for i,j,d in product(range(16),range(16),(2,4,8,16)))
        tags[str(flip(q))+"A"+str(flip(s))]+=1
        for u in range(9):
            def move(j):
                row=(j%3-r)%3
                if (u-r)%3==2:row=(-row)%3
                return 3*((j//3-u//3)%3)+row
            assert move(r)%3==0 and move(u) in (0,1)
            assert all((i-j)%d==0 if (move(i)-move(j))%d==0 else (i-j)%d!=0
                       for i,j,d in product(range(9),range(9),(3,9)))
            tags[str(flip(q))+"01"[move(u)]+str(flip(s))]+=1
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"tags",sorted(tags.items()))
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
            size=sum(z or t%4!=int(tag[-1]) for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not size and order[-1]==150
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert z==0 and ((depths,l,u) in (((1,2),1,0),((3,),2,int(tag[-1])%2)))
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,b,c,r in rows]
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
        assert all(int(r)>0 and (t[1]=="A" or int(r)==int(b)+int(c)) for t,n,b,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
