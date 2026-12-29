"""Check the digit split, the addresses and the exceptional price assignments."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import gcd
import gzip
import json

import check
from row270.sieve import activities

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()


def assignments():
    counts = Counter()
    # Digits of 10, 30 and 60, 40, 70, 100. The digit of 330 differs from 10.
    for d, a, b, g, x in permutations(range(5)):
        for t, i, q in product((a,b,g,x), range(0,8,2), (0,2,3)):
            # Eighth i of 112 and quarter q of 88 before normalizing 112.
            e = q if q%2 else q ^ (i%4)
            tag = {a:"A", b:"B", g:"G", x:"X"+str(e)}[t]
            counts[tag] += 1
            if t==x:
                for r in range(x,25,5):
                    assert len({u for u in range(25) if u%5==t and u!=r}) == 4
    assert set(counts) == set(check.names)
    return counts


def addresses(code):
    tag = code[7]
    fixed = {10:(2,0), 22:(2,0), 28:(4,0), 30:(6,0), 40:(8,2), 42:(6,4),
             60:(12,10), 66:(6,4), 70:(2,0), 88:(2,0), 100:(4,2),
             112:(16,0), 126:(6,4), 150:(6,0), 198:(6,4), 210:(6,4), 250:(2,0),
             270:(6,0), 330:(6,4), 396:(6,4), 420:(12,10)}
    if tag.startswith("X"):
        fixed[88] = 8,2*int(tag[-1])
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert fixed.keys() <= labels
    for m in labels:
        l,r = fixed.get(m,(1,0))
        g = gcd(144,m)
        expected = {a for a in range(g) if a%l==r}
        actual = {a for a in range(g) if check.core.allowed(m,a,code,None,"555T")}
        assert actual == expected
    return len(labels)


@cache
def physical(z,q,j,caps,tag):
    residues = {10:0,22:0,28:0,30:0,40:2,42:4,60:10,66:4,70:0,100:2,112:0,
                126:10,150:0,210:4,250:0,270:0,420:10}
    if tag.startswith("X"):
        residues[88] = 2*int(tag[-1])
    active = {m for m,r in residues.items() if (2*q-r)%gcd(m,16)==0
              and (z+3*j-r)%gcd(m,27)==0}
    targets = len(active & {70,210,420})
    single = active - {70,210,420}
    a,b,c = [sum((Q(1,gcd(m,p**3)) for m in single if m%p==0),Q())
             for p in (5,7,11)]
    d,e,f = (Q(v,1000) for v in caps)
    v = Q(1,5)/(1-d)
    width = lambda k: max(Q(1,7)/(1-e),min(1,(1-b-Q(k,7))/(1-e)))
    M = max(v,min(1,(1-a)/(1-d)))
    # Normalize 10, 30 and 60, 40, G, 100 to digits 0 through 4.
    occupied = {0,3}
    if 30 in active or 60 in active:
        occupied.add(1)
    if 40 in active:
        occupied.add(2)
    free = {x for x in range(25) if x%5 not in occupied}
    if 100 in active and 40 not in active:
        free.remove(4)
    other = min(M,len(free)*v/5)
    assert v<=other<=M
    joint = M*width(0) - (other*width(0)+(M-other)*width(targets))
    out = (1-M,1-width(0),max(0,(c-f)/(1-f)),joint,Q())
    assert out == check.physical(z,q,j,caps,tag)


def check_test(key,code):
    _,z,level,r,d,e,f,order = key
    tag = code[7]
    original,group,omit,strip = check.request(key,code,"555T")
    qs = range(r,8,2**(level-1))
    odd = z==1 and all(q%2==1 for q in qs)
    first = z==1 and all(q%4==1 for q in qs)
    assert omit == ((tag=="A" and odd) or (tag=="B" and first))
    assert strip == (tag.startswith("X") and odd and d<=448+200*first)
    if z<2:
        for q,j in product(qs,range(9)):
            physical(z,q,j,(d,e,f),tag)
    if group:
        assert z==1 and set(group[:2])=={70,210}
        assert 420 not in group or odd
        assert (330 in group) == (tag=="G")
        assert sum(Q(1000,11*(1000-f)) if m==330 else Q(1000,7*(1000-e))
                   for m in group) <= 1
    if strip:
        assert not group and not omit
        prefix = (10,250,100,60) + (40,)*first
        assert tuple(order[:len(prefix)])==prefix
        assert sum(Q(1,gcd(m,125)) for m in prefix)>=Q(d,1000)
        v = Q(200,1000-d)
        assert Q(3,4)*v+Q(1,4)*(v/5) == Q(160,1000-d)
        for mass,active in activities(original[0]):
            assert all(m in active for m in prefix)
            assert active[330] == (1,0,1)
    return (1,int(bool(group)),int(330 in group),int(omit),int(strip),
            9*len(qs) if z<2 else 0)


counts = assignments()
print("nominal",sum(counts.values()),"cases",sorted(counts.items()))
print("case tests grouped with330 deleted shortened physical")
counts = Counter()
expected = {}
for tag in check.names:
    code = (*check.prod.base[:7],tag)
    counts["labels"] += addresses(code)
    items = json.load(gzip.open(check.here/(tag+".gz")))
    counts.update(k[0] for k,v in items)
    tests = [check_test(k,code) for k,v in items if k[0]=="p"]
    totals = tuple(sum(s) for s in zip(*tests))
    expected[tag] = totals[:-1]
    counts["physical"] += totals[-1]
    print(tag,*totals)
print("records",sorted(counts.items()))
for mode in ("fast","signed"):
    header,*body = (check.here/(mode+".txt")).read_text().splitlines()
    rows = [line.split() for line in body]
    assert [row[0] for row in rows] == list(check.names)
    for tag,*n,margin in rows:
        assert tuple(map(int,n)) == expected[tag] and int(margin)>0
    print(mode,"minimum",min(int(row[-1]) for row in rows))
print("PASS")
