"""Transport the four ternary addresses, then check every physical cell."""
import check
from itertools import product,permutations
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")

cnt=Counter()
for qq,h,i,j in product(range(3),range(3),range(9),range(9)):
    # Transport 126, 180, 270, 378 by a row-tree permutation.
    R=next(r for r in permutations(range(3)) if r[qq]==0 and r[i%3]==(i%3!=qq))
    perm=[]
    for child in range(3):
        F=next(p for p in permutations(range(3)) if (child!=i%3 or p[i//3]==0) and
               (child!=j%3 or p[j//3]==int(child==i%3 and i!=j)))
        perm.append(F)
    rows=[R[m%3]+3*perm[m%3][m//3] for m in range(9)]
    assert sorted(rows)==list(range(9))
    k=rows[i],R[h],rows[j]
    state="S" if h==i%3 else "D"
    assert k in check.choices(state)
    for t0 in check.domains:
        code=check.code_for(t0+'-'+state)
        for t,m in product(range(8),range(9)):
            length=208+40*(t%2)+200*(t%4==1)+200*(m==i)+200*(t%2==0 and m%3==h)
            n7=1+(t%2==0)+(m%3==qq)+(m==j)
            n11=2+(t%4==int(t0[4]))
            assert length<=800 and n7<=4
            assert check.position(1,t,rows[m],k,code[7:])==(length,n7,n11,2,0)
            cnt[state]+=1
print(cnt)
