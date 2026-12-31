"""Reconstruct the physical marks and compressed lengths."""
import sys
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
extended="--more" in sys.argv
if extended:
    if __package__:
        from . import more as check
    else:
        import more as check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-2];q,path=tag[:2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    binary[250]=(2,int(path in "DV"))
    if path in "XD":zones[270]={1,3,5}
    if '_' in tag:
        for i in (112,240):binary[i]=(2,0)
        for i in (330,336,378):zones[i]={4}
    if extended:zones[198]={4}
    if path!="D":
        n=int(tag[2:5])
        if n in (112,240):binary[n]=(2,1)
        else:zones[n]=set(range(6))-{4}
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
    if tag[1]=='X':dest[250]=(0,0)
    if '_' in tag:dest[378]=(0,1+3*int(tag[-1]))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),int(z==1 and '_' in tag)
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,mark=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and 2*r<=1
    assert a<800 and (z or d<=a)
    U=min(Q(1),Q(1000-a,1000-d))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b-z))
    Z=min(W,w*(11-c-mark))
    assert Y>=r and Z>=w
    target=max(v/5,v-max(0,d-a)*v/200) if z else 4*v/5
    assert 0<target<=v<=U
    def area(x,h7,h11):
        lo,li,lw,lz=(Q(1),Q(1),W-h11,Z-h11) if h7==1 else (V-h7,Y-h7,W-h11,Z-h11)
        if h11==1:lw=lz=Q(1)
        return (x-v)*lo*lw+(v-target)*lo*lz+target*li*lz
    widths={}
    for i,j,k in octets.bits:
        if i:val=(Q(1) if j else (V-r)/(1-r))*(Q(1) if k else (W-w)/(1-w))
        else:
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-w)
            val=max(0,area(U-v,1 if j else r,1 if k else w))/den
        widths[i,j,k]=val
    pure=area(U,0,0)
    credit=(U-v)*(1-W)*(1-V)+(v-target)*(1-Z)*(1-V)
    credit+=target*((1-W)*(1-Y)+(W-Z)*(1-V))
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def run():
    check.install()
    tags=Counter()
    for q,r in product(range(4),range(3)):
        def flip(t):
            return t^2 if q==2 and t%2==0 else t
        assert flip(1)==1 and flip(3)==3
        assert all((i-j)%d==0 if (flip(i)-flip(j))%d==0 else (i-j)%d!=0
                   for i,j,d in product(range(16),range(16),(2,4,8,16)))
        h=str(flip(q))
        if not extended:tags[h+'D']+=1
        for mode in 'XV':
            for n in ((396,462) if extended else (112,240,330,336,378,198)):
                tag=h+mode+str(n)
                if not extended and (h!="0" or n!=198):
                    tags[tag]+=1
                    continue
                for u in range(9):
                    def move(j):
                        row=(j%3-r)%3
                        if (u-r)%3==2:row=(-row)%3
                        return 3*((j//3-u//3)%3)+row
                    assert move(r)%3==0 and move(u) in (0,1)
                    assert all((i-j)%d==0 if (move(i)-move(j))%d==0 else (i-j)%d!=0
                               for i,j,d in product(range(9),range(9),(3,9)))
                    tags[tag+'_'+str(move(u))]+=1
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"tags",len(tags))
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
            zone,job=check.request(key,code,check.cut)
            assert z==zone
            support[z]+=1
            if z==0:
                v=Q(200,1000-d)
                assert 3*v+v/5==4*(4*v/5)
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(("more-" if extended else "")+mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,b,c,r in rows]
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
        assert all(int(r)>0 for t,n,b,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
