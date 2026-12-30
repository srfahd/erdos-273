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
    binary[280]=binary[420]=(2,0)
    assert code[-4]==9 and code[-3]=="large"
    binary[112]=(2,1)
    if code[-3] in ("large","small"):binary[250]=(2,int(code[-3]=="small"))
    zones={m:{0} for m in (30,60,150)}
    zones[270]={1,3,5} if path=="X" else ({4} if path in "BC" else {0})
    zones.update({m:{4} for m in (42,66,126,210)})
    if code[-5]!=-1:
        assert 0<=code[-5]<9 and q=="0"
        binary[240]=(2,0)
        zones[330]=zones[378]={4}
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))}
        if m==420:expected={r for r in expected if r%6!=2 and (r%6 or r%4==0)}
        assert actual==expected and actual,(m,code,actual,expected)
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    q,path=code[-2]
    stage=len(tag)==5
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(2*int(q),0),100:(2,0),126:(0,1),150:(0,0),
          70:(0,0),210:(0,1),270:(0,0),112:(1,0),250:(0,0)}
    if stage:
        dest[330]=(0,1)
        dest[378]=(0,1+3*int(tag[-1]))
    if path in "BC":dest[270]=(0,1+3*(path=="C"))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    dropped=set()
    if 270 in active:
        if path=="D" and 40 in active:dropped={270}
        if path=="F" and 40 not in active:dropped=active&{100,150}
    if 60 in active:active.remove(70)
    low=[gcd(m,385**3) for m in active-dropped]
    assert low.count(55)==z*stage and low.count(35)==(0 if 60 in active else 1+z)
    assert low.count(7)+low.count(35)<=6 and low.count(11)+low.count(55)<=10
    total=sum(1000//w for w in low if w in (5,25,125))
    s=sum(1000//gcd(m,125) for m in dropped)
    result=total,low.count(7),low.count(11),s,60 in active,stage
    a,b,c,s,omit,large,second=check.position(z,t,j,0,code[14:])
    assert large and result==(a+8,b,c,s,omit,second),(tag,z,t,j,result,(a,b,c,s,omit,large))
    return result


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,second=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and (not z or 2*r<=1)
    M=max(Q(),min(Q(1),Q(1000-a,1000-d)))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(7-b-(0 if omit else 1+z)))
    L=min(W,w*(11-c-z*second))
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
    assert check.cell(z,caps,a-8,b,c,s,omit,True,second)==(1-U,tuple(widths[k] for k in octets.bits),pure,credit)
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
    clips=Counter()

    for q,z,j,d in product(range(4),range(2),range(9),("40","60","F")):
        path=("D" if d!="F" else "F") if not z else ("C" if j%3 else "B")
        tag=str(0 if q==2 else q)+path+"L9"
        cases[tag]+=1
        if not q%2:
            for p in range(9):cases[tag+str(p)]+=1
    assert set(cases)==set(dict(check.weights()))
    print("placements",sorted(cases.items()))
    for tag,cert in check.weights():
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
                assert w==80+8*(tag[2]=="L")
                clips[w]+=1
                assert fixed==(10,30,40,60,100,150)+(250,)*(tag[2]=="L")+(270,)*(tag[1] in "DF")
                assert not depths and order[-1]==70
                bands,H,pure=check.factors(z,l,u,(d,e,f),code)
                orig,weights,bound,_=check.t.envelope(z,l,u,(d,e,f),code)
                assert (bands,pure)==(orig,bound)
                for (bits,k,h),value in H.items():
                    i,x,y=bits
                    g=weights[(1,x,y),k,h]
                    assert value==(g if i else -w*g/(800-d))
            else:assert not w and not fixed
            assert z==zone
            hits=list(range(u,8,2**(l-1)))
            size=sum(not counts(z,t,0,tag)[-2] for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not z and not size and order[-1]==70
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert size==4 and depths==(2,) and (l,u)==(1,0)
            if z:assert size in (0,len(hits))
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("clips",sorted(clips.items()))
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,*g,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,*g,r in rows))
        assert all(len(g)==(3 if t[0]=="0" else 6) and int(x)+int(y)+min(map(int,g),default=0)==int(r)>0 for t,n,x,y,*g,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
