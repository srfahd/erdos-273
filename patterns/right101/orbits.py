"""Cross-check 352 normalization by enumerating the residual binary tree group."""
from itertools import product
from collections import Counter
from math import gcd
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as t
else:
    import check as t

perms=[]
for root,pairs in product((0,2),product((0,4),repeat=4)):
    # Quarters inside half 0 are interchangeable. 40 fixes quarter 1 of half 1.
    def stem(u):
        return u ^ (root if u%2==0 else 0) ^ pairs[u%4]
    # The last binary choice changes only label 352 here. Replacing relevant
    # final bit by 0 is equivalent to minimizing its coordinate separately.
    perm=tuple(stem(j) for j in range(16))
    assert set(perm)==set(range(16))
    assert all(perm[j]%2==j%2 and (j%4==1)==(perm[j]%4==1) for j in range(16))
    assert all((perm[j]-perm[k])%m==0 for m in (2,4,8)
               for j,k in product(range(16),repeat=2) if (j-k)%m==0)
    perms.append(perm)
assert len(set(perms))==32
def normalize(x,y,v,w):
    if x%2:
        return "S"+("C" if v else "A")
    h,q,b=min((p[x//2]%8,p[y//2]%4,p[w//2]%8) for p in perms)
    if h:
        assert h in (1,3)
        return "H"+str(h)
    assert h==0
    if q==1:
        return "Q1"
    if v:
        return "Q"+str(q)+"C"
    if q==3:
        return "Q3A"+("s" if w%2 else str(b))
    return "Q"+str(q)+"A"

cases=Counter(normalize(x,y,v,w) for x,y,v,w in product(range(16),range(0,8,2),range(2),range(32)))
assert sum(cases.values())==4096 and set(cases)==set(t.tags)|{"Q3A3"}
assert cases["Q3A3"]==16
print("Q3A",[(tag,n) for tag,n in sorted(cases.items()) if tag.startswith("Q3A")])
for tag in t.tags:
    code=t.code_for(tag)
    assert code[0]!=code[1] and code[4]==0
    for m in (112,88,250,352,270):
        for r in range(gcd(m,144)):
            expected=(
                (r%16==0 if tag[0]=="Q" else (r%16==2*int(tag[1]) if tag[0]=="H" else r%2==1)) if m==112 else
                (r%8==2*int(tag[1]) if tag[0]=="Q" else r%2==0) if m==88 else
                ((r%2==("C" in tag)) if "A" in tag or "C" in tag else True) if m==250 else
                ((r%2==1 if tag[-1]=="s" else r%16==2*int(tag[-1])) if tag.startswith("Q3A") else True) if m==352 else
                r%6==0)
            for cut in t.cuts:
                assert t.allowed(m,r,code,None,cut)==expected
    for z,b,j in product(range(2),range(16),range(9)):
        pos={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),60:(0,0),66:(0,1),100:(2,0),126:(0,1),150:(0,0),270:(0,0)}
        if tag[0]=="Q":pos.update({112:(0,0),88:(2*int(tag[1]),0)})
        if tag[0]=="H":pos[112]=(2*int(tag[1]),0)
        if "A" in tag:pos[250]=(0,0)
        if tag.startswith("Q3A") and tag[-1]!="s":pos[352]=(2*int(tag[-1]),0)
        widths=[gcd(m,385**3) for m,(x,y) in pos.items() if not (2*b-x)%gcd(m,32) and not (z+3*j-y)%gcd(m,27)]
        assert t.position(z,b,j,0,code[14:])==(sum(1000//u for u in widths if u%5==0),widths.count(7),widths.count(11))
print("PASS")
