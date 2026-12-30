"""Common-digit prices with full binary and ternary support on a test."""
from functools import lru_cache
from group420.bundle import special
from row270.sieve import A,J,histogram
from kernel import mixed
if not __debug__:
    raise RuntimeError("Enable assertions")


@lru_cache(maxsize=256)
def price(req,group):
    from low112T.check import base
    if group==(70,210):
        assert req[0]==(150,) and base.paired(req[2][1][1])
        return base.price(req)

    absent,depths,(shape,caps,order,bands)=req
    assert group[0]==70 and len(group)==len(set(group)) in (2,3)
    assert set(group)<={70,210,280,420}
    assert 7*(1000-caps[1])>=1000*len(group)
    assert absent==((150,) if 210 in group else (210,))
    assert depths==(2,) and order[-1:]==absent
    # In a test on the quarter of 280, all four labels have identical
    # eligibility. On a half use the original names.
    swap={}
    if 280 in group:
        m=210 if 420 in group else 420
        swap={280:m,m:280}
    kernel=tuple(sorted(swap.get(m,m) for m in group))
    assert kernel in ((70,420),(70,210,420))
    for (a,b),(n,_) in histogram(shape,A,J).items():
        if not n:continue
        assert a>=2 and b>=1
        for m in set(group)|set(swap):
            x,y,*kind=mixed[m]
            assert x<=a and y<=b and kind==[1,1,0]
    perm=tuple(swap.get(m,m) for m in order)
    row=special((shape,caps,perm,bands),kernel)
    return {m:0 if m in absent else row[swap.get(m,m)] for m in order}
