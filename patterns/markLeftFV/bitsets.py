"""Audit exceptional cells of length 848 and quarter-preserving binary symmetries."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Enable assertions')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from markLeftFV import check as m
from collections import Counter
from itertools import product
from math import gcd
from fractions import Fraction as Q
def image(e,i,q,r):
    def move(t):
        if t%4==3:return t^(r^3)
        if t%4==2 and (e==6 or e==4 and i==6):return t^4
        return t
    vals=list(map(move,range(16)))
    assert set(vals)==set(range(16))
    assert vals[0]==0 and vals[r]==3
    for a,b in product(range(16),repeat=2):
        assert gcd(a-b,16)==gcd(vals[a]-vals[b],16) and a%4==vals[a]%4
    tag=f'{vals[e]}{vals[i]}{vals[q]%4}'
    code=m.code_for(tag)
    for z,b,t in product(range(2),range(9),range(16)):
        A,B,C,S,om,odd,(n,k)=m.position(z,vals[t],b,0,code[14:])
        assert C==1+z+int(t%4==3)+int(t==r)
        assert B==int(t%2==0)+(t%8==0)+z*(1+(b%3==0)+(t%8==i))
        assert n==(t%4==q)+z*(t%2==0)
        assert (A==848)==(z==0 and b==0 and t%8==e)
    return tag
m.install()
S=m.support()[240]
f240={r//2%8:r for r in range(48) if r%S[0] in S[1]}
assert set(f240)=={0,2,3,4,6,7}
p=Counter(image(e,i,q,h) for e,i,q,h in product((2,4,6),range(0,8,2),(0,2),range(3,16,4)))
assert set(p)==set(m.tags)
# Assign rows at 10,30,270,240 to 0,1,2,3 and 150,250 to lifts 9,14 of 4.
rem={x for x in range(125) if x%5 not in (0,1,2,3) and x%25!=9 and x!=14}
assert len(rem)==19 and all(x%5==4 for x in rem)
counts=Counter()
for tag,certificate in m.weights().items():
    e0,i,q=map(int,tag)
    code=m.code_for(tag)
    for k,W in certificate:
        if k[0]!='p' or k[1]:continue
        _,_,l,u,d,e,f,order=k
        for t in range(u,16,2**(l-1)):
            if t%8!=e0:continue
            state=m.position(0,t,0,0,code[14:])
            a,b,c,s,omit,odd,(extra,case)=state
            assert a==848 and b==c==1 and s==odd==0 and not omit
            cap=Q(len(rem)*8,1000-d)
            w,(z,r,_)=m.request(k,code,m.cut)
            assert not w and not z and r in (0,6)
            assert cap<=Q((25-r)*8,1000-d)
            assert d<=a
            cols=2+extra
            v=Q(1000,7*(1000-e))
            x=Q(1000,11*(1000-f))
            V=min(Q(1),v*(7-cols));Y=min(Q(1),6*v);Z=min(Q(1),10*x)
            H,high,pure,C=m.cell(0,(d,e,f),*state)
            assert C==0 and H==Q(800-d,1000-d)
            assert pure==cap*V*Z
            for (ix,jy,kz),val in zip(m.six.bits3,high):
                assert val==ix*(1 if jy else (Y-v)/(1-v))*(1 if kz else (Z-x)/(1-x))
            counts[extra,r]+=1
print('symmetries',sorted(p.items()))
print('exceptional',sum(counts.values()),sorted(counts.items()))
print('PASS')
