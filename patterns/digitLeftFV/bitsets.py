from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
"""Check all residues of the five-adic events before and after reductions."""
from digitLeftFV import check as m
from collections import Counter
from itertools import product
from math import gcd
from fractions import Fraction as Q
def perm(e,h):
    def perm1(t):
        if e==7 and t%4==3 or e==6 and t%4==2:return t^4
        if e==0 and t%4==3:return t^(h^3)
        return t
    vals=list(map(perm1,range(16)))
    assert set(vals)==set(range(16))
    assert vals[0]==0
    assert vals[e]%8=={6:2,7:3}.get(e,e)
    if e==0:assert vals[h]==3
    for i,j in product(range(16),repeat=2):
        assert gcd(i-j,16)==gcd(vals[i]-vals[j],16) and i%4==vals[i]%4
    return vals
def tests(e,h,digit,n):
    rule=m.support()
    assert all(24%d==0 for d,_ in rule.values())
    permutes=perm(e,h)
    rep=permutes[e]%8
    code=str(rep)+("O" if rep in (0,3) else "D" if digit==2 else "S" if digit==3 else "F")
    if code not in m.tags:
        assert rep in (2,4) and digit==3
        return code
    shape=m.code_for(code)
    assert m.allowed(240,f240[(rep)],shape,None,m.cut)
    for z,b,t in product(range(2),range(9),range(16)):
        a,_,c,s,omit,odd,_=m.position(z,permutes[t],b,0,shape[14:])
        assert c==1+z+int(t%4==3)+int(code=='0O' and h==t)
        d={10:0,250:14}
        if z==0:d.update({30:1,150:9})
        if z==0 and t%8==e:d[240]=digit
        if z==0 and b==0:d[270]=2
        if t%2:d[100]=4
        if t%2 and not z:d[60]=3
        if t%4==1:d[40]=2
        sets={i:{x for x in range(125) if (x-u)%gcd(125,i)==0} for i,u in d.items()}
        real=set.union(*sets.values())
        assert a+s==sum(map(len,sets.values()))*8
        assert len(real)*8<=a
        assert len({x for x in range(4,125,5) if x not in real})<=25-(1+5*(1-z+odd))
        if a>800:assert a>=1000 or 1000-a<=8*(25-(1+5*(1-z+odd)))
        n[a]+=1
    return code
m.install()
S=m.support()[240]
f240={r//2%8:r for r in range(48) if r%S[0] in S[1]}
assert set(f240)=={0,2,3,4,6,7}
n=Counter()
tests1=Counter(tests(e,h,digit,n) for e,h,digit in product(f240,range(3,16,4),(2,3,4)))
print('classes',sorted(tests1.items()))
print('physical',sum(n.values()),sorted(n.items()))
print('PASS')
