"""Exact integer prices for the simultaneous pair (70,210).

install(first) accelerates grouped requests without changing the existing
ordinary evaluator. Build grouped.so from grouped.cpp before importing.
"""

from ctypes import CDLL, POINTER, c_int, c_int64
from fractions import Fraction as Q
from functools import cache
from math import lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loss0100.occupancy import A, J, losses, histogram, mixed
from kernel import depth, S, area

assert (A,J,depth,len(mixed)) == (15,9,[7,6,5],517)
assert area==2**A*3**J and S==10**16
assert mixed[70]==(1,0,1,1,0) and mixed[210]==(1,1,1,1,0)
assert {(i,j) for a,b,k,i,j in mixed.values() if i and j}=={
    (i,j) for i in (1,2,3) for j in (1,2,3)}
for m,(a,b,k,i,j) in mixed.items():
    assert 0<=k<=7 and 0<=i<=6 and 0<=j<=5 and i+j+k>0
    assert (k==0)==(m%5!=0)

_pair = CDLL(str(here/"grouped.so")).price
_pair.argtypes = [c_int,c_int,c_int,POINTER(c_int),c_int,POINTER(c_int64),POINTER(c_int64)]
_pair.restype = c_int


@cache
def events(shape,bands):
    rows = [(a,b,n,Q(n)*bands[int(b==1)][min(a,4)-1])
            for (a,b),(n,_) in histogram(shape,A,J).items()]
    scale = lcm(*(x.denominator for _,_,_,x in rows))
    assert 1<=scale<=2000 and 0<sum(n for _,_,n,_ in rows)<=area
    data = []
    for a,b,n,x in rows:
        assert 1<=a<=A and 1<=b<=J and 0<=x<=n and (scale*x).denominator==1
        data.extend((a,b,n*scale,int(x*scale)))
    return scale,(c_int64*len(data))(*data)


def task(req):
    shape,caps,order,bands = req
    assert len(caps)==3 and all(type(d)==int and 0<=p*d<=1000*(p-1)
                                for p,d in zip((5,7,11),caps))
    assert 7*(1000-caps[1])>=2000
    assert len(bands)==2 and all(len(row)==4 for row in bands)
    assert all(type(x) in (int,Q) and 0<=x<=losses(caps[0])[4] for row in bands for x in row)
    assert len(order)==len(mixed) and set(order)==mixed.keys()
    order = (70,210)+tuple(m for m in order if m not in (70,210))
    labels = (c_int*(5*len(order)))(*(v for m in order for v in mixed[m]))
    scale,ev = events(shape,bands)
    totals = (c_int64*(2*len(order)))()
    if _pair(*caps,labels,len(ev)//4,ev,totals):
        raise ArithmeticError("Invalid grouped request")
    den = area*scale*78125*117649*161051
    for d in caps:
        den *= 1000-d
    raw = bytes(totals)
    ans = {}
    for i,m in enumerate(order):
        value = int.from_bytes(raw[16*i:16*i+16],sys.byteorder,signed=True)
        assert value>=0
        ans[m] = (value*S+den-1)//den
    assert ans[210]==0
    return ans


def install(first):
    """Replace only the grouped dispatch of common555D.check.price."""
    ordinary = first.price

    @cache
    def paired(original):
        return task(original)

    def price(req):
        original,grouped = req
        assert type(grouped) is bool
        return paired(original) if grouped else ordinary(req)

    def clear():
        ordinary.cache_clear()
        paired.cache_clear()

    price.cache_clear = clear
    first.price = price
