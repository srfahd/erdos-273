"""Finite accounting checks for the exposure bound at the two remaining digits."""
from itertools import product
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

T = {10, 28, 30, 40, 42, 60, 70, 100, 150, 210}
D = {126, 240, 600, 112, 180, 280, 336, 400, 420, 630, 700, 1008,
     1050, 1200, 1800, 2520, 2800, 4200, 6300, 12600}
M = 25200
assert len(T)==10 and len(D)==20 and T.isdisjoint(D)
assert lcm(*T,*D)==M
assert all(all((d+1)%p for p in range(2,isqrt(d+1)+1)) for d in T|D)
assert 126 in D and 180 in D and 20-2<=len(D-{126,180})
for z,col in product((3,5),range(7)):
    residues={x%126 for x in range(z,M,6) if x%7!=col}
    assert len(residues)==18<20

def eighths(a):
    # Row counts at 10 and 40. Retain one possible witnessing eighth
    # after any a erasures, plus one private point of 40 in each eighth.
    least=[]
    for both in (False,True):
        total=0
        for is40 in (False,True):
            pairs=product(range(a+4), repeat=2)
            if is40:
                pairs=((x,y) for x,y in pairs if min(x,y)>a)
            if both:
                total+=min(x+y for x,y in pairs if min(x,y)>=3 and x-2+y-2>a)
            else:
                total+=min(x+y for x,y in pairs if x>=3+a)
        least.append(total)
    assert min(least)==7+3*a
    return min(least)

def lifts(a,fifth):
    # Each lift needs two pairs if all counts on F lie on those lifts.
    # Otherwise one extra residue is available outside both lifts.
    costs=[]
    for free in range(1+fifth):
        need=2-free
        costs.append(min(x+y+free for x,y in product(range(a+3),repeat=2)
                         if min(x,y)>=a+need))
    return min(costs)

def even(a,fifth):
    # w counts residues outside the three sets U_x. Counts w>=3 cannot
    # improve on w=2, since the test with the column of 28 still applies.
    costs=[]
    for w in range(3):
        lower=min(n for n in range(1,a+4)
                  if n-a+(not fifth)>=2 and n-a-1+w>=2)
        costs.append(3*lower+w)
    return min(costs)

print("digit quarter1 quarter3 each-even R0 min-E")
for fifth in (False, True):
    for a in range(18):
        one=eighths(a)+2*(3+a)+lifts(a,fifth)
        three=3*(3+a)+lifts(a,fifth)
        side=even(a,fifth)
        first=one+three+2*side
        bound=first+13+6*a+max(21,20+3*a)
        assert one==17+7*a-fifth and three==13+5*a-fifth
        assert side==5+3*a+2*fifth and first==40+18*a+2*fifth
        assert bound==max(74,73+27*a)+2*fifth
        if not a:
            print("F" if fifth else "60",one,three,side,first,bound)
print("checked 36 combinations of digit and absence count")
print("PASS")
