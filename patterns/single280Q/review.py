"""Reintegrate the three compulsory targets and clipped eighths directly."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from cross3C import review as previous
from kernel import A,J,S,area,depth,mixed
from row270.sieve import histogram


def triple(req):
    # Compute each prefix integral independently, using only unsigned grid cells.
    shape, caps, order, bands = req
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

    group = (70,210,280)
    costs = Counter()
    for (a,b), (mass,_) in histogram(shape,A,J).items():
        if not mass:
            continue
        assert a>=3 and b>=1
        # Apply the strip discount directly to the part of rank zero,
        # since it contains precisely the restrictions prime to 5.
        widths[0]=L-u[1]-L*bands[int(b==1)][min(a,4)-1]
        assert widths[0]>=0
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
    return {m:ceil(S*costs[m]/Q(scale)) for m in order}


def run():
    assert sys.argv[3:]==['--signed']
    check.install()
    clips=Counter()
    groups=Counter()
    seen=set()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for key,v in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            flag,req=check.request(key,code,check.cut)
            width,fixed,(region,depths,job)=req
            assert z==region
            ts=range(u,16,2**(l-1))
            same=z==1 and all(t%4==int(tag[8]) for t in ts)
            assert bool(flag)==(tag[-1]=='S' and same and d>208 and 7*e<=4000)
            if flag:
                groups['tests']+=1
                if req not in seen:
                    assert not width and depths==(1,)
                    direct=triple(job)
                    assert check.price((flag,req))==direct
                    groups['prices']+=len(direct)
                    groups['distinct']+=1
                    seen.add(req)
            if z:continue
            active=sum(t%2==0 for t in ts)
            assert sum(Q(1,3*2**max(l,k)) for k in depths)/max(1,len(depths))==Q(active,96)
            if l>=3 and u%4==1 or l==4 and u==7:
                assert width==88 and not depths
                assert fixed==(10,30,240 if u==7 else 40,60,100,150,250)
                index=(l,u,d,e,f,tuple(order),req)
                if index not in seen:
                    clips.update(previous.integrate(key,req))
                    seen.add(index)
            else:assert not width and not fixed
    print('clipped prices',sum(clips.values()),'rounding',sorted(clips.items()))
    print('grouped',sorted(groups.items()))
    print('PASS')


if __name__=='__main__':run()
