"""Reconstruct the physical marks at 240 with 270 by 30."""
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
    tag=code[14]
    binary[240]=(16,2*int(tag[0]))
    zones[240]={0}
    if tag=="0O":binary[352]=(16,6)
    table={}
    for line in (check.prev.here/"support.txt").read_text().splitlines():
        if line[0].isdigit():
            m,d,*rest=map(int,line.split())
            assert 24%d==0
            table[m]={x for x in range(144) if x%d in rest}
    assert len(table)==82
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))
                  and t in table.get(m,range(144))}
        assert actual==expected and actual
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(6,0),100:(2,0),126:(0,1),150:(0,0),
          270:(0,0),250:(0,0),112:(0,0),240:(2*int(tag[0]),0)}
    if tag=="0O":dest[352]=(6,0)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    removed=set()
    if 270 in active and (40 in active or (240 in active and tag[1]=="D")):
        removed.add(270)
    if 240 in active and tag[1]=="F":removed.update({150,250})
    assert removed<=active
    low=[gcd(m,385**3) for m in active-removed]
    total=sum(1000//w for w in low if w%5==0)
    credit=sum(1000//gcd(m,385**3) for m in removed)
    result=total,low.count(7),low.count(11),credit,False,t%2,"3N0"
    assert result==check.position(z,t,j,0,code[14:])
    return result


@cache
def direct(z,caps,entry):
    if not z:
        a,b,c,s,omit,odd,tag=entry
        d,e,f=caps
        if a<1000:
            return previous_cell(z,caps,entry)
        assert a==1088 and not s and not omit and d<=800
        result=1-Q(200,1000-d),(Q(),)*8,Q(),Q(a-1000,1000-d)
        assert result==check.cell(z,caps,*entry)
        return result[0],dict.fromkeys(octets.bits,Q()),*result[2:]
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
    for e,d in product((0,2,3,4,6,7),"DSF"):
        # D=40, S=60, O=unrestricted. S on H is the residual case.
        rep={6:2,7:3}.get(e,e)
        if rep in (0,3):d="O"
        if d=="S":continue
        cases[str(rep)+d]+=1
        for t in range(16):
            for j,z in product(range(9),range(2)):
                counts(z,t,j,str(rep)+d)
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
                assert w==(112 if code[-2][1]=="N" else 120)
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
                low=200+8*(code[-2][1]!="3" and not(not z and odd and code[-2][1]=="S"))+240*(not z)+odd*(40+200*(not z))
                assert min(row[0] for row in cells)>=low
                short=(5*(t%2+1-z)+int(code[-2][1]=="N") if d<=low else 0)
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
        assert all(not g and int(x)+int(y)==int(r)>0 for t,n,x,y,*g,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
