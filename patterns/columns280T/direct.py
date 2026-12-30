"""Direct prefix integration for the shared digit with two or three columns."""
from collections import Counter
from functools import cache
from math import lcm

from .prices import price
from kernel import A,J,S,area,depth,mixed
from row270.sieve import histogram

if not __debug__:
    raise RuntimeError("Enable assertions")


def direct(req,group):
    # Evaluate each prefix before rounding on the actual names.
    absent,depths,job=req
    shape,caps,order,bands=job
    assert 7*(1000-caps[1])>=len(group)*1000
    assert depths==(2,)
    factor=lcm(*(x.denominator for line in bands for x in line))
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
                 for s in {0,V,*[v[i] for i,j in types]}
                 for t in {0,W,*[w[j] for i,j in types]})

    @cache
    def heights(N):
        return tuple((s,t,sum(n*a for n,a in zip(N,coefs))) for s,t,coefs in grid)

    @cache
    def loss(x,y,N):
        if N == zero:
            return max(0,x)*W + max(0,y)*V
        return max(x*t+y*s+u for s,t,u in heights(N))

    @cache
    def active_lengths(single,count,g):
        spare = max(0, u[0]-L-single)
        lengths = []
        # First use the shared digit, then shorten ordinary target intervals.
        for copies in [g]+[1]*count:
            spend = min(unit,spare)
            lengths.extend([unit-spend]*copies)
            spare -= spend
        ends = sorted({0,unit,*lengths})
        return tuple((b-a, sum(t>a for t in lengths)) for a,b in zip(ends,ends[1:]))

    skip=set(group)|set(absent)
    costs = Counter()
    for (a,b), (mass,_) in histogram(shape,A,J).items():
        if not mass:
            continue
        assert a>=1 and b>=1
        H=int(factor*bands[int(b==1)][min(a,4)-1])
        assert 0<=L*H<=factor*widths[0]
        for m in group:
            assert mixed[m][0]<=a and mixed[m][1]<=b
        copies=(len(group),)
        for g in copies:
            ranks = range(len(widths))
            x = [V-v[0]+g*v[1]*(k>=2) for k in ranks]
            y = [W-w[0]]*len(widths)
            N = [zero]*len(widths)
            single = count = last = 0
            for m in (None,*order):
                if m in skip:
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
                             for amount,n in active_lengths(single,count,g))
                # Rank zero at 5 contains only labels coprime to 5.
                value=factor*value-H*L*loss(x[0],y[0],N[0])
                assert value>=last
                costs[70 if m is None else m] += (mass//len(copies))*(value-last)
                last = value
    den=area*L*V*W*factor
    exact={m:(S*costs[m]+den-1)//den for m in mixed}
    out=price(req,group)
    diffs=Counter(out[m]-exact[m] for m in mixed)
    assert diffs=={0:517},diffs
    return diffs
