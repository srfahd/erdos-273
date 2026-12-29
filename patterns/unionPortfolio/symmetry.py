"""Check the nominal full geometries and normalized addresses."""

from pathlib import Path
from itertools import product, permutations
from collections import Counter
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from unionPortfolio import check as p
from loss0100.confirm import key
from math import gcd
counts = Counter()
for a,b,c,u,v,parity in product(*([range(4)]*5),[0,3]):
    a,b,c,u,v = [(0,1,3,5)[x] for x in (a,b,c,u,v)]
    leaf = key(a,b,c,u,v,parity) or (f"{a}{b}{c}"+("T" if parity else "D"))
    expected=(b >= 3 and (a<=1 or a!=b or c>=3))
    assert expected==all(p.core.domain(leaf)[z][0]==((128,)*81,5) for z in (0,1))
    if not expected:
        continue
    counts[leaf]+=1
    omitted = set()
    if a>=3:
        omitted |= {108,162}
        if a==b:
            omitted.add(486)
            if u==8-a:
                omitted.add(96)
                if v==8-a:
                    omitted.add(192)
                    if parity:
                        omitted.add(256)
    for z in (0,1,3,5):
        d = set(p.core.domain(leaf)[z][1])
        assert {96,108,162,192,256,486}-d == omitted, (leaf,a,b,c,u,v,parity,z,omitted,{96,108,162,192,256,486}-d)
    for m,z in zip((108,162,486,96,192,256),(a,b,c,u,v,parity)):
        if m not in omitted:
            for r in range(gcd(m,144)):
                if (3*(r%2)+r%3 if m!=256 else 3*(r%2))==z:
                    assert p.allowed(m,r,(1,0,1,1,0,0,0,0,0,0,0),None,leaf)
print("full",sum(counts.values()),"geometries",len(counts), "skipped",2048-sum(counts.values()))
for shift,tperm in product(range(4),permutations(range(3))):
    def exchange(x):
        if x%2:
            return x
        y=x
        if x%3==1:
            y+=48*(tperm[(x//3)%3]-(x//3)%3)
        return (y+18*shift)%144
    # y shifts q=x//2 by 9*shift≡shift (mod 8), leaves x mod 9 untouched.
    images=[exchange(x) for x in range(144)]
    assert sorted(images)==list(range(144))
    for x,y in enumerate(images):
        assert x%6==y%6
        if x%2:
            assert x==y
        else:
            assert (y//2-x//2-shift)%8==0
            assert y//3%3==(tperm[x//3%3] if x%3==1 else x//3%3)
    for g in range(2,145,2):
        if 144%g==0:
            assert all(len({y%g for y in images[x::g]})==1 for x in range(g))
print("CRT permutations",24)
