"""Independent check by disjoint blocks and direct board masks."""
from collections import Counter
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions")

# Residues represented as integers, independent of check.py's CRT table.
F=(21441,75747,148533,127239,22737,140547,140757,122487,
   84249,161613,31881,83373,116121,1293,105321,156813,23241)
fixed={10:5,22:21,28:9,40:11,70:17,88:55,100:79,112:29,
       250:149,280:221,672:117,1008:921,2016:657}
labels=(336,378,396,462,330,198,66,126,210,42)
L=166320
M=8316000


def partition():
    multi={}
    for m in labels:
        groups=[]
        for i,x in enumerate(F):
            if any((x-y)%m==0 for y in F[:i]):continue
            hits=[j for j,y in enumerate(F) if (x-y)%m==0]
            for n in range(2,len(hits)+1):
                for block in combinations(hits,n):
                    groups.append(block)
        multi[m]=groups
    counts=Counter()
    winners=[]
    def visit(i,used,chosen):
        if i==len(labels):
            gain=len(used)-len(chosen)
            counts[gain]+=1
            if gain>=7:winners.append(chosen)
            return
        visit(i+1,used,chosen)
        m=labels[i]
        for group in multi[m]:
            if used.isdisjoint(group):
                visit(i+1,used.union(group),chosen+((m,group),))
    visit(0,set(),())
    print("disjoint choices by saving",sorted(counts.items()))
    assert winners==[((126,(8,9)),(210,(4,5,6,7)),(42,(0,1,2,3)))]
    print("only winning blocks",winners[0])
    for m in labels[:7]:
        for x in F[10:]:
            assert [v for v in F if v%m==x%m]==[x]


def boards():
    # Visit every integer on the four fibres and remove the union of
    # every possible non-grid mask. Compare to removing none of them.
    prime11=(66,198,330,396,462)
    fixed11=(22,88,250)
    for q in range(4):
        witness=next(u for u in range(864) if u%32==1+2*q and u%27==F[q]%27)
        lo,hi=set(),set()
        for x in range(witness,M,864):
            if any(x%m==fixed[m] for m in fixed11):continue
            if x%L not in F and not any(x%m==v for m,v in fixed.items()):continue
            hi.add((x%25,x%7))
            if all((x-v)%d for v in F[10:] for d in prime11):
                lo.add((x%25,x%7))
        assert lo==hi
        keep=[{(a%5,j) for a,j in lo if a!=lift} for lift in
              (range(25) if q%2 else (None,))]
        counts=Counter()
        for pts in keep:
            for rows in combinations(range(5),1+(q==1)):
                for cols in combinations(range(7),1+(q%2==0)):
                    rem=pts-set((i,j) for i in rows for j in range(7))
                    rem-=set((i,j) for i in range(5) for j in cols)
                    counts[len(rem)]+=1
        print("quarter",q,"size",len(lo),"choices",sum(counts.values()),
              "minimum",min(counts),"attained",counts[min(counts)])
        assert min(counts)==2+(q==2)


if __name__=="__main__":
    partition()
    boards()
    print("PASS")
