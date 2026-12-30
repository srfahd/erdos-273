"""Independent mixed support, order and threshold checks, with repricing samples."""
from itertools import product
from math import gcd,isqrt
from fractions import Fraction
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def audit():
    core=check.core
    raw={}
    for powers in product(range(1,21),range(13),range(9),range(8),range(6)):
        a,b,c,d,e=powers
        if c+d+e:
            m=2**a*3**b*5**c*7**d*11**e
            if m<=10**6 and all((m+1)%p for p in range(2,isqrt(m+1)+1)):
                raw[m]=powers
    assert raw==core.mixed and len(raw)==517
    physical={10,22,28,30,40,42,60,66,70,88,100}
    assert sorted(set(raw)-physical)==check.free and len(check.free)==506
    codes=check.t.overrides()
    cuts=set(check.t.cuts)
    assert len(cuts)==35 and len(check.t.tags)==8
    regions=records=moves=stays=0
    for cut in sorted(cuts):
        certs=check.t.certs(cut,codes)
        for tag in check.t.tags:
            code=check.t.prev.code_for(tag)
            assert core.allowed is check.t.allowed
            for m in check.free:
                g=gcd(m,144)
                targets={r for r in range(g) if core.allowed(m,r,code,None,cut)}
                assert targets==({0,4} if m in (150,210) else set(range(g)))
                regions+=g
            keys=[k for k,v in certs[tag] if k[0]=="p"]
            for k in keys:
                _,z,l,u,*rest=k
                shape,caps,order,bands=core.request(k,code,cut)
                assert order==tuple(k[-1]) and len(order)==len(raw) and set(order)==raw.keys()
                assert all(0<=H<=1-Fraction(200,1000-caps[0]) for row in bands for H in row)
                assert set(core.geometry(z,l,u,cut)[1]).isdisjoint(raw)
                records+=1
            if int(tag,2)==sorted(cuts).index(cut)%8:
                # Sample the original order at one test per geometry.
                # Remove all 504 unrestricted labels by postponing them.
                shape,caps,order,bands=core.request(keys[0],code,cut)
                prices=core.task((shape,caps,order,bands))
                first=physical|{150,210}
                shifted=tuple(m for m in order if m in first)+tuple(m for m in order if m not in first)
                after=core.task((shape,caps,shifted,bands))
                for m in first:
                    assert after[m]<=prices[m]
                    moves+=after[m]<prices[m]
                    stays+=after[m]==prices[m]
    print("mixed",len(raw),"ordinary",len(check.free),"addresses",regions,"orders",records)
    print("repriced increments",moves+stays,"strict decreases",moves)
    print("PASS")


if __name__=="__main__":
    assert sys.argv[1:]==["--signed"]
    audit()
