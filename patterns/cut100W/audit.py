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
    q,path,slot,z420,h420,y198,h396,y396=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    for n in (250,280):binary[n]=(2,0)
    zones[270]={0}
    zones[330]={4}
    for n,a in ((198,y198),(396,h396),(378,slot)):
        if a!="9":zones[n]=set(range(6))-{4} if a=="X" else {4}
    if h396 in "01":binary[396]=(4,2*int(h396))
    zones[420]={0,4} if z420=="9" else {4*int(z420)}
    if h420!="9":binary[420]=(4,2*int(h420))
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6)) and (m!=420 or t%12!=6)}
        assert actual==expected
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    q,path,slot,z420,h420,y198,h396,y396=tag
    dest[270]=dest[250]=(0,0)
    if slot in "01":dest[378]=(0,1+3*int(slot))
    if y198 in "012":dest[198]=(0,1+3*int(y198))
    if h396 in "01":dest[396]=(2*int(h396),1+3*int(y396))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    s=0
    k=int(100 in active and (z==1 or 40 not in active))
    if 270 in active:
        if path=="6" and 60 in active:s=200
        if path=="F" and 40 not in active:s=40
        if path=="G":
            k=4
            if 100 in active and 40 not in active:s=40
    if 40 in active and 150 in active:
        if path=="G" and 270 in active:active.remove(100)
        else:active.remove(150)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    hit420=int((z,t%2)==(int(z420),int(h420)))
    result=total-s,low.count(7),low.count(11),k,s,z,hit420
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    a,b,c,lost,s,mark,p=entry
    d,e,f=caps
    v,r,w=(Q(1000,h*(1000-cap)) for h,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and 2*r<=1
    U=min(Q(1),max(v,Q(1000-a,1000-d)))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b-z))
    Z=min(W,w*(11-c-mark))
    budget=max(0,d-a)*v/200
    ordinary=max(v/5,v-budget)
    one=max(v/5,Q(5-lost,5)*v-budget)
    two=max(v/5,v-max(0,budget-4*v/5))
    assert 0<one<=ordinary<=two<=v<=U
    inc=min(V,r*(7-b-int(b+1+z+p<=6 and p)))
    def area(x,h7,h11):
        first,second,base=V-Y,V-inc,V-h7
        out,inside=W-h11,Z-h11
        if h7==1:first=second=0;base=1
        if h11==1:out=inside=1
        return (x-v)*base*out+((v-two)*base+(two-one)*(base-second)+one*(base-first-second))*inside
    widths={}
    for i,j,k in octets.bits:
        if i:val=(Q(1) if j else (V-r)/(1-r))*(Q(1) if k else (W-w)/(1-w))
        else:
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-w)
            val=max(0,area(U-v,1 if j else r,1 if k else w))/den
        widths[i,j,k]=val
    pure=area(U,0,0)
    # Integrate the restored intervals one segment at a time.
    points=sorted(set((Q(),one,ordinary,two,v,U)))
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    for l,h in zip(points,points[1:]):
        B=lambda n:max(Q(),Q(1)-r*(7-n))
        base=b+p*int(h<=two)
        total=base+(1+z)*int(h<=ordinary)
        value=(1-W)*B(total)+(W-Z)*(1-V)*int(h<=v)
        if one<h<=ordinary:value+=W*(B(total)-B(base))
        credit+=(h-l)*value
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def orbits():
    tags=Counter()
    for q,d,arm in product(range(4),"6FG",("00","10","11")):
        x="0" if q==2 else str(q)
        for u,y,h,e in product(range(-1,9),range(-1,3),range(-1,2),range(3)):
            # Use 126 in third 0. Reflect 1 and 2 if necessary.
            if h<0 and e:continue
            if d=="6":tag=x+d+"999999"
            elif u<0:tag=x+d+"X99999"
            else:
                flip=next((v%3==2 for v in (u,y,e) if v>=0 and v%3),False)
                norm=lambda v:str((-v if flip else v)%3)
                tag=x+d+norm(u)
                if x=="1":tag+="99999"
                elif x=="0" or arm=="11" or d=="F" and arm=="10":tag+=arm+"999"
                elif y<0:tag+=arm+"X99"
                elif arm=="00":tag+=arm+norm(y)+"99"
                elif h<0:tag+=arm+norm(y)+"X9"
                else:tag+=arm+norm(y)+str(h)+norm(e)
            tags[tag]+=1
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"tags",len(tags),"lists",len(set(check.sources.values())))


def run():
    check.install()
    orbits()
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
            size=sum(z or t%4!=1 for t in hits)
            support[z,depths]+=1
            if depths==(99,):
                assert z and l>=2 and tag[5]!=tag[7] and tag[6] in "01"
                assert all(t%2==int(tag[6]) for t in hits)
                assert sum(str(j%3) in (tag[5],tag[7]) for j in range(9))==6
            elif not depths:
                assert not size and order[-1]==150
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert z==0 and ((depths,l,u) in (((1,2),1,0),((3,),2,1)))
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,b,c,r in rows]
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
        assert all(int(r)==int(b)+int(c)>0 for t,n,b,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
