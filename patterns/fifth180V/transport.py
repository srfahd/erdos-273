"""Independent reconstruction for the region 5 exclusion."""
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fifth180V import check
from itertools import product,permutations
from collections import Counter
cnt=Counter()
proof=set()
for qq,i,j in product(range(3),range(9),range(9)):
    R=next(r for r in permutations(range(3)) if r[qq]==0 and r[i%3]==(i%3!=qq))
    perm=[]
    for child in range(3):
        F=next(p for p in permutations(range(3)) if (child!=i%3 or p[i//3]==0) and
               (child!=j%3 or p[j//3]==int(child==i%3 and i!=j)))
        perm.append(F)
    rows=[R[m%3]+3*perm[m%3][m//3] for m in range(9)]
    assert sorted(rows)==list(range(9))
    for label in 'DFR':
        if label=='R':k=rows[i],rows[j]
        else:k=rows[j]%3
        assert k in check.choices(label)
        for missing,q,h in product((0,2,3),range(4),range(0,8,2)):
            swap=missing==0 or (missing==3 and q==2)
            trans=lambda t: t^2 if swap and t%2==0 else t
            q0=trans(q)
            h0=trans(h)%4
            a=''.join(str(t) for t in range(4) if t!=trans(missing))
            hlabel=h0 if check.split(a,q0,label) else 8
            tag=f"{a}-{q0}-{label}{hlabel}"
            key=tag,k
            if key in proof:continue
            proof.add(key)
            code=check.code_for(tag)
            for t,m in product(range(8),range(9)):
                t0=trans(t)
                if trans(h)>=4 and t0%4==h0:t0^=4
                length=208+40*(t%2)+200*(t%4==1)+200*(m==i and label=='R')
                n7=1+(t%2==0)+(m%3==qq)+(m==j)+(hlabel<8 and t==h)
                n11=2+(t%4==q)
                assert length<=648 and n7<=5
                expected=(length,min(n7,4),n11,2,0)
                row=rows[m] if label=='R' else (rows[m]%3+3*((rows[m]//3-rows[j]//3)%3))
                assert check.position(1,t0,row,k,code[7:])==expected
                has150=t%4!=missing
                active=m==i and label!='R'
                length=408+240*(t%2)+200*(t%4==1)+40*has150+200*active
                n7=(t%2==0)+(hlabel<8 and t==h)
                n11=1+(t%4==q)
                n35=1-int(t%2 and has150)
                save=0
                if active and label=='D' and t%4==1:save=200
                if active and label=='F' and t%4!=1:save=40*(has150+(t%2))
                expected=(length-save,n7,n11,n35,save)
                assert check.position(0,t0,(m-i)%9,9,code[7:])==expected
                cnt[label]+=2
assert {tag for tag,k in proof}==set(check.tags)
print(cnt,len(proof),sum(cnt.values()))
