"""Finite audit of the address changes used in the two exchanges."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

MOD=540
assert all(all((m+1)%p for p in range(2,isqrt(m+1)+1)) for m in (180,270,540))
assert lcm(180,270)==MOD
assert all(gcd(m,4*27)==(108 if m==540 else 36 if m==180 else 54)
           for m in (180,270,540))


def lifts(m,a):
    return set(range(a%m,MOD,m))


def split(r,h):
    return {i for i in range(MOD) if i%6==r and i%4==h}


def subsets(s):
    seq=sorted(s)
    for bits in product(range(2),repeat=len(seq)):
        yield {t for t,b in zip(seq,bits) if b}


def row_count(points):
    return Counter(i%27 for i in points)


def slots(old,trial):
    # All possible deficits in the missing quarter of the half of 28.
    # A specific point-set left uncovered needs one slot per lift.
    for left in subsets(old):
        need=row_count(left)
        count=sorted(trial.items())
        for choices in product(*(range(v+1) for y,v in count)):
            missing={y:x for (y,n),x in zip(count,choices)}
            extra=[y for y,x in missing.items() for _ in range(max(0,x-need[y]))]
            if len(left)+len(extra)>2:continue
            yield left,missing,extra


def check_region(r,h,side):
    H=split(r,h)
    K=split(r,4-h)
    arms=sorted({x%180 for x in H})
    target=r if side==0 else 8-r
    partners=sorted({x%270 for x in range(MOD) if x%6==target})
    assert len(arms)==15 and len(partners)==45
    trials=assigned=joint=zero=0
    for a,b in product(arms,partners):
        old=lifts(180,a)
        pair=lifts(270,b)
        assert old<=H and len({x%27 for x in old})==3
        assert bool(old & pair)==((a-b)%90==0)
        joint+=bool(old & pair)
        if side==0:
            assert len(pair & H)==len(pair & K)==1
            halves=[4-h]
        else:
            assert not (pair & (H|K))
            halves=[h,4-h]
        for half in halves:
            singleton,=[x for x in pair if x%4==half]
            moved=lifts(180,singleton)
            assert all(x%4!=h or x%6!=r for x in moved)
            assert (pair & K)<=moved
            assert {x for x in pair if x%4==half}<=moved
            assert (pair-moved)<=H or side==1
            oldH=old|(pair & H)
            count=row_count(old)+row_count(pair & H)
            trials+=1
            for left,missing,extra in slots(oldH,count):
                assigned+=1
                chosen=sorted(left)
                for y in extra:
                    chosen.append(next(x for x in H if x%27==y and x not in chosen))
                if not chosen:
                    chosen=[a]
                    zero+=1
                new=lifts(270,chosen[0])
                if len(chosen)==2:
                    new.add(chosen[1])
                assert left<=new
                assert (old & K)|(pair & K)<=moved
                rows=row_count(new & H)
                assert all(rows[y]>=x for y,x in missing.items())
                assert {x for x in new if x%4==h}<=H
                if len(left)<2 and not extra:assert len(chosen)==1
    return trials,assigned,joint,zero


def transfer(r,h):
    H=split(r,h)
    arms=sorted({x%180 for x in H})
    n=0
    for a in arms:
        for lift,old540 in product(lifts(180,a),range(MOD)):
            new180=lifts(180,old540)
            assert old540 in new180 and lift in H
            assert (old540 in lifts(180,a))==(old540%180==a)
            assert all(i%36==old540%36 for i in new180)
            assert lift%36==a%36
            n+=1
    return n


def run():
    frames=tuple(product((3,5),(1,3)))
    for side in range(2):
        data=[check_region(r,h,side) for r,h in frames]
        n,assigned,joint,zero=map(sum,zip(*data))
        print("region",side,"moves",n,"slot allocations",assigned,
              "overlapping pairs",joint,"empty allocations",zero)
    print("transfers",sum(transfer(r,h) for r,h in frames))
    print("PASS")


if __name__=="__main__":
    run()
