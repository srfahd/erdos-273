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
from exterior60V.audit import direct
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    q,path=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    binary[280]=binary[420]=(2,0)
    assert code[-4] in (0,2) and path=="X"
    binary[112]=(16,2*code[-4])
    binary[250]=(2,int(code[-3]=="small"))
    zones={m:{0} for m in (30,60,150)}
    zones[270]={1,3,5}
    zones[330]=zones[378]={4}
    assert code[-5]=="B" and code[-7] in ("P","R")
    zones.update({m:{4} for m in (42,66,126,210)})
    binary[240]=(2,0)
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))}
        if m==280 and code[-7]=="P":expected={r for r in expected if r%4}
        if m==462 and code[-7]=="R":expected={r for r in expected if r%6!=4}
        assert actual==expected
        n+=g
    return n




@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=parity.counts(z,t,j,tag[:3])
    active=(3*j+z-1-3*int(tag[4]))%27==0
    if (2*t-2*int(tag[5]))%16==0:b+=1
    if active and b<4:b+=1
    code=check.code_for(tag)
    assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True,"B")
    return a,b,c,s,omit,"B"


def normalize(p):
    # Permute the two nonzero thirds and the ninths of the target third.
    def image(j):
        q,x=divmod(j,3)
        return 3*((q-p//3)%3 if x==p%3 else q)+(2*x%3 if p%3==2 else x)
    assert image(p)==int(p%3!=0)
    assert {image(j) for j in range(9)}==set(range(9))
    for j in range(9):
        assert (image(j)%3==0)==(j%3==0)
        assert image(j)%3==image(j%3)%3
    return image(p)


def run():
    check.install()
    print("ninths",[normalize(p) for p in range(9)])
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    images=Counter()
    for q in range(4):
        for i in range(0,8,2):
            def shift(k):
                if k%2:return k
                return k^(q if not q%2 else i%4)^(i&4)
            assert shift(1)==1 and shift(3)==3
            assert set(map(shift,range(8)))==set(range(8))
            assert all(shift(k^4)==shift(k)^4 and shift(k)%2==k%2 for k in range(8))
            images[shift(q)%4,shift(i)]+=1
    assert set(images)=={(0,0),(0,2),(1,0),(3,0)}
    print("binary placements",sorted(images.items()))
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    clips=Counter()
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
