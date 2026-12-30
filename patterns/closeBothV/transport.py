"""Explicitly transport both sets of binary and ternary choices."""
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
from itertools import product
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from closeBothV import check as t
counts=Counter()
patterns={}
orbits={p:set(t.choices(p)) for p in ("0","2","2A","2B","2C","2D")}
for missing,r,e in product((0,2,3),range(4),range(0,8,2)):
    swap = missing==0 or (missing==3 and r==2)
    def f(x):return x^2 if swap and x%2==0 else x
    # Transport 88, 112 and the witness quarters by a common binary map.
    A="".join(map(str,sorted(f(q) for q in range(4) if q!=missing)))
    b=f(r)
    h2=f(e)%4
    def g(x):return f(x)^4 if f(x)%4==h2 and f(e)>=4 else f(x)
    assert g(e)==h2
    assert {g(i) for i in range(8)}==set(range(8))
    assert all((i%2,(i%4==r),(i%4==1),(i%4!=missing))==(g(i)%2,g(i)%4==b,g(i)%4==1,str(g(i)%4) in A) for i in range(8))
    for c,h,y,v,d,r11,s11 in product(range(3),range(3),range(9),range(9),range(2),range(3),range(3)):
        if y%3==h:continue
        # Simultaneously transport all thirds, then the two ninths.
        perm=list(dict.fromkeys([c,y%3,h,0,1,2]))
        tr=lambda i:perm.index(i%3)
        vv=tr(v)+3*(v!=y and tr(v)==tr(y))
        assert (v==y)==(vv==tr(y))
        p=str(h2)
        if A=="013" and b==3 and h2==2:
            if d==0:p+="A"
            elif r11==s11:p+="B"
            elif c!=r11 and c!=s11:p+="C"
            else:p+="D"
        tup=(tr(y),tr(h),vv,tr(r11),tr(s11) if len(p)>1 else 9)
        assert tup in orbits[p]
        tag=f"{A}-{b}-{p}"
        counts[tag]+=1
        patterns.setdefault(tag,set()).add(tup)
assert tuple(sorted(counts))==tuple(sorted(t.tags)) and len(counts)==17
print("joint raw addresses",sum(counts.values()),"cases",len(counts))
print(sorted(counts.items()))
print("ternary orbit sizes",{k:len(v) for k,v in orbits.items()})
n=0
for tag in counts:
    A,q,p=tag.split("-")
    code=t.code_for(tag)
    assert patterns[tag]==orbits[p]
    # Check every physical scale relevant to the mixed and pure certificates.
    for z in range(2):
        tags=set()
        for k in patterns[tag]:
            y,h,v,r,s=k
            tbl=[]
            for j in range(9):
                lens=[]
                for u in range(8):
                    rows5=1+(not z)+(u%4==1)+(z==0 and u%2)+(z and u%2 and j%3==h)+(z and j==y)
                    lifts25=u%2+(z==0 and str(u%4) in A)
                    a=8+200*rows5+40*lifts25
                    b=int(u%2==0)+int(u==int(p[0]))+z*(1+(j%3==0)+(j==v))
                    c=1+(u%4==int(q))+z*(1+(j%3==r)+(len(p)>1 and j%3==s and u%2==(p!="2A")))
                    marks=1+z-(z==0 and u%2 and str(u%4) in A)
                    data=(a,min(4,b),c,marks,0)
                    assert data==t.position(z,u,j,k if z else 9,code[7:]),(tag,z,u,j,k,data)
                    n+=1
                    if z:
                        assert a<=648 and 2==marks and b<=5 and c<=5
                    elif a>800:assert a==888 and b==0 and marks==0
                    lens.append(a)
                tbl.append(tuple(lens))
            tags.add(tuple(sorted(tbl)))
        assert len(tags)==1
print("physical",n,"sorted 5 bands fixed")
print("PASS")
