"""Independent CRT, band, overlap and support checks in the common-digit cases."""
from collections import Counter
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from small280V import audit as parity
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    q,path=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    binary[280]=binary[420]=(2,0)
    assert code[-4]==8 and path=="X"
    binary[250]=(2,int(code[-3]=="small"))
    zones={m:{0} for m in (30,60,150)}
    zones[270]={1,3,5}
    zones[330]={0,1,2,3,5} if code[-5]=="A" else {4}
    if code[-5]=="B":zones[378]={0,1,2,3,5}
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
def direct(z,caps,entry):
    a,b,c,s,omit,stage=entry
    if not z or stage=="A":
        result=parity.direct(z,caps,entry[:-1])
        H,widths,pure,credit=result
    else:
        d,e,f=caps
        v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
        U,V,W=[min(Q(1),y) for y in (Q(1000-a,1000-d),(7-b)*r,(11-c)*w)]
        R=min(Q(1),(5-b)*r)
        L=min(Q(1),(10-c)*w)
        T=max(v/5,v-max(0,d-a)*v/200)
        assert 0<T<=v<=U and not omit and 2*r<=1
        # Nest the 7 event inside the 11 event to bound the residual product.
        def full(x,y,p,h,k):return (x-v)*y*h+(v-T)*y*k+T*p*k
        H=1-U
        pure=full(U,V,R,W,L)
        widths={}
        for i,j,k in octets.bits:
            y,p=(1,1) if j else ((V-r)/(1-r),(R-r)/(1-r))
            h,g=(1,1) if k else ((W-w)/(1-w),(L-w)/(1-w))
            widths[i,j,k]=y*h if i else max(Q(),full(U-v,y,p,h,g)/(1-v))
        credit=Q()
    assert check.cell(z,caps,a-a%40,b,c,s,omit,a%40==8,stage)==(
        H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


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
    for tag,cert in check.weights():
        code=check.code_for(tag)
        assert code[0]!=code[1]
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:(*parity.counts(z,t,j,tag[:3]),tag[-1])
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
                assert fixed==(10,30,40,60,100,150)+(250,)*(tag[2]=="L")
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
            size=sum(not parity.counts(z,t,0,tag[:3])[-1] for t in hits)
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
        assert expected==[(t,int(n)) for t,n,r in rows]
        print(mode,min((int(r),t) for t,n,r in rows))
        assert all(int(r)>0 for t,n,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
