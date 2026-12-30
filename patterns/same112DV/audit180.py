"""Independent CRT check of the additional singleton and all physical bands."""
from functools import cache
from math import gcd
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import dual180 as dual
    from . import audit as previous
else:
    import dual180 as dual
    import audit as previous
base=dual.m
octets=previous.octets
from quarterDistinctV.audit import geometry


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=previous.counts(z,t,j,tag)
    # Take the unique residue in [0,864) for this sixteenth and ninth.
    x=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    hit=x%gcd(180,864)==0
    assert hit==(z==0 and t%2==0 and j%3==0)
    if hit:a+=200
    assert not s
    entry=a,b,c,s,omit
    code=dual.code_for(tag)
    assert (*entry,False)==dual.position(z,t,j,0,code[14:])
    return entry


def run():
    dual.install()
    octets.geometry=geometry
    octets.check=base.t
    octets.direct=previous.direct
    certs=dict(base.weights())
    for tag in dual.tags:
        code=dual.code_for(tag)
        assert code[0]!=code[1] and code[-4:]==(2,"small",tag[:2],"111")
        # No additional positional restriction is imported from supportBC.
        projections=previous.directions(code)
        for n in set(base.core.mixed)|set(base.core.domain(base.cut)[0][1]):
            actual={r for r in range(gcd(n,144)) if dual.allowed(n,r,code,None,base.cut)}
            if n==180:assert actual=={0,12,24}
            else:assert actual=={r for r in range(gcd(n,144)) if base.allowed(n,r,code,None,base.cut)}
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in certs[tag] if k[0]=="p"]
        cells=active=clips=0
        for key in keys:
            _,z,l,u,d,e,f,order=key
            caps=d,e,f
            cells+=octets.compare(z,l,u,caps,code)
            if z>=2:continue
            if z==0:
                active+=sum(1 for t in range(u,16,2**(l-1)) for j in range(9)
                            if counts(z,t,j,tag)[0]==640)
            if not z and l>=3 and u%4==1:
                clips+=1
                w,fixed,(zone,depths,job)=base.request(key,code,base.cut)
                assert w==80 and fixed==(10,30,40,60,100,150)
                assert not depths and order[-1]==70
                _,H,_=base.factors(z,l,u,caps,code)
                _,W,_,_=base.t.envelope(z,l,u,caps,code)
                for (bits,k,h),value in H.items():
                    i,x,y=bits
                    g=W[(1,x,y),k,h]
                    assert value==(g if i else -w*g/(800-d))
        assert active
        print(tag,len(keys),projections,cells,active,clips)
    print("PASS")


if __name__=="__main__":
    print("case tests projections cells active180 clips")
    run()
