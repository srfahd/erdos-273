"""Reconstruct the physical losses and event widths by literal digit assignments."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q

import sys
import check as m

if sys.argv[3:]!=["--signed"]:raise ValueError("Compare with the signed evaluator")
from unionR1L import direct
m.install()
cases=Counter()
tests=Counter()
for g,t in product((30,150),(30,40,60,150)):
    if t==40:kind='D'
    elif t in (60,g):kind='R'
    elif t==150:kind='L'
    else:
        assert g==150 and t==30
        kind='F'
    for i,k,u,j in product(range(0,8,2),range(0,8,2),range(-1,32),range(9)):
        inner=u%8==6
        if not inner:variant='o'
        else:variant='i'
        if kind in ('D','R'):variant=''
        if kind=='F' and inner:
            rem=k^i
            if rem==6:rem=2
            variant+=str(rem)
        branch=('B' if j%3==0 else 'C')+kind+variant
        cases[branch]+=1
assert set(cases)==set(m.weights())
for tag,cert in m.weights().items():
    code=m.code_for(tag)
    personal=[]
    for g,t in product((30,150),(30,40,60,150)):
        if t==40:kind='D'
        elif t in (60,g):kind='R'
        elif t==150:kind='L'
        else:kind='F'
        if tag[1]==kind:personal.append((g,t))
    assert personal
    sampled=set()
    for k,wt in cert:
        if k[0]!='p' or k[1]>=2:continue
        _,z,l,u,d,e,f,order=k
        omit,data=m.request(k,code,m.cut)
        if z==0:
            assert omit==(u%2==1)
            if omit:assert order[-1]==70
        else:
            assert d==208
        r=Q(200,1000-d)
        phys=[]
        for j in range(9):
            terms=[]
            for q in range(u,8,2**(l-1)):
                a,b,c,debit,lifts=m.position(z,q,j,0,code)
                expected=208+240*(z==0)+40*(q%2)+200*(q%4==1)+200*(z==0 and q%2)+200*(z and j==int(tag[0]=='C'))
                assert expected==a+debit and d<=a
                for g,t in personal:
                    labels={10}
                    if not z:labels.add(30)
                    if q%4==1:labels.add(40)
                    if q%2 and not z:labels.add(60)
                    if z and j==int(tag[0]=='C'):
                        if debit==200:assert t in labels
                        if debit==40:assert t==150 and q%2
                        labels.add(t)
                    union={60,g} if z else {60}
                    available=sum(5-int(q%2==1 and digit==150) for digit in union-labels)
                    assert available<=lifts
                H,widths,pure,credit=m.cell(z,(d,e,f),a,b,c,debit,lifts)
                U=1-H
                T=min(U,r*lifts/5)
                if z:
                    assert U>=T>=r
                    terms.append((U-T,T-r))
                else:assert bool(T)==(q%2==0)
                V=min(1,Q(1000*(7-b),7*(1000-e)))
                V2=min(1,Q(1000*(6-b),7*(1000-e)))
                W=min(1,Q(1000*(11-c),11*(1000-f)))
                mass=Q(1000-a,1000-d)
                assert pure==((mass-T)*V+T*V2)*W
                assert credit==Q(debit,1000-d)
                tests['cells']+=1
            if z:phys.append(terms)
        if z:
            p0,p1=data[-1]
            for t in (0,1):
                values=[sorted((row[t] for row in block),reverse=True) for block in phys]
                columns=[sorted(col,reverse=True) for col in zip(*values)]
                for rank in range(l,5):
                    n=2**(4-rank)
                    for side in range(2):
                        group=[x for col in columns[n//2:n] for x in (col[3:] if side else col[:3])]
                        actual=sum(group)/len(group)
                        assert actual==(1-r-p0[side][rank-1] if t else p1[side][rank-1])
                        tests['bands']+=1
            if l not in sampled:
                sampled.add(l)
                literal=direct.direct((*data[1],data[2]))
                charged=m.price((omit,data))
                assert all(0<=charged[n]-literal[n]<=3 for n in literal)
                tests['prices']+=len(charged)
        tests['tests']+=1
    print(tag,cases[tag],tests,flush=True)
print('PASS')
