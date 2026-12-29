"""Private-point supports modulo 7 and replacements at 10 and 30."""

from functools import cache
from itertools import permutations, product
from math import lcm


if not __debug__:
    raise RuntimeError("Enable assertions")


period=lcm(6,10,30,70,210)
assert period==210
universe=(1<<period)-1


@cache
def cls(m,a):
    assert period%m==0 and 0<=a<m
    return sum(1<<j for j in range(a,period,m))


def join(*args):
    m=lcm(*(p for p,a in args))
    t,=[k for k in range(m) if all(k%p==a for p,a in args)]
    return cls(m,t)


def masks(r0,r1):
    # Bits 0 to 6 represent R0, and 7 to 13 represent R1.
    options={}
    pairs={}
    for i,j,z in product(range(7),range(7),range(2)):
        single=1<<i
        options[single|(single<<7)|(1<<(j+7*z))]=(i,j,(r0,r1)[z])
        pairs[single|(1<<j)]=(i,j,r0)
    def submasks(sets):
        out={}
        for mask,witness in sets.items():
            n=mask
            while n:
                out[n]=witness
                n=(n-1)&mask
            out[0]=witness
        return out
    cols=submasks(options)
    two=submasks(pairs)
    for n in range(128):
        assert (n in two)==(n.bit_count()<=2)
    for n in range(1<<14):
        low,high=n%128,n//128
        width=(low|high).bit_count()
        assert (n in cols)==(width<2 or (width==2 and low!=high))
    return two,cols


def trace(digit,region):
    return join((6,region),(5,digit))


@cache
def restored(digit,witness):
    i,j,r=witness
    return join((2,1),(5,digit),(7,i))|join((6,r),(5,digit),(7,j))


def positions(digit,r0,r1):
    return [join((6,r),(5,digit),(7,j)) for r in (r0,r1) for j in range(7)]


def run():
    totals=[0,0]
    for r0,r1 in permutations((3,5)):
        two,cols=masks(r0,r1)
        for x,y in permutations(range(5),2):
            # x is the digit of 10, y the digit of 30.
            old10=join((2,1),(5,x))
            old30=trace(y,r0)
            new10=join((2,1),(5,y))
            for g in range(5):
                if g==x:continue
                new30=trace(g,r1)
                # The two original target traces are contained in new30.
                for digit,source,options,keep,index in (
                    (x,old10,cols,new10,0),
                    (y,old30,two,old10,1)
                ):
                    addresses=positions(digit,r0,r1)
                    fixed=cls(6,1)
                    for mask,witness in options.items():
                        holes=sum(addresses[i] for i in range(14) if mask>>i&1)
                        assert holes&~source==0
                        unchanged=fixed|(universe&~(old10|old30|new30))|(source&~holes)
                        assert unchanged|keep|new30|restored(digit,witness)==universe
                        totals[index]+=1
    print("supports at 10 and 30",len(cols),len(two))
    print("replacements at 10 and 30",*totals)
    print("PASS")


if __name__=="__main__":
    run()
