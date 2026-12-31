"""Reconstruct the physical counts and the compressed width of 70."""
from fractions import Fraction as Q
from functools import cache
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from digitX import audit as digits
from thirdX import audit as prior
from octQ0 import audit as octets
stats=digits.stats


@cache
def direct(z,caps,entry):
    a,b,c,omit=entry
    if z or a!=840:return prior.direct(z,caps,entry)
    assert omit
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    assert 0<max(v,r,w)<1
    selected=Q(1000-848,1000-d)
    assert 0<selected<v
    weights={(i,j,k):i*(1 if j else (V-r)/(1-r))*(1 if k else (W-w)/(1-w))
             for i,j,k in octets.bits}
    pure=selected*V*W
    assert check.cell(z,caps,*entry)==(1-v,tuple(weights[x] for x in octets.bits),pure,0)
    return 1-v,weights,pure,Q()


def addresses(tag,code):
    h,u=map(int,(tag[0],tag[3]))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*h),100:(4,2),112:(16,2*u),240:(2,0),250:(2,0),
            280:(4,0)}
    zones={n:{0} for n in (30,60,150)}
    zones.update({n:{4} for n in (42,66,126,210,330,378,462)})
    zones[198]={4}
    zones[270]={5}
    zones[336]={4}
    binary[336]=(4,0)
    zones[540]={0,4,5}
    zones[396]={4}
    binary[396]=(4,2*int(tag[4]))

    support={}
    for line in (check.source.here/"signed.txt").read_text().splitlines():
        if line.startswith("m "):continue
        row=line.split()
        if row[0].isdigit():
            n,d,*rest=map(int,row)
            support[n]=(d,set(rest))
    assert len(support)==14 and support[336]==(12,{0,4,5,10,11})
    for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(144,n)
        k,j=binary.get(n,(1,0))
        d,S=support.get(n,(1,{0}))
        desired={x%g for x in range(j,144,k) if x%6 in zones.get(n,range(6))
                 and x%d in S and (n!=420 or x%12 in (0,4,10))}
        if n==180:
            addr={"D":{0},"A":{11},"R":{6},"E":{4},"F":{10},"C":{4,5,6,10,11}}
            desired={x for x in desired if x%12 in addr[tag[5]]}
        if n==240:
            desired={v for v in desired if v%6==0 and (tag[6]=="9" or v%16==2*int(tag[6]))}
        if n==336 and tag[7]!="9":desired={v for v in desired if v%16==2*int(tag[7])}
        if n==352:
            desired={v for v in desired if v%8==2*h}
            if tag[:5]=="3XL01":desired={v for v in desired if v%16==6}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)},(tag,n,desired)
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,omit,s=digits.counts(z,t,j,tag[:-1]+"F")
    hit=not z and (2*t-2*int(tag[6]))%16==0
    assert s==40*hit
    if z and t%8==int(tag[7]):b=min(5,b+1)
    result=a+s,b,c,omit or hit
    assert result==check.position(z,t,j,0,check.code_for(tag)[14:])
    return result


def run():
    check.install()
    prior.check=check
    octets.geometry=digits.previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending={q+"XL"+i+h+d+str(v%16//2)+r for q,i in ("00","02","30")
             for h in "01" for d in "AD" for v in range(0,48,12)
             for r in ("0246" if q+h=="31" and v else "9")}
    assert len(pending)==66
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        addresses(tag,code)
        pending.remove(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            if z:continue
            w,fixed,(region,depths,job)=check.request(key,code,check.cut)
            assert region==0
            domain=range(u,8,2**(l-1))
            kept=[v for v in domain if v%2==0 and v!=int(tag[6])]
            assert bool(kept)==bool(depths)
            if not kept:
                assert job[2][-1]==70
                stats["omitted"]+=1
            else:
                assert sum(min(len(domain),2**(4-h)) for h in depths)==len(depths)*len(kept)
                if len(depths)==2:
                    assert len(kept)==3 and depths==(2,3)
                    stats["interpolations"]+=1
            if l>=3 and u%4==1:
                assert w==88 and fixed==(10,30,40,60,100,150,250)
                assert not depths and order[-1]==70
                stats["clipped"]+=1
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_,v in rows]
        assert all(int(b)+int(c)==int(v) for k,n,b,c,v in rows)
        margin=min(int(v) for k,n,*_,v in rows)
        print(mode,margin)
        assert margin>0
    print("PASS")


if __name__=="__main__":run()
