"""Check primality and all injections of occupied lifts into available moduli."""
if not __debug__:raise RuntimeError("Enable assertions")
from itertools import permutations,combinations
from math import gcd,lcm,isqrt
M=(108,270,540)
assert all(lcm(m,180)==540 and all((m+1)%q for q in range(2,isqrt(m+1)+1)) for m in M)
n=0
for a in range(180):
    rs=tuple(range(a,540,180))
    for k in range(1,4):
        for chosen in combinations(rs,k):
            for mm in permutations(M,k):
                hit={u for u in rs if any((u-v)%m==0 for m,v in zip(mm,chosen))}
                assert hit==set(chosen)
                n+=1
print("lift choices",n)
