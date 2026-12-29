"""The exchange at 280 on the common modulus 840."""

from functools import cache
from math import isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

period=lcm(6,28,40,70,280)
full=(1<<period)-1


@cache
def cls(m,x):
    return sum(1<<j for j in range(x,period,m))


def run():
    assert period==840 and all(281%d for d in range(2,isqrt(281)+1))
    configs=trials=0
    for a in range(1,70,2):
        A=cls(70,a)
        for b in range(1,28,2):
            if (b-a)%7:continue
            for c in range(1,40,2):
                if (c-a)%5 or (b-c)%4==0:continue
                fixed=cls(28,b)|cls(40,c)
                E=A&~fixed
                e,=[x for x in range(a,280,70) if cls(280,x)==E]
                assert E==cls(280,e)
                assert E&cls(6,3) and E&cls(6,5)
                configs+=1
                for f in range(-1,280):
                    F=0 if f<0 else cls(280,f)
                    moved=0 if f<0 else cls(70,f%70)
                    # Every unchanged union contains at least these points.
                    H=(full&~(A|F))|fixed|cls(6,1)
                    assert H|A|F==full
                    assert H|moved|E==full
                    # For a larger H both sets below lose the same points.
                    assert moved&~(H|E)==F&~(H|A)
                    if F&A:assert not moved&~(H|E)
                    trials+=1
    print("configurations",configs,"relocations",trials)
    assert configs==35*2*2 and trials==configs*281
    print("PASS")


if __name__=="__main__":
    run()
