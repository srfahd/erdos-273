"""Recompute the two independently sorted rank-zero terms and integrate representative tests."""
from fractions import Fraction as Q
from math import gcd
from collections import Counter
import check as m
import sys
if sys.argv[3:]!=["--signed"]:raise ValueError("Compare with the signed evaluator")
from unionR1L import direct
m.install()
count=Counter()
for tag,cert in m.weights().items():
    code=m.code_for(tag)
    seen=set()
    for k,v in cert:
        if k[:2]!=['p',1]:continue
        _,z,l,u,d,e,f,order=k
        req=m.request(k,code,m.cut)
        a,b=req[-1]
        r=Q(200,1000-d)
        physical=[]
        for j in range(9):
            terms=[]
            for q in range(u,8,2**(l-1)):
                L=208+40*(q%2)+200*(q%4==1)+200*((tag[0],j) in (('B',0),('C',1)))
                U=min(Q(1),Q(1000-L,1000-d))
                T=min(U,(1 if q%4==1 else 2)*r)
                if q%4==1:assert L>=d and T==r
                assert r<=T<=U
                terms.append((U-T,T-r))
                count['rows']+=1
            if sorted(terms,reverse=True)!=sorted(terms,reverse=True,key=lambda x:x[1]):count['different order']+=1
            physical.append(terms)
        for t in (0,1):
            values=[sorted((row[t] for row in block),reverse=True) for block in physical]
            columns=[sorted(col,reverse=True) for col in zip(*values)]
            for rank in range(l,5):
                n=2**(4-rank)
                for side in range(2):
                    group=[x for col in columns[n//2:n] for x in (col[3:] if side else col[:3])]
                    actual=sum(group)/len(group)
                    expected=(1-r-a[side][rank-1] if t else b[side][rank-1])
                    assert actual==expected
                    count['bands']+=1
        if l not in seen:
            seen.add(l)
            literal=direct.direct((*req[1],req[2]))
            charged=m.prev.prev.price(req)
            assert all(0<=charged[n]-literal[n]<=3 for n in literal)
            count['prices']+=len(charged)
        count['tests']+=1
    print(tag,count,flush=True)
print('PASS')
