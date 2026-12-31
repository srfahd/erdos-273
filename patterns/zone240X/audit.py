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
    binary[280]=(2,0)
    if code[-4]!=8:binary[112]=(2,1) if code[-4]==9 else (16,2*code[-4])
    if code[-3] in ("large","small"):binary[250]=(2,int(code[-3]=="small"))
    zones={m:{0} for m in (30,60,150)}
    zones[270]={1,3,5} if path=="X" else ({4} if path in "BC" else {0})
    zones.update({m:{4} for m in (42,66,126,210)})
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))}
        if m==420:expected={0,4,10}
        if m==336:expected={r for r in range(g) if r%12==4}
        if m==240:expected={r for r in range(g) if r%2}
        if m==330 or (m in (198,378,462) and code[14]=="B"):expected={r for r in range(g) if r%6==4}
        assert actual==expected
        n+=g
    return n


from small280V.audit import counts as old_counts
from even112DV.audit import direct as old_direct
from restore112DV.audit import coefficients


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,stage=entry
    assert stage=="B"
    if not z:
        result=old_direct(z,caps,(a,b,c,s,omit,True))
    else:
        H,v,p=coefficients(z,caps,a,b,c,0,True)
        result=H,dict(zip(octets.bits,v)),p,Q()
    H,V,p,x=result
    assert (H,tuple(V[i] for i in octets.bits),p,x)==check.cell(z,caps,a-8,b,c,s,omit,True,stage)
    return result


def counts(z,t,j,tag):
    a,b,c,s,omit=old_counts(z,t,j,tag[:4])
    assert (a-8,b,c,s,omit,True,'B')==check.position(z,t,j,0,check.code_for(tag)[14:])
    return a,b,c,s,omit,'B'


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
    for q,h,z,j,d in product(range(4),range(0,8,2),range(2),range(9),("40","60","F")):
        digit=("F" if d=="F" else "D") if not z else ("C" if j%3 else "B")
        swap=q==2 or (q%2 and h%4==2)
        def shift(k):return k^2 if swap and k%2==0 else k
        def image(k):return shift(k)^4 if shift(h)>=4 and shift(k)%4==shift(h)%4 else shift(k)
        assert image(1)%4==1 and image(q)%4 in (0,1,3)
        assert set(map(image,range(8)))==set(range(8))
        for k in range(8):
            assert image(k)%2==k%2 and image(k^4)==image(k)^4
        tag=str(image(q)%4)+digit+"L"+str(image(h))
        if tag[0]=="1" or (tag[0]=="0" and digit in "BC"):stages="T"
        elif tag[0]=="3" and digit in "BC" or tag[3]=="2":stages="PJ"
        else:stages="HJK"
        assert sorted(n for s in stages for n in check.subsets[s])==[240,396,400]
        for s in stages:cases[tag+s]+=1
    assert check.targets=={240:(6,5),396:(6,4),400:(2,0)}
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
        assert expected==[(t,int(n)) for t,n,x,y,*v,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,*v,r in rows))
        for t,n,x,y,*v,r in rows:
            assert len(v)==len(check.subsets[t[-1]])
            assert int(x)+int(y)+min(map(int,v))==int(r)>0
    print("PASS")


if __name__=="__main__":
    run()
