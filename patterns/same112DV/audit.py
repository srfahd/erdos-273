"""Reconstruct the physical marks and admissible addresses when 250 is small."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from markSmall60V import check as base
Q=check.Q


def directions(code):
    q,path=code[-2]
    h=code[-4]
    assert code[-3]=='small'
    assert path in 'BCDF' and q in '03' and (h==0 or (h==2 and q=='0'))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),112:(16,2*h),250:(2,1),
            240:(2,0),280:(2,0),420:(2,0)}
    zones={m:{0} for m in (30,60,150)}
    zones[270]={4} if path in "BC" else {0}
    zones.update({m:{4} for m in (42,66,126,210,330,378)})
    table={}
    for line in (base.here/'support.txt').read_text().splitlines()[3:-1]:
        m,d,*rest=map(int,line.split())
        assert m not in table and 24%d==0 and m%d==0
        table[m]=d,set(rest)
    assert len(table)==39 and table[336]==(12,{4})
    binary[336]=(16,2*h)
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        d,R=table.get(m,(1,{0}))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6)) and t%d in R}
        assert actual==expected and actual,(m,code,actual,expected)
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    q,path=code[-2]
    h=code[-4]
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(2*int(q),0),100:(2,0),126:(0,1),150:(0,0),
          70:(0,0),210:(0,1),270:(0,0),112:(2*h,0),330:(0,1),336:(2*h,1)}
    if path in "BC":dest[270]=(0,1+3*(path=="C"))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    dropped=set()
    if 270 in active:
        if path=="D" and 40 in active:dropped={270}
        if path=="F" and 40 not in active:dropped=active&{100,150}
    if 60 in active:active.remove(70)
    low=[gcd(m,385**3) for m in active-dropped]
    assert low.count(55)==z and low.count(35)==(0 if 60 in active else 1+z)
    assert low.count(7)<=5 and low.count(11)+low.count(55)<=10
    if low.count(7)+low.count(35)>6:
        assert {28,42,70,112,126,210,336}<=active and z==1
    total=sum(1000//w for w in low if w in (5,25))
    s=sum(1000//gcd(m,125) for m in dropped)
    result=total,low.count(7),low.count(11),s,60 in active
    a,b,c,s,omit,large=check.position(z,t,j,0,code[14:])
    assert not large and result==(a,b,c,s,omit),(tag,z,t,j,result,(a,b,c,s,omit,large))
    return result


@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and (not z or 2*r<=1)
    M=max(Q(),min(Q(1),Q(1000-a,1000-d)))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    # Truncate the residual width below at a single cylinder of 7.
    # This gives one effective target when b=5 and two in the other
    # region-1 cells. The mixed calculation still uses both targets.
    Y=max(r,min(V,r*(7-b-(0 if omit else 1+z))))
    L=min(W,w*(11-c-z))
    T=min(v,max(v/5,Q(200+a-d,1000-d)))
    assert not z or (not omit and 0<T<=v<=M and not s)
    # Nest the first interval on 7 inside the 11 event. At positive
    # ranks of 5 both corrections are discarded. At rank zero combine
    # the three terms, including any negative part, before clipping.
    def product_bound(x,y,p,h,k):
        return (x-v)*y*h+(v-T)*y*k+T*p*k
    widths={}
    for i,j,k in octets.bits:
        y,p=(1,1) if j else ((V-r)/(1-r),(Y-r)/(1-r))
        h,o=(1,1) if k else ((W-w)/(1-w),(L-w)/(1-w))
        value=y*h if i else max(Q(),product_bound(U-v,y,p,h,o)/(1-v))
        widths[i,j,k]=value if M else Q()
    if M<v:assert omit and not z
    pure=product_bound(M,V,Y,W,L)
    credit=Q(max(0,a+s-d)-max(0,a-d)+max(0,a-1000),1000-d)
    assert check.cell(z,caps,a,b,c,s,omit,False)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
    return 1-U,widths,pure,credit


def placements():
    cases=Counter()
    for q,h,d,i,j in product((0,2,3),range(0,8,2),'BCDF6',range(3),range(9)):
        # Put 88 on quarter 0 when it is on 0 or 2. In that case the
        # two even quarters of 112 need separate representatives.
        shift=q if not q%2 else h%4
        def image(t):
            r=t^shift if not t%2 else t
            if (h^shift)>=4 and r%4==(h^shift)%4:r^=4
            return r
        assert image(q)%4==(q if q%2 else 0)
        assert image(h)==0 or (image(h)==2 and not q%2)
        assert {image(t) for t in range(8)}==set(range(8))
        for t in range(8):
            assert image(t)%2==t%2 and image(t^4)==image(t)^4
        # In B and C normalize 270 and 126 in the same progression.
        # Otherwise normalize them independently.
        if d in "BC":
            if (d=="B")!=(j%3==i):continue
            u=(i+1)%3 if d=="B" else j%3
            order=(i,u,3-i-u)
            def perm(t):return order.index(t%3)+3*((t//3-j//3)%3)
            assert perm(j)==int(d=="C") and not perm(i)%3
            assert set(map(perm,range(9)))==set(range(9))
        path="D" if d=="6" else d
        cases[str(image(q)%4)+path+"S"+str(image(h))]+=1
    return cases


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    clips=Counter()
    grouped=Counter()
    cases=placements()
    weights=dict(check.weights())
    assert set(cases)==set(weights)
    print("placements",sorted(cases.items()))
    for tag,cert in weights.items():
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
            w,fixed,(zone,depths,job)=check.request(key,code,check.cut)
            if not z and l>=3 and u%4==1:
                assert w==80
                clips[w]+=1
                assert fixed==(10,30,40,60,100,150)+(270,)*(code[-2][1] in "DF")
                assert not depths and order[-1]==70
                bands,H,pure=check.factors(z,l,u,(d,e,f),code)
                orig,weights0,bound,_=check.t.envelope(z,l,u,(d,e,f),code)
                assert (bands,pure)==(orig,bound)
                for (bits,k,h),value in H.items():
                    i,x,y=bits
                    g=weights0[(1,x,y),k,h]
                    assert value==(g if i else -w*g/(800-d))
            else:assert not w and not fixed
            assert z==zone
            hits=list(range(u,8,2**(l-1)))
            size=sum(not counts(z,t,0,tag)[-1] for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not z and not size and order[-1]==70
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert size==4 and depths==(2,) and (l,u)==(1,0)
            if z:
                assert size==len(hits) and depths==(1,)
                assert 7*(1000-e)>=2000
                for t in range(u,16,2**(l-1)):
                    for j in range(9):grouped[counts(z,t,j,tag)[1]]+=1
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("clips",sorted(clips.items()))
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    print("paired cells by compulsory count",sorted(grouped.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r) for t,n,x,y,r in rows)
        assert {t for t,n,x,y,r in rows if int(r)<=0}=={"0BS2","0CS2","0DS2"}
    print("PASS")


if __name__=="__main__":
    run()
