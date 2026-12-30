"""Finite check of the reserves for one quarter of 150. Standard library only."""
from functools import cache
from itertools import product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

L=25200
groups=((400,1200),(180,1800),(280,420,700,1050,4200),
        (112,336,2800),(630,2520,6300,12600),(1008,))
sizes=tuple(map(len,groups))
S={m for group in groups for m in group}
critical={(0,0,3,3,4,1):(6,3,4),(0,1,2,3,4,1):(4,5,3)}


def addresses():
    assert len(S)==sum(sizes)==17
    fixed={4,6,10,12,16,18,28,30,36,40,42,60,70,72,88,96,100,108,
           126,150,162,192,210,240,256,486,600}
    assert not fixed&S
    admissible={d for d in range(4,L+1,2) if L%d==0 and
                all((d+1)%k for k in range(2,isqrt(d+1)+1))}
    assert admissible-fixed==S
    labels=0
    for group,step in zip(groups,(2,3,7,14,21,42),strict=True):
        for m in group:
            assert m in admissible and m//gcd(m,600)==step
            # The additive origin of the trace cancels from each comparison.
            for x,y in product(range(42),repeat=2):
                assert ((600*(x-y))%m==0)==((x-y)%step==0)
            labels+=1
    assert {tuple(i%p for p in (2,3,7)) for i in range(42)}==set(product(range(2),range(3),range(7)))
    assert len({600*i%28 for i in range(42)})==7
    print("admissible",labels,"ordered trace comparisons",labels*42**2)


def capacity(profile):
    b,t,w,a,c,n=profile
    if b==2:return 6
    u,v=2-b,3-t
    return min(6,w+a//u+c//v+int(n==1 and a%u==u-1 and c%v==v-1))


@cache
def ways(u,v,one_missing=False):
    # Covers of one residual rectangle by arbitrary whole strips and a point.
    # A full column from the third group is an additional option.
    cells=set(product(range(u),range(v)))
    if one_missing:cells.remove((0,0))
    offers={(1,0,0,0)}
    for rows in product((0,1),repeat=u):
        for cols in product((0,1),repeat=v):
            left=sum(not rows[i] and not cols[j] for i,j in cells)
            if left<=1:offers.add((0,sum(rows),sum(cols),left))
    return offers


@cache
def fills(u,v,columns,stock,exception=False):
    if not columns:return True
    for cost in ways(u,v,exception):
        tail=tuple(n-k for n,k in zip(stock,cost,strict=True))
        if min(tail)>=0 and fills(u,v,columns-1,tail):
            return True
    return False


def check():
    profiles=list(product(*(range(n+1) for n in sizes)))
    feasible=[]
    killers=[]
    for p in profiles:
        b,t,*remaining=p
        u,v=2-b,3-t
        value=max(k for k in range(7) if not u or fills(u,v,k,tuple(remaining)))
        assert value==capacity(p)
        (killers if value==6 else feasible).append(p)
    assert max(map(sum,feasible))==11
    assert {p for p in feasible if sum(p)==11}==set(critical)
    print("absence profiles",len(profiles),"passing the capacity test",len(feasible))
    for p,expected in critical.items():
        b,t,*remaining=p
        # The omitted point can be chosen arbitrarily by permuting the
        # two eighths, three thirds and six allowed digits. Leave its
        # eighth and third outside the b and t strips.
        assert fills(2-b,3-t,6,tuple(remaining),True)
        costs=[]
        for i in range(3):
            new=tuple(x+int(j==i) for j,x in enumerate(p))
            assert sum(new)==12 and max(x-y for x,y in zip(new,sizes))<=0
            jobs=min(sum(h) for h in killers if all(x<=y for x,y in zip(h,new)))
            costs.append(jobs)
        assert tuple(13-c for c in costs)==expected
        scale=tuple(x-y for x,y in zip(sizes,p))
        total=sum(i*j for i,j in zip(expected,scale))
        print("absent",p,"jobs",tuple(costs),"minimum private",expected,"sum",total)
    print("PASS")


if __name__=="__main__":
    addresses()
    check()
