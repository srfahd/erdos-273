"""Independent finite implication check. Input earlier conditional placements and positive comparisons."""
from pathlib import Path
from itertools import product
from functools import cache
from collections import Counter
if not __debug__:raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parents[1]
def read(name):
    D={}
    for mode in ('fast','signed'):
        data={}
        for line in (root/name/(mode+'.txt')).read_text().splitlines()[1:]:
            tag,n,b,s,v,*extra=line.split()
            assert int(n)>0 and int(v)==int(b)+int(s)>0 and tag not in data
            data[tag]=tuple(map(int,extra))
        if D: assert D==data
        D=data
    return D
forced=read('third486X')
marks=read('mark1008X')
other=read('other486X')
digit=read('digitX')
cut=read('cut70X')
third=read('third70X')
counts=read('traces250X')
@cache
def free(e,d240,a250):
    # All choices of the third digit of 250 have the same counts, since every other modulus has v5<=2.
    # Choose the digit zero. Use transformed coordinates. Fifth row F=4 and distinct lifts 4,9.
    xlist=[x for x in range(a250,6000,125) if x%6==0]
    assert len(xlist)==8
    forbidden=lambda x: (x%5 in [0,1] or (x%8==2 and x%5==2) or (x%4==2 and x%5==3)
                         or (x%4==2 and x%25==4) or (x%25==9) or (x%16==2*e and x%5==d240))
    return sum(not forbidden(x) for x in xlist)
stats=Counter()
last=set()
for (q,i),h,j,r in product(((0,0),(0,2),(3,0)),(0,1),range(4),(0,2,4,6)):
    key=f'{q}XL{i}{h}'
    s=q+4*j
    assert key in forced
    if key=='3XL01':
        assert key+'L9' in marks and key+'S'+str(r) in marks
    else:
        assert any(k.startswith(key) and (k[-2]=='9' or int(k[-2])==s%8)
                   and (k[-1]=='9' or int(k[-1])==r) for k in other)
    stats['A excluded']+=1
    key+='D'
    for e0,d180,d240 in product((0,2,3,4,6,7),range(5),range(5)):
        e=e0^(4*(j%2)) if q==3 and h==1 and e0%4==3 else e0
        # 10 and 30 on all of R0, 60 on K.
        if d180<2 or d240<2 or (e%2 and d240==3):
            stats['privacy']+=1
            continue
        if d180==4 and key+'9P' in digit or d240==4 and key+str(e)+'F' in digit:
            stats['outside 40/60']+=1
            continue
        if d180==d240 and key+str(e)+'S' in digit:
            stats['coincidence']+=1
            continue
        if d240==3 and (key+str(e)+str(r) in cut or key+str(e)+'9' in cut):
            stats['cut']+=1
            continue
        if d180==3 and key+str(e) in third:
            stats['third']+=1
            continue
        assert e0 in (3,7) and d180==d240==2
        for a250 in range(25):
            if free(e,d240,a250)<counts[key+'0'][0]:
                stats['lifts']+=1
                continue
            assert a250 in (14,19,24)
            last.add((e0,a250))
            stats['remaining']+=1
assert last==set(product((3,7),(14,19,24)))
print(stats)
print(sorted(last))
