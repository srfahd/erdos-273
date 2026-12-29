"""Private-point exchange, local address support and omission masks."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def cylinder(m,r):
    assert 420%m==0 and 0<=r<m
    return sum(1<<k for k in range(r,420,m))


def count(zone):
    tested=Counter()
    for r0 in (3,5):
        r1=8-r0
        rz=(r0,r1)[zone]
        # Check the two slices of every active progression. These are the
        # projections of the labels onto the first two coordinates.
        for h in (1,3):
            x,=[j for j in range(12) if j%6==rz and j%4==h]
            assert cylinder(4,h)&cylinder(6,rz)==cylinder(12,x)
            assert tuple(x%gcd(144,m) for m in (70,210,420))==(1,rz,x)
            tested["projections"]+=1
        for a,d,f in product(range(1,70,2),range(r0,210,6),range(rz,420,6)):
            if (a-d)%5 or not (a-d)%7:
                continue
            A,D,F=cylinder(70,a),cylinder(210,d),cylinder(420,f)
            if (A|D)&F:
                continue
            assert not A&D
            H=cylinder(4,f%4)
            if not zone:
                # Suppose D has no private point on H. By disjointness all
                # points of this trace are covered by unchanged classes.
                fixed=D&H
                newD=cylinder(210,f%210)
                newF=D&~H
                assert newF.bit_count()==1
                assert newF==cylinder(420,newF.bit_length()-1)
                assert not F&~newD and (f%210)%6==r0
                assert not (A|D|F)&~(fixed|A|newD|newF)
                assert (a-f)%5==(a-f%210)%5
                tested["exchanges"]+=1
                if (f-a)%5:
                    continue
            B=H&cylinder(6,rz)
            slots=(70,) if zone else (70,210)
            labels=(a,f) if zone else (a,d,f)
            pieces=(A&B,F) if zone else (A&B,D&B,F)
            assert all(x.bit_count()==1 for x in pieces)
            old=sum(pieces)
            assert old==(A|D|F)&B
            assert old.bit_count()==len(pieces)
            assert len(slots)+1==len(pieces)
            # At any finer resolution modulo 2^a 3^b, each slice B
            # still admits all 35 pairs of digits at 5 and 7 by CRT.
            assert len({x%35 for x in range(f%12,420,12)})==35
            for mask in range((1<<len(pieces))-1):
                # Every unmarked class is covered on this fibre by
                # unchanged classes, giving a lower bound called fixed.
                free=[i for i in range(len(pieces)) if not mask>>i&1]
                fixed=sum(pieces[i] for i in free)
                for omit in free:
                    keep=[i for i in range(len(pieces)) if i!=omit]
                    marked=[labels[i] for i in keep]
                    if not zone:
                        assert all((m-a)%5==0 for m in marked)
                        assert len({m%7 for m in marked})==2
                    new=0
                    for n,t in zip(slots,marked):
                        assert n in (70,210)
                        assert t%gcd(n,12)==(1 if n==70 else r0)
                        new|=B&cylinder(5,t%5)&cylinder(7,t%7)
                    assert new==old^pieces[omit]
                    assert old==new|fixed
                    tested["omissions"]+=1
                tested["proper masks"]+=1
            tested["simultaneous cases"]+=1
    return tested


def addresses():
    # In transformed coordinates every odd base point in an active
    # progression uses the same slot of 70. D is charged only in R0.
    for r in range(144):
        if r%6 in (0,4):
            assert r%gcd(144,70)==0
            assert (r%gcd(144,210)==0)==(r%6==0)
            assert not r%gcd(144,420)%2
        if r%6 in (3,5):
            assert r%gcd(144,420)%2==1
    return 144


if __name__=="__main__":
    print("addresses",addresses())
    for z in (0,1):
        print("region",z,sorted(count(z).items()))
    print("PASS")
