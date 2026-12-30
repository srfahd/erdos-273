"""Reconstruct the physical marks with 270 by 30 and full ternary support of 70."""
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
from even250FV.audit import direct as previous_cell
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    q,path,i=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),250:(2,int(path=="3"))}
    binary[112]=(16,0)
    zones={m:{0} for m in (30,60,150,270)}
    binary.update({m:(2,0) for m in (240,280,420)})
    zones.update({m:{4} for m in (42,66,126,210,330,378)})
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
          60:(2,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0),
          270:(0,0)}
    if tag[1]!='3':dest[250]=(0,0)
    if tag[2]!="9":dest[112]=(2*int(tag[2]),0)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    duplicate=270 in active and 40 in active
    dropped=(tag[1]=="W" and (40 in active or 270 in active)) or (tag[1]=="S" and 60 in active)
    if dropped:active.remove(250)
    if duplicate:active.remove(270)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),8*int(dropped)+200*int(duplicate),False,t%2,tag
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    if not z or entry[-1][1]=="W":return previous_cell(z,caps,entry)
    a,b,c,s,omit,odd,tag=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    U,V,W=[min(Q(1),y) for y in (Q(1000-a,1000-d),(7-b)*r,(11-c)*w)]
    R=min(Q(1),(5-b)*r)
    L=min(Q(1),(10-c)*w)
    if d<=208+40*odd:T=v*(24-5*odd)/25
    else:T=max(v/5,v-max(0,d-a)*v/200)
    assert 0<T<=v<=U and not omit
    # Nest the 7 event inside the 11 event to maximize the residual
    # product. Use the signed extension in the zero rank of 5.
    def full(x,y,p,h,k):return (x-v)*y*h+(v-T)*y*k+T*p*k
    pure=full(U,V,R,W,L)
    widths={}
    for i,j,k in octets.bits:
        y,p=(1,1) if j else ((V-r)/(1-r),(R-r)/(1-r))
        h,g=(1,1) if k else ((W-w)/(1-w),(L-w)/(1-w))
        widths[i,j,k]=y*h if i else max(Q(),full(U-v,y,p,h,g)/(1-v))
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    clips=Counter()
    support=Counter()
    expected=[]
    cases=Counter()
    # Digits 10,30,40,60,F correspond to 0,1,2,3,4.
    # Inside F choose lifts 4 for 150 and 9 for 100. In the 112 field,
    # use 9 for a nominal small destination.
    for p,i,j,e in product(range(125),range(3),range(9),(0,2,4,6)):
        if p%5!=4 or p%25 in (4,9):continue
        path="N"
        if path=="S":assert p%5 in (0,1,3) or p%25 in (4,9)
        def image(t):return t if t%2 else t^e
        assert image(e)==0 and image(1)==1 and image(3)==3
        assert {image(t) for t in range(8)}==set(range(8))
        for t in range(8):
            assert image(t)%2==t%2 and image(t^4)==image(t)^4
        cases["3"+path+"0"]+=1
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
            w,(zone,r,job)=check.request(key,code,check.cut)
            if z==0 and l>=3 and u%4==1:
                assert w==(112 if tag[1]=="N" else 120)
                clips[w]+=1
                caps=d,e,f
                bands,H,pure=check.factors(z,l,u,caps,code)
                orig,weights,bound,_=check.t.envelope(z,l,u,caps,code)
                assert (bands,pure)==(orig,bound)
                for (bits,k,h),value in H.items():
                    i,x,y=bits
                    ratio=Q(1) if x else min(Q(1),Q(5000,6000-7*e))
                    g=weights[(1,x,y),k,h]*ratio
                    assert value==(g if i else (w-200)*g/(800-d))
            else:assert not w
            assert z==zone and l>=2
            support[z,r]+=1
            for t in range(u,8,2**(l-1)):
                cells=[counts(z,t,j,tag) for j in range(9)]
                assert not any(row[4] for row in cells)
                odd=t%2
                low=200+8*(tag[1]!="3" and not(not z and odd and tag[1]=="S"))+240*(not z)+odd*(40+200*(not z))
                assert min(row[0] for row in cells)>=low
                short=(5*(t%2+1-z)+int(tag[1]=="N") if d<=low else 0)
                assert r==short
                for k5 in {x[2] for x in check.core.mixed.values()}-{0}:
                    for side in (min,max):
                        a=Q(1,5**k5)
                        assert 20*side(a,Q(25-r,125))==(20-r)*side(a,Q(1,5))+r*side(a,Q(1,25))
        expected.append((tag,len(keys)))
    print("clipped",sorted(clips.items()))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,*g,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,*g,r in rows))
        assert all(int(x)+int(y)+min(map(int,g))==int(r)>0 for t,n,x,y,*g,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
