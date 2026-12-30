"""Check the capacity and address counts for the three sizes of Z."""
from itertools import combinations
from exposed import M,P,S
if not __debug__:
    raise RuntimeError("Enable assertions")

D=P|S
assert len(D)==20
for z in (3,5):
    values=range(z,M,6)
    for c in range(7):
        assert len({x%126 for x in values if x%7!=c})==18
print("capacity at 126",18)

for n,k in ((21,1),(22,1),(22,2)):
    count=0
    for chosen in combinations(sorted(D),k):
        fixed=set(chosen)
        if {126,336}<=fixed:
            assert 112 not in fixed and 336%112==0
            fixed=fixed-{336}|{112}
        free=D-fixed
        assert len(free)==20-k
        assert free & {126,336}
        assert free & {126,180,240,600}
        saving=(len(free)+5)//6
        repair=69-n-36-9
        assert len(free)-saving+repair<=len(free)-1
        count+=1
    print("Z",n,"fixed",k,"choices",count,"saving",saving,"repair",repair)

# If G is the row of 40 the only possible two-quarter sets avoid quarter 1.
for b in combinations((0,2,3),2):
    # For equal digits each contributes at least five private residues.
    private=1+sum(5+(q%2==0) for q in b) # include 40 in quarter 1
    assert private+(3 in b)>12
    print("B",*b,"private with 40",private)
print("PASS")
