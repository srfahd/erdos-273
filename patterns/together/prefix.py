"""Exact rank split for every grouped test and prefix integration for each strip type."""
from collections import Counter
from functools import cache
from math import lcm

if __package__:
    from . import check,price
else:
    import check,price
from kernel import A,J,S,area,depth,mixed
from row270.sieve import histogram

if not __debug__:
    raise RuntimeError("Enable assertions")


def direct(req):
    # On a strip crossed by the shortened support, split its measure
    # directly before rounding, without modifying a mixed-label depth.
    absent,depths,job=req
    shape,caps,order,bands=job
    assert absent==(150,) and order[-1]==150 and 7*(1000-caps[1])>=2000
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

    group = (70,210,150)
    costs = Counter()
    for (a,b), (mass,_) in histogram(shape,A,J).items():
        if not mass:
            continue
        assert a>=1 and b>=1
        H=int(factor*bands[int(b==1)][min(a,4)-1])
        assert 0<=L*H<=factor*widths[0]
        if len(depths)==2:
            assert depths==(1,2)
            copies=(1,2) if a==1 else (2,)
        else:
            copies=(1+int(a>=depths[0]),)
        assert mass%len(copies)==0
        for g in copies:
            ranks = range(len(widths))
            x = [V-v[0]+g*v[1]*(k>=2) for k in ranks]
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
                             for amount,n in active_lengths(single,count,g))
                # Rank zero at 5 contains only labels coprime to 5.
                value=factor*value-H*L*loss(x[0],y[0],N[0])
                assert value>=last
                costs[70 if m is None else m] += (mass//len(copies))*(value-last)
                last = value
    den=area*L*V*W*factor
    exact={m:(S*costs[m]+den-1)//den for m in mixed}
    out=price.price(req)
    diffs=Counter(out[m]-exact[m] for m in mixed)
    assert min(diffs)>=0 and max(diffs)<len(depths),diffs
    return diffs


def split(req,length):
    # All grouped requests. Recompute the rank intersections from the
    # actual number of eighths retained by the test. Route the two parts
    # through the ordinary and paired kernels with 210 absent and present,
    # combining raw integer totals before any rounding.
    import sys
    from ctypes import c_int,c_int64
    from fractions import Fraction as Q
    from pairedFast import accel
    from loss0100 import fast
    absent,depths,job=req
    shape,caps,order,bands=job
    assert absent==(150,) and order[-1]==150
    order=(70,210)+tuple(m for m in order if m not in (70,210))
    hist=histogram(shape,A,J)
    pieces=[[],[]]
    for (a,b),(n,_) in hist.items():
        lo=Q(1,2**(a+1)) if a<A else 0
        hi=Q(1,2**a)
        part=(min(hi,max(lo,Q(length,16)))-lo)/(hi-lo)
        assert 0<=part<=1
        for g,share in enumerate((1-part,part)):
            if not share:continue
            mass=n*share
            assert mass.denominator==1
            pieces[g].append((a,b,int(mass),mass*bands[b==1][min(4,a)-1]))
    scale=lcm(*(x.denominator for piece in pieces for a,b,n,x in piece))
    assert scale<=2000
    assert sum(n for a,b,n,x in pieces[1])*16==length*area//3
    total=Counter()
    for g,method in enumerate((fast.price,accel._pair)):
        if not pieces[g]:continue
        def label(m):
            a,b,k,i,j=mixed[m]
            if m==150 or m==210 and not g:a=99
            return a,b,k,i,j
        labels=(c_int*(5*len(order)))(*(v for m in order for v in label(m)))
        ev=(c_int64*(4*len(pieces[g])))(*(
            v for a,b,n,x in pieces[g] for v in (a,b,n*scale,int(x*scale))))
        totals=(c_int64*(2*len(order)))()
        assert method(*caps,labels,len(pieces[g]),ev,totals)==0
        raw=bytes(totals)
        for i,m in enumerate(order):
            total[m]+=int.from_bytes(raw[16*i:16*i+16],sys.byteorder,signed=True)
    den=area*scale
    for p,d,t in zip((5,7,11),depth,caps):
        den*=p**d*(1000-t)
    out=price.price(req)
    diffs=Counter(out[m]-(S*total[m]+den-1)//den for m in mixed)
    assert min(diffs)>=0 and max(diffs)<len(depths),diffs
    return diffs


def run(weights):
    check.install()
    uses=Counter()
    diffs=Counter()
    seen=set()
    samples={}
    for tag,cert in weights.items():
        code=check.code_for(tag)
        for key,w in cert:
            if key[0]!="p":continue
            req=check.prev.request(key,code,check.cut)
            absent,depths,job=req
            if 210 in absent or not price.paired(job[1][1]):continue
            _,z,l,u,*rest=key
            x=[t%4 in code[-1] for t in range(u,8,2**(l-1))]
            assert z==1 and any(x)
            expected=(1,2) if l==1 else (2,) if all(x) else (3,)
            assert depths==expected
            uses["full" if all(x) else "mixed"]+=1
            # One request per test depth and retained length is also
            # integrated directly with no native pair-price calculation.
            samples.setdefault((l,sum(x)),req)
            if (req,sum(x)) in seen:continue
            seen.add((req,sum(x)))
            diffs+=split(req,sum(x))
    print("full",uses["full"],"mixed",uses["mixed"],"distinct",len(seen),flush=True)
    print("split exact",diffs[0],"rounded up by one",diffs[1],flush=True)
    direct_diffs=Counter()
    for key in sorted(samples):
        direct_diffs+=direct(samples[key])
    print("prefix samples by depth and retained eighths",sorted(samples))
    print("prefix exact",direct_diffs[0],"rounded up by one",direct_diffs[1])
    print("PASS")


if __name__=="__main__":
    weights=check.certificates()
    check.validate(weights)
    run(weights)
