"""CRT checks at the common period of 4, 6, 70, 210, 280 and 420."""

from functools import cache
from itertools import permutations, product
from math import gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

period=lcm(4,6,70,210,280,420)
assert period==840
all_points=(1<<period)-1


@cache
def cls(m,a):
    assert period%m==0 and 0<=a<m
    return sum(1<<j for j in range(a,period,m))


def union(seq):
    mask=0
    for x in seq:
        mask |= x
    return mask


def trace(m,a,z):
    result=cls(m,a)&cls(6,z)
    assert result==cls(210,next(i for i in range(210) if i%m==a and i%6==z))
    return result


@cache
def witnesses(target,mods):
    addresses=[tuple(cls(m,j) for j in range(m) if cls(m,j)&target) for m in mods]
    covered=[]
    for mask in range(16):
        holes=union(target&cls(8,1+2*i) for i in range(4) if mask>>i&1)
        possible=[union(t) for t in product(*addresses) if holes&~union(t)==0]
        if mods==(280,):
            criterion=mask.bit_count()<=1
        elif mods==(420,):
            criterion=not mask&5 or not mask&10
        else:
            assert mods==(280,420)
            criterion=mask<15
        assert bool(possible)==criterion
        if possible:
            covered.append((holes,possible[0]))
    return covered


def main():
    for m in (70,210,280,420):
        assert all((m+1)%d for d in range(2,isqrt(m+1)+1))
    fixed=cls(4,0)|cls(6,1)
    n=0
    # All even 210 residues and odd 420 residues, including the inactive progression.
    for a in range(0,210,2):
        for b in range(1,420,2):
            D,F=cls(210,a),cls(420,b)
            shift=cls(420,a if a%4==2 else a+210)
            assert not (D|F)&~(fixed|shift|cls(210,b%210))
            n+=1
    print("even-to-odd exchanges",n)
    lifts=0
    for a in range(1,70,2):
        A=cls(70,a)
        for e in range(a,280,70):
            E=cls(280,e)
            assert A&cls(8,e%8)==E
            for b in range(280):
                if b%70==a:
                    continue
                B,F=cls(70,b%70),cls(280,b)
                assert not A&B and F&B==F
                # Minimal unchanged coverage when A is needed only on E.
                H=fixed|(all_points&~(E|F))
                assert H|B|E==all_points
                assert B&~(H|E)==F&~(H|A)
                lifts+=1
    print("disjoint quarter exchanges",lifts)
    totals=[0,0,0]
    # At the fixed parity the CRT coordinates at 5 and 7 only distinguish
    # the disjoint projections A and B. Use one representative for each.
    for r0,r1 in permutations((3,5)):
        A=cls(70,1)
        for z in (r0,0,4):
            d=3 if z==r0 else 0
            B=cls(70,d)
            D=trace(70,d,z)
            assert not A&B
            for mods in ((280,),(420,),(280,420)):
                options=[[0]+[cls(m,x) for x in range(d,m,70)] for m in mods]
                for old in product(*options):
                    lost=union(old)
                    assert not lost&~B
                    H=fixed|(all_points&~(A|D|lost))
                    assert H|A|D|lost==all_points
                    for j,r in enumerate((r0,r1)):
                        if j==1 and z==r0:
                            continue
                        target=trace(70,1,r)
                        new210=trace(70,1,r1 if r==r0 else r0)
                        for holes,lifts in witnesses(target,mods):
                            unchanged=H|(target&~holes)
                            assert unchanged|B|new210|lifts==all_points
                            if j==1:assert not B&cls(6,r1)
                            totals[j]+=1
                    if z==r0:
                        new210=trace(70,d,r1)
                        for holes,lifts in witnesses(D,mods):
                            unchanged=H|(D&~holes)
                            assert unchanged|A|new210|lifts==all_points
                            totals[2]+=1
    print("replacements of P0, P1 and D",*totals)
    print("PASS")


if __name__=="__main__":
    main()
