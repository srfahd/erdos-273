"""Private-point masks at 5 and 7, and the exchange at modulus 280."""

from collections import Counter
from functools import cache
from itertools import product
from math import gcd,lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


digits=range(35)
period=lcm(6,70,210,280)
assert period==840
universe=(1<<period)-1


@cache
def cls(m,r):
    assert period%m==0 and 0<=r<m
    return sum(1<<j for j in range(r,period,m))


@cache
def low(m,r):
    assert m in (5,7,35)
    return sum(1<<j for j in digits if j%m==r%m)


def projections():
    n=0
    for f in digits:
        F=low(35,f)
        for t in (5,7,35):
            enlarged=low(t,f)
            assert not F&~enlarged
            for r in range(t):
                old=low(t,r)
                # With no private point of the old label, everything
                # outside F in it is covered by unchanged labels.
                fixed=old&~F
                assert not (old|F)&~(fixed|enlarged)
                n+=1
    print("projections",n)


def fibres(z):
    totals=Counter()
    for a,d,f in product(digits,repeat=3):
        if (d-a)%5 or d==a or f==a:
            continue
        marked=(a,d) if z==0 else (a,)
        targets=marked+(f,)
        old=0
        for r in targets:old|=low(35,r)
        if f in marked:
            # At 280 the trace can coincide with D in region 0.
            assert z==0 and f==d
            assert old==low(35,a)|low(35,d)
            totals["duplicate"]+=1
            continue
        assert old.bit_count()==len(targets)
        for mask in range(1<<len(targets)):
            private={r for j,r in enumerate(targets) if mask>>j&1}
            same=(f-a)%5==0
            if f not in private:
                replacement=marked
            elif z==1:
                if a in private:
                    totals["witness"]+=1
                    continue
                replacement=(f,)
            elif same:
                if a in private and d in private:
                    totals["witness"]+=1
                    continue
                replacement=(a if a in private else d,f)
            else:
                if a in private or d in private:
                    totals["witness"]+=1
                    continue
                replacement=(f,(f+5)%35)
            assert len(replacement)==len(marked)
            if z==0:
                x,y=replacement
                assert x%5==y%5 and x%7!=y%7
            # The original targets are disjoint here. Every target
            # without a private point lies in the unchanged coverage.
            fixed=sum(low(35,r) for r in targets if r not in private)
            new=sum(low(35,r) for r in replacement)
            assert not old&~(fixed|new)
            totals["replacement"]+=1
    print("region",z,sorted(totals.items()))


def exchange():
    count=0
    for a,f in product(range(1,70,2),range(1,280,2)):
        if f%70==a:continue
        A,F=cls(70,a),cls(280,f)
        B=cls(70,f%70)
        assert not A&B and not F&~B
        for q in (1,3,5,7):
            E=A&cls(8,q)
            assert E and E==cls(280,(E&-E).bit_length()-1)
            fixed=universe&~(E|F)
            assert (fixed|A|F)==(fixed|B|E)==universe
            assert A&~(fixed|F)==E
            assert B&~(fixed|E)==F
            assert (F&cls(8,q)!=0)==(f%8==q)
            count+=1
    print("exchanges",count)


def masks():
    # The binary and ternary support of 70 is the whole transformed
    # large parity. 210 retains region 0. A missing label may be
    # priced at a fixed transformed odd residue on the small side.
    for r in range(144):
        if r%6 in (0,4):
            assert r%gcd(144,70)==0
            assert (r%gcd(144,210)==0)==(r%6==0)
            for n in (280,420):
                assert r%gcd(144,n)!=1
    for r in range(24):
        assert len({j%35 for j in range(r,period,24)})==35
    print("addresses",144,"CRT fibres",24)


if __name__=="__main__":
    masks()
    projections()
    fibres(0)
    fibres(1)
    exchange()
    print("PASS")
