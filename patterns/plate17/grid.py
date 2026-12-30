"""Independent checks for the four second-test witnesses."""
from itertools import product,combinations
from math import gcd
if __package__:
    from . import check
else:
    import check
if not __debug__:
    raise RuntimeError("Enable assertions")
F,M,base=check.F,check.M,check.base
def low(m):
    return gcd(m,32*27)


def grid(m):
    return m//low(m) in (5,7,25,35)


def active(u,z):
    return frozenset((m,a) for m,a in z.items()
                     if grid(m) and u%low(m)==a%low(m))


def hit(t,g,m,a):
    return (t-a)%gcd(m,25)==(g-a)%gcd(m,7)==0


def board(u,acts):
    # There is one common lower and upper board for every moving assignment.
    non={m:a for m,a in base.items() if not grid(m)}
    upper=set()
    lower=set()
    for x in range(u,M,32*27):
        if check.covered(x,non):continue
        if x%check.L not in F and not check.covered(x,base):continue
        p=x%25,x%7
        upper.add(p)
        if x%11 not in range(3,10):
            lower.add(p)
    assert lower==upper
    occ={p:{m for m,a in acts if hit(*p,m,a)} for p in lower}
    assert all(occ.values())
    private={m:{p for p,v in occ.items() if v=={m}} for m,a in acts}
    assert all(private.values())
    return lower,private


def minimum(points,acts):
    r,t,b,k=[sum(m//low(m)==i for m,a in acts) for i in (5,7,25,35)]
    def test(R,T,B):
        return len({(a%5,c) for a,c in points if a%5 not in R and c not in T and a not in B})
    # Enlarging any chosen set cannot increase the residual count.
    cases=[test(*c) for c in product(combinations(range(5),r),
                                    combinations(range(7),t),combinations(range(25),b))]
    assert min(cases)==k
    return (r,t,b,k),len(cases),min(cases)


def run():
    addr=[check.crt(((32,1+2*q),(27,3+3*v))) for q,v in enumerate((0,3,1,4))]
    profiles=[set() for _ in addr]
    possible={m:set() for m in check.MOVING}
    count=0
    for z in check.assignments():
        assert all(a%11 in range(3,10) for m,a in z.items() if not grid(m))
        for m,a in z.items():possible[m].add(a)
        for u,S in zip(addr,profiles):
            S.add(active(u,base|z))
        count+=1
    print("assignments",count)
    for q,(u,S) in enumerate(zip(addr,profiles)):
        acts,=S
        labels={m for m,a in acts}
        assert labels==({10,42,70,210}|({28} if not q%2 else {100})|
                        ({40} if q==1 else set())|({280} if q==2 else set()))
        points,private=board(u,acts)
        spec,n,v=minimum(points,acts)
        print("quarter",q,"grid",len(points),"counts",spec,"tests",n,"minimum",v)
        print("private pairs",sorted((m,len(p)) for m,p in private.items()))
    # Check each fixed local class has a private residue in every assignment.
    for m,a in base.items():
        x=next(x for x in range(a,M,m)
               if x%6==3 and check.covered(x,base)=={m}
               and all(x%k not in options for k,options in possible.items()))
        print("fixed private",m,x)
    print("PASS")


if __name__=="__main__":
    run()
