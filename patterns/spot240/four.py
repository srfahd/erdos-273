"""Separate exact binary rank three and rank at least four in fast mode."""
from copy import copy
from functools import cache
from row270 import sieve


@cache
def split(shape):
    p=copy(sieve.accelerated(shape))
    idx=[(a,b) for a in range(1,sieve.A+1) for b in range(sieve.J+1)]
    p.f={None:p.f[None]}
    assert len(p.f[None])==len(idx)
    for band in range(2):
        for strip in range(4):
            p.f[band,strip]=[n if (int(b==1),min(a-1,3))==(band,strip) else 0
                             for n,(a,b) in zip(p.f[None],idx)]
    assert all(n==sum(row[k] for tag,row in p.f.items() if tag is not None)
               for k,n in enumerate(p.f[None]))
    return p


def accelerate(req):
    shape,caps,order,D=req
    p=split(shape)
    delta=dict(zip((5,7,11),caps))
    gross=p.prices(None,delta,0,order)
    perm=sorted(order,key=lambda m:m%5==0)
    for r,line in enumerate(D):
        assert len(line)==4
        for j,d in enumerate(line):
            if not d:continue
            val=p.prices((r,j),delta,0,perm)
            for m in order:
                if m%5:
                    gross[m]-=max(0,val[m]-1)*d.numerator//d.denominator
                    assert gross[m]>=0
    return gross
