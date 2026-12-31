"""Recount all possible 810 lifts modulo 162000 and test the bounds."""
if __package__:
    from . import check as m
else:
    import check as m
from math import lcm,ceil
from itertools import product
from fractions import Fraction as Q
from collections import Counter
if not __debug__:raise RuntimeError('Assertions required')
M=lcm(810,16,125)
assert M==162000
def eligible(x,lift):
    return not (x%5 in (0,1) or
        (x%5==2 and (x%8==2 or x%16==6 or x%36==0)) or
        (x%5==3 and x%4==2) or
        (x%4==2 and x%25==4) or
        x%25==9 or x%125==lift)
seen=Counter()
patterns={}
for a in range(0,810,6):
    d=a%5
    digits='NNDCF'[d]
    for lift in range(14,125,5):
        if lift%25 in (4,9):continue
        row=Counter(x//2%8 for x in range(a,M,810) if eligible(x,lift))
        if d<2:
            assert not row
        elif d in (2,3):
            assert all(i%2==0 or i==7 for i in row)
        else:
            assert all(row[i]==19-5*(i%2) for i in range(8))
        key='F' if d==4 else 'D'
        seen[digits]+=1
        patterns.setdefault(key,set()).add(tuple(row[i] for i in range(8)))
print('modulus',M,'assignments',sum(seen.values()),sorted(seen.items()))
for k,pats in sorted(patterns.items()):
    print('patterns',k,sorted(pats))
    for l in range(1,5):
        for u in range(2**(l-1)):
            assert max(sum(row[i] for i in range(u,8,2**(l-1))) for row in pats)==m.available(l,u,k)
tags={a+b+c for a,b in product(('0XL009','0XL019','0XL209','0XL219','3XL009','3XL013','3XL017'),'DF')
         for c in ('0246' if (a,b)==('3XL017','F') else '9')}
costs={}
for tag,cert in m.weights():
    tags.remove(tag)
    sums=[Q(0)]*8
    count=w=0
    for test,v in cert:
        if test[0]!='p':continue
        count+=1
        w+=v
        _,z,l,u,d,*rest=test
        if z!=0:continue
        for i in range(8):
            if (i-u)%2**(l-1):continue
            sums[i]+=Q(v*1000,M*(1000-d))
    assert min(sums)>0
    cap=max(sum(x*y for x,y in zip(sums,r)) for r in patterns[tag[6]])
    costs[tag]=count,ceil(cap*10**15/w)
assert not tags
for mode in ('fast','signed'):
    lines=(m.here/(mode+'.txt')).read_text().splitlines()[1:]
    assert len(lines)==len(costs)
    report={}
    for line in lines:
        tag,n,a,b,c=line.split()
        assert int(a)-int(b)==int(c)>0
        report[tag]=int(n),int(b)
    assert report==costs
    print(mode,'cases',len(report),'tests',sum(n for n,v in report.values()))
print('PASS')
