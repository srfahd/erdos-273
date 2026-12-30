"""Check the original and transformed regions on every frame grid."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from routes389.audit import zone,T,points,relabel
from collections import Counter
from math import gcd
frames={10:(6,22,30,70),22:(6,30,46,70),34:(6,22,30,46)}
def audit():
    for a,B in frames.items():
        for b in B:
            U=points(a,b)
            M=relabel(U)
            assert {M[x] for x in U}==T
            assert len(set(M))==144
            s=0 if b in (6,30) else 4
            assert all((zone(y)==3)==(x%6==s) for x,y in enumerate(M))
            assert all((zone(y)==5)==(x%6==4-s) for x,y in enumerate(M))
            assert all((zone(y)==4)==(x%6==2) for x,y in enumerate(M))
            assert all((zone(y) in (0,1))==(x%6 in (3,5)) for x,y in enumerate(M))
            assert not any(x%6==2 for x in U)
            assert all(M[x]%16==(x+1)%16 for x in range(144))
            rows=Counter(tuple(sorted(y%16 for y in T if zone(y)==3 and y%9==r)) for r in (0,3,6))
            for m in (180,270):
                g=gcd(m,144)
                for j in range(g):
                    assert len({M[x]%g for x in range(j,144,g)})==1
            print((a,b),s,4-s,rows)
if __name__=="__main__":audit()
