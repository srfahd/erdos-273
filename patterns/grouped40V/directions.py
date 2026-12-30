"""Enumerate the normalization of 88, 126 and 270 for grouped40V."""
from collections import Counter
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from grouped40V import check as t
from math import gcd
t.install()
positions=Counter()
for quarter in range(4):
    def binary(x):
        return x^(4 if (quarter==2 and x%4==0) else 0)
    for d in (1,2,4,8,16,32):
        assert len({binary(x)%d for x in range(d)})==d
        assert all(binary(x)%d==binary(x%d)%d for x in range(32))
    assert binary(2)%8==2 and binary(0)%4==0
    q=binary(2*quarter)//2
    for b in range(3):
        for j in (*range(9),None):
            case='X' if j==None else 'B' if j%3==b else 'C'
            def ternary(y):
                if y%3!=1:return y
                third=(y//3-b)%3
                if case=='C':third=(third*((j-b)%3))%3
                ninth=(y//9-(0 if j==None else j//3))%3
                return 1+3*third+9*ninth+27*(y//27)
            for d in (1,3,9,27):
                assert len({ternary(x)%d for x in range(d)})==d
                assert all(ternary(x)%d==ternary(x%d)%d for x in range(54))
            assert ternary(1+3*b)%9==1
            if j!=None:assert ternary(1+3*j)==(1 if case=='B' else 4)
            positions[str(q)+case]+=1
assert set(positions)==set(t.tags)
print(positions)
n=0
for tag in t.tags:
    code=t.code_for(tag)
    shared={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(12,6),70:(2,0),88:(8,2*int(tag[0])),100:(4,2)}
    for m in (30,150):shared[m]=(6,0)
    for m in (42,66,126,210):shared[m]=(6,4)
    shared[270]=(2,1) if tag[1]=='X' else (6,4)
    for m in set(t.core.mixed)|set(t.core.domain(t.cut)[0][1]):
        d,a=shared.get(m,(1,0))
        assert not m%d
        for r in range(gcd(144,m)):
            assert t.allowed(m,r,code,None,t.cut)==(r%d==a)
            n+=1
print(n,'PASS')
