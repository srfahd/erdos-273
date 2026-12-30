"""Arithmetic of the exposure bound and elementary checks for the frozen grids."""
from itertools import product, combinations
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

T={10,28,30,40,42,60,70,100,150,210}
P={126,240,600}
S={112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600}
M=25200
assert len(T|P|S)==30 and lcm(*T,*P,*S)==M
assert all(all((m+1)%d for d in range(2,isqrt(m+1)+1)) for m in T|P|S)


def frozen():
    grid=list(product(range(5),range(7)))
    # Four projected cells on an even quarter. Fewer cells are easier.
    def works(cells):
        for x,y in combinations(range(5),2):
            rem=[c for r,c in cells if r not in (x,y)]
            if not rem or min(len(rem)-rem.count(c) for c in rem)<=1:return True
        return False
    assert all(works(g) for g in combinations(grid,4))
    # Two lift-column pairs on one unselected row in quarter 1.
    assert all(min(sum(r!=x for r,c in g) for x in range(5))<=1
               for g in combinations(grid,2))
    print("frozen",sum(1 for _ in combinations(grid,4)),sum(1 for _ in combinations(grid,2)))


def first(g,a,exposure=False):
    totals=[]
    for q in (1,3,0,2):
        j=1+q%2
        rows=[10,30]+[m for m,active in [(40,q==1),(60,q%2)] if active]
        F=100
        amounts={x:j+int(g in (set(rows)|{F})-{x})+a for x in rows}
        lifts=j*(1+int(g in rows)+a)
        if q==1 and not exposure:
            amounts[40]=max(amounts[40]+1,2*(a+1))
        n=sum(amounts.values())+lifts+int(g not in rows+[F])
        if exposure:
            assert a==0
            if q==1:n=max(n,4*3+max(3,lifts))+1
            if q%2==0:n=max(n,5)
        totals.append(n)
    return sum(totals)


def second(g,equal,a,exposure=False):
    options=[]
    for mask in range(16):
        B=[q for q in range(4) if (mask>>q)&1]
        if len(B)<2 or g==40 and 1 in B:continue
        if not equal and len(B)<3 and B!=[0,2]:continue
        if exposure:
            # 10 and 40 each have two columns for a common digit.
            n=(4+equal)*len(B)+sum(q%2==0 for q in B)+1+int(equal and 1 in B)
            if n==11:assert not equal and B==[0,2]
        elif not equal and g==40:
            assert {0,2}<=set(B)
            n=11*(1+a)
        else:
            n=3*(2+a)+(1+equal)*2+a+2*(1+a)
        options.append(n)
    return min(options)


def totals():
    for a in range(17):
        sp=4*(1+a)+len(S)-1-a
        tests=[]
        for g,equal in product((40,60,100),range(2)):
            n=first(g,a)+second(g,equal,a)+sp
            if a:assert n>=64+27*a
            else:
                n=first(g,0,True)+second(g,equal,0,True)+sp
                if n==67:assert g==40 and not equal
                assert n>=67
            tests.append(n)
        if a in (0,1,2,11):print("absent",a,"before exchange",*tests)
    # Multisets of loads in six available columns.
    def loads(n,k,cap):
        if k==1:
            if n<=cap:yield (n,)
            return
        for y in range(min(n,cap)+1):
            for rest in loads(n-y,k-1,y):
                yield (y,*rest)
    size=len(S|P)
    distributions=list(loads(size,6,size))
    assert min(max(x) for x in distributions)==4
    assert all(size-max(x)+2<=size-1 for x in distributions)
    print("loads up to permutation",len(distributions),"smallest maximum",4)


if __name__=="__main__":
    frozen()
    totals()
    print("PASS")
