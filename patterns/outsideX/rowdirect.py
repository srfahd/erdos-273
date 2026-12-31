from itertools import product,combinations
from math import gcd
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')
rows={r for r in range(243) if r%9 in (5,8)}
assert len(rows)==54
def choices(m):
    g=gcd(m,243)
    v=[{r for r in rows if (r-a)%g==0} for a in range(g)]
    out=[s for s in v if s]
    if m not in (270,540):out.append(set())
    return out
assert choices(540)==choices(270)
tally=Counter()
lower=[100]*5
for a,b,c,d in product(*map(choices,(108,162,486,270))):
    total=a|b|c|d
    tally['traces']+=1
    if len(total)<20:continue
    assert a and b and d
    assert all((min(l)-min(r))%27 for l,r in combinations((a,b,d),2))
    tally['eligible']+=1
    for k in range(len(total)-19):
        for s in combinations(total,k):
            E=total.difference(s)
            assert len(E)>=20
            tally['exposures']+=1
            single=[(E & x).difference(*[y for y in (a,b,c,d) if y is not x]) for x in (a,b,c,d)]
            data=[len(x) for x in single]+[len(set.union(*single))]
            lower=list(map(min,lower,data))
assert lower==[7,1,0,7,19]
print('traces',tally['traces'],'eligible',tally['eligible'],'exposures',tally['exposures'])
print('private rows 108 162 486 270 total',*lower)
print('PASS')
