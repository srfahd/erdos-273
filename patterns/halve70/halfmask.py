"""Independent check of the virtual class at 140 and the price mask."""
from itertools import product
from math import gcd,lcm
from fractions import Fraction as Q
import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def physical():
    n=0
    for a,b in product(range(1,70,2),range(1,28,2)):
        if a%7!=b%7:continue
        L=lcm(70,28)
        A={i for i in range(L) if i%70==a}
        B={i for i in range(L) if i%28==b}
        x,=A-B
        assert L==140 and x%4!=b%4 and len(A&B)==1 and A|B==B|{x}
        assert gcd(x-b,4)==2
        n+=1
    print("compatible pairs",n)


def main():
    physical()
    check.install()
    assert check.core.mixed[70]==(2,0,1,1,0)
    hits=0
    for cut in check.all_cuts:
        for tag in check.tags:
            code=check.code_for(cut,tag)
            s,h,p=map(int,tag)
            assert all(check.allowed(m,r,code,None,cut) for m in (126,150,210,250)
                       for r in range(gcd(m,144)))
            assert [r for r in range(2) if check.allowed(70,r,code,None,cut)]==[0]
            for z in (0,1,3,5):
                for l in range(1,5 if z<2 else 2):
                    for u in range(1<<(l-1)):
                        key=("p",z,l,u,0,0,0,tuple(check.core.mixed))
                        omit,job=check.request(key,code,cut)
                        real=2 in check.core.residues(z,l,u,4)
                        billed=not omit and 0 in check.core.residues(z,l,u,2)
                        assert real==billed
                        hits+=1
                if z>1:continue
                for t in range(16):
                    pos={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),
                         42:(0,1),60:(2*h,0),66:(0,1),100:(2*p,0),140:(2,0)}
                    active={m for m,(x,y) in pos.items()
                            if (2*t-x)%gcd(m,32)==0 and (z-y)%gcd(m,3)==0}
                    step=[gcd(m,385**2) for m in active-{140}]
                    row=sum(1000//x for x in step if x%5==0),step.count(7),step.count(11),int(140 in active)
                    assert check.position(z,t,0,0,code[7:])==row
    print("projection tests",hits)
    print("PASS")


if __name__=="__main__":
    main()
