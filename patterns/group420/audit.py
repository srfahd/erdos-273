"""Verify the physical widths and independently integrate every triple price."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

import check
from kernel import A, J, S, area, depth, mixed
from row270.sieve import histogram

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()


@cache
def physical(z, q, j, caps):
    # Direct projections of the compulsory labels on the binary and ternary axes.
    residues = {10:0, 22:0, 28:0, 30:0, 40:2, 42:4, 60:10, 66:4,
                70:0, 100:2, 126:10, 150:0, 210:4, 250:0, 420:4}
    active = {m for m, r in residues.items() if (2*q-r) % gcd(m,16) == 0
              and (z+3*j-r) % gcd(m,27) == 0}
    targets = len(active & {70, 210, 420})
    free = 5 - len(active & {10, 30, 40, 60})
    single = active - {70, 210, 420}
    a, b, c = [sum((Q(1,gcd(m,p**3)) for m in single if m%p == 0), Q())
               for p in (5,7,11)]
    d, e, f = (Q(v,1000) for v in caps)
    v = Q(1,5)/(1-d)
    width = lambda k: max(Q(1,7)/(1-e),min(1,(1-b-Q(k,7))/(1-e)))
    M = max(v, min(1,(1-a)/(1-d)))
    # Put as much as possible on free digits other than the common one.
    other = min(M,(free-1)*v)
    charge = M*width(0) - (other*width(0) + (M-other)*width(targets))
    out = (1-M, 1-width(0), max(0,(c-f)/(1-f)), charge, Q())
    assert out == check.physical(z,q,j,caps,(1,0))


def triple(req):
    # Compute each prefix integral independently, using only unsigned grid cells.
    shape, caps, order, bands = req
    assert bands == ((0,)*4,)*2
    sizes = [p**d for p,d in zip((5,7,11), depth)]
    L,V,W = [(1000-c)*t for c,t in zip(caps,sizes)]
    def marks(p,d):
        return [1000*p**(d-k) for k in range(d+1)]+[0]
    u,v,w = [marks(p,d) for p,d in zip((5,7,11),depth)]
    widths = [L-u[1]]+[u[k]-u[k+1] for k in range(1,len(u)-1)]
    unit = widths[1]
    types = sorted({(i,j) for a,b,k,i,j in mixed.values() if i and j})
    zero = (0,)*len(types)
    grid = tuple((s,t,tuple(min(s,v[i])*min(t,w[j]) for i,j in types))
                 for s in {0,V,*v[1:]} for t in {0,W,*w[1:]})

    @cache
    def loss(x,y,N):
        if N == zero:
            return max(0,x)*W + max(0,y)*V
        return max(x*t+y*s+sum(n*a for n,a in zip(N,coefs)) for s,t,coefs in grid)

    @cache
    def active_lengths(single,count):
        spare = max(0, u[0]-L-single)
        lengths = []
        # First use the shared digit, then shorten ordinary target intervals.
        for copies in [3]+[1]*count:
            spend = min(unit,spare)
            lengths.extend([unit-spend]*copies)
            spare -= spend
        ends = sorted({0,unit,*lengths})
        return tuple((b-a, sum(t>a for t in lengths)) for a,b in zip(ends,ends[1:]))

    group = (70,210,420)
    costs = Counter()
    for (a,b), (mass,_) in histogram(shape,A,J).items():
        if not mass:
            continue
        assert a>=2 and b>=1
        ranks = range(len(widths))
        x = [V-v[0]+3*v[1]*(k>=2) for k in ranks]
        y = [W-w[0]]*len(widths)
        N = [zero]*len(widths)
        single = count = last = 0
        for m in (None,*order):
            if m in group:
                continue
            if m is not None:
                a0,b0,k,i,j = mixed[m]
                if a0>a or b0>b:
                    continue
                if not i+j:
                    single += u[k]
                else:
                    for h in range(k,len(widths)):
                        if h==1 and k==i==1 and j==0:
                            count += 1
                        elif i*j:
                            N[h] = tuple(n+int(t==(i,j)) for t,n in zip(types,N[h]))
                        elif i:
                            x[h] += v[i]
                        else:
                            y[h] += w[j]
            value = max(0,single+L-u[0])*V*W
            value += sum(widths[h]*loss(x[h],y[h],N[h]) for h in ranks if h!=1)
            value += sum(amount*loss(x[1]+n*v[1],y[1],N[1])
                         for amount,n in active_lengths(single,count))
            assert value>=last
            costs[70 if m is None else m] += mass*(value-last)
            last = value
    scale = area*L*V*W
    result = {m:(S*costs[m]+scale-1)//scale for m in mixed}
    assert result == check.prices((req,group))


code = (*check.prod.base[:7], 1, 0)
counts = Counter()
cells = 0
cert = json.load(gzip.open(check.here/"10.gz"))
for key, weight in cert:
    counts[key[0]] += 1
    if key[0] != "p":
        continue
    _,z,level,r,d,e,f,order = key
    qs = range(r,8,2**(level-1))
    if z<2:
        for q,j in product(qs,range(9)):
            physical(z,q,j,(d,e,f))
            cells += 1
    req, group = check.request(key,code,"555T")
    if group:
        assert z==1 and group[:2]==(70,210)
        assert e*7 <= (7-len(group))*1000
    if len(group)==3:
        assert all(q%2==0 for q in qs)
        assert d==368
        triple(req)
    counts["group_"+str(len(group))]+=1
print("records", sorted(counts.items()))
print("physical",cells,"triple prices",len(mixed)*counts["group_3"])
for mode in ("fast","signed"):
    header, row = (check.here/(mode+".txt")).read_text().splitlines()
    tag,n,s,t,margin = row.split()
    assert tag=="10" and int(margin)>0
    assert (int(n),int(s),int(t)) == (counts["p"],counts["group_2"],counts["group_3"])
    print(mode,margin)
print("PASS")
