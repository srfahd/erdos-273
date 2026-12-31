"""Recompute regional caps and the coefficients without any mark from J."""
from collections import Counter
from fractions import Fraction as Q
if __package__:
    from . import check
else:
    import check
from supportX60V import audit as old
from octQ0 import audit as octets
if not __debug__:raise RuntimeError("Enable assertions")


def physical(z,t,j,tag):
    a,b,c,s,omit,stage=old.counts(z,t,j,tag)
    assert c==1+z+int(t%4==int(tag[0])) and stage=="B"
    code=check.code_for(tag)
    assert check.position(z,t,j,0,code[14:])==(a-8,b,0,s,omit,True,"A")
    return a,b,0,s,omit,"A"


def audit():
    check.install()
    octets.geometry=old.previous.geometry
    octets.check=check.t
    octets.direct=old.direct
    nkeys=npoints=nres=0
    assert check.M%144==0
    for (tag,cert),(prev,original) in zip(check.weights(),check.m.weights(),strict=True):
        assert tag==prev
        code=check.code_for(tag)
        octets.counts=lambda z,t,j,slot:physical(z,t,j,tag)
        keys=[]
        totals=Counter()
        for (k,v),(origin,w) in zip(cert,original,strict=True):
            assert v==w
            if k[0]!="p":
                assert k==origin
                continue
            keys.append((k,v))
            _,z,l,u,d,e,f,order=k
            assert k[:-1]==origin[:-1]
            assert sorted(order)==sorted(check.core.mixed)
            keep=[n for n in origin[-1] if n not in check.J]
            assert [n for n in order if n not in check.J]==keep
            tail=[70] if z==0 and l>1 and u%2 else []
            assert order[-len(check.J)-len(tail):]==list(check.J)+tail
            npoints+=octets.compare(z,l,u,(d,e,f),code)
            for x in range(z%3,144,3):
                if x%2!=z//3:continue
                if z<2 and x%2**l!=2*u:continue
                totals[x]+=v*Q(1000,1000-d)*Q(1000,1000-f)
        caps=check.capacities(keys)
        for x in range(check.M):
            assert totals[x%144]==caps[x%144]
        nres+=check.M
        nkeys+=len(keys)
    print("tests",nkeys,"physical cells with multiplicity",npoints)
    print("residue capacities",nres)
    print("PASS")


if __name__=="__main__":audit()
