"""Cross-check exact scope of close270, close553, prefix270 and side101 together."""
from pathlib import Path
from itertools import product
from collections import Counter

def successful(directory):
    data=[]
    for mode in ("fast","signed"):
        table=(Path(__file__).resolve().parent.parent/directory/(mode+".txt")).read_text().splitlines()[1:]
        data.append(set())
        for row in table:
            f=row.split()
            assert int(f[-1])>0
            if len(f)==7:
                assert int(f[-1])==int(f[-2])+int(f[-3])
            key=tuple(f[:-3]) if len(f)<7 else tuple(f[:2])
            assert key not in data[-1]
            data[-1].add(key)
    assert data[0]==data[1]
    return data[0]
prefix=successful("prefix270")
side=successful("side101")
large={555:successful("close270"),553:successful("close553")}
seen=set()
summary=Counter()
for geometry in (555,553):
    cut=f"{geometry}T"
    for a,b,h,p,r in product(range(2),range(4),range(2),range(2),range(2)):
        # a = half of 28. b = quarter of 40. h and p = halves of 60 and 100.
        # r = small parity indicator for 250.
        s=b%2^a
        bits=f"{s}{h^a}{p^a}"
        # Binary permutation fixes the normalized half of 28 and quarter of 40.
        base=b^s
        assert base%2==a and b^base==s
        for third,zone,row in product(range(3),range(2),range(9)):
            where="R" if zone==0 else f"L{int(row%3!=third)}"
            for i,k in product(range(16),range(4)):
                # i is the transformed residue of 112 modulo 16. k is quarter of 88.
                t=(i//2)^base
                if i%2:
                    suffix="S"
                elif t%2:
                    suffix=f"H{t%4}"
                else:
                    t88=k^base
                    suffix=f"Q{(t88^(0 if t88%2 else t))%4}"
                methods=[]
                if bits=="111" and not r:
                    alt=(where+suffix,)
                    if alt in large[geometry]:
                        methods.append(("large",cut,*alt))
                if bits=="101" and zone==1:
                    if (cut,where+suffix) in side:
                        methods.append(("side",cut,where+suffix))
                name="C" if bits=="111" and r else bits
                if (cut,name+"-"+where) in prefix:
                    methods.append(("prefix",cut,name+"-"+where))
                success=(bits=="111" or bits=="101" and zone==1 or
                         geometry==555 and (bits in ("000","001") or zone==1))
                assert len(methods)==int(success)
                seen.update(methods)
                summary[cut,methods[0][0] if methods else "remaining"]+=1
assert len(seen)==len(prefix)+len(side)+sum(map(len,large.values()))==90
print("distinct comparisons",len(seen))
print("choices",sum(summary.values()))
print(sorted(summary.items()))
