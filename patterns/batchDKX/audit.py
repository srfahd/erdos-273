"""Verify the high, pure and intersection coefficients and both price clips."""
from fractions import Fraction as Q
from functools import cache
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import export as check
else:
    import export as check
from supportDKX import audit as base
from supportDKX import review
stats=base.stats


def weights():
    old=dict(check.m.weights())
    with gzip.open(check.here/"weights.gz") as stream:new=json.load(stream)
    assert len(new)==26 and set(new)<=set(check.parents())
    for tag in check.parents():
        yield tag,old[check.parent(tag)]
        if tag in new:yield tag,new[tag]


@cache
def counts(z,t,j,tag):
    a,b,c,omit=base.counts(z,t,j,check.parent(tag))
    s,r=map(int,tag[5:])
    if check.parent(tag)[5]=="9" and (2*t-2*s)%32==0:c+=1
    if z and (2*t-2*r)%16==0:b+=1
    assert b<=5 and c<=6
    result=a,b,c,omit
    assert result==check.position(z,t,j,0,check.code_for(tag)[14:])
    return result


def run():
    check.install()
    base.prior.check=check
    octets=base.octets
    octets.geometry=base.digits.previous.geometry
    octets.check=check.t
    octets.direct=base.prior.direct
    n=0
    for tag,cert in weights():
        code=check.code_for(tag)
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        keys=[key for key,w in cert if key[0]=="p"]
        n+=1
        stats["tests"]+=len(keys)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            caps=d,e,f
            stats["cells"]+=octets.compare(z,l,u,caps,code)
            if z:continue
            w,fixed,(region,depths,job)=check.request(key,code,check.cut)
            assert region==0 and bool(depths)==(u%2==0)
            if l>=3 and u%4==1:single=40
            elif l==4 and u==3:single=240
            else:
                assert not w
                continue
            assert w==88 and fixed==(10,30,single,60,100,150,250)
            assert not depths and order[-1]==70
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    a,_,_,omit=counts(z,t,j,tag)
                    assert a+8==888 and omit
            bands,high,pure=check.factors(z,l,u,caps,code)
            B,H,P,_=check.t.envelope(z,l,u,caps,code)
            assert bands==B and pure==P and set(high)==set(H)
            for ((x,y,r),k,o),value in high.items():
                target=H[(1,y,r),k,o]
                assert value==target*(1 if x else -Q(88,800-d))
            stats["prefix "+str(single)]+=1
    assert n==62
    print("comparisons",n)
    for k,n in sorted(stats.items()):print(k,n)
    print("PASS")


if __name__=="__main__":
    run()
    check.weights=weights
    review.check=check
    review.run()
