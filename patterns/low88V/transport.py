"""Transport unnormalized quarters, eighths, thirds and ninths."""
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
from itertools import product
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from low88V import check as t
counts=Counter()
patterns={}
orbits={tag:set(t.choices(tag[6:])) for tag in t.tags}
for missing,r,e in product((0,2,3),range(4),range(0,8,2)):
    swap = missing==0 or (missing==3 and r==2)
    def f(x):return x^2 if swap and x%2==0 else x
    A="".join(map(str,sorted(f(q) for q in range(4) if q!=missing)))
    b=f(r)
    if b not in (0,1):continue
    h2=f(e)%4
    def g(x):return f(x)^4 if f(x)%4==h2 and f(e)>=4 else f(x)
    assert g(e)==h2
    assert {g(i) for i in range(8)}==set(range(8))
    assert all((i%2,(i%4==r),(i%4==1),(i%4!=missing))==(g(i)%2,g(i)%4==b,g(i)%4==1,str(g(i)%4) in A) for i in range(8))
    for c,v,d,r11,s11 in product(range(3),range(3),range(2),range(3),range(3)):
        for y,h in product(range(3),range(3)):
            # Full ninth positions used only via their thirds, except the
            # two remaining digits of y, each independently interchangeable.
            first=list(dict.fromkeys([c,v,r11,s11,0,1,2]))
            vv=first.index(v)
            rr=first.index(r11)
            ss=first.index(s11)
            h180=int(y!=h)
            unique=len({rr,ss,0})==3
            if b==1:
                code="88A"
                ss=9
            elif d==0:code="80C" if unique else "80H"
            elif rr==ss:code="81B"
            elif unique:code=str(h2)+"1C"
            else:code=("8" if A=="012" else str(h2))+"1D"
            idx=(vv,rr,ss)
            for letter in ("D","F"):
                tag=f"{A}-{b}-{letter}{h180}{code}"
                assert idx in orbits[tag],(tag,idx)
                counts[tag]+=1
                patterns.setdefault(tag,set()).add(idx)
assert counts.keys()==set(t.tags) and len(counts)==60
print("joint raw addresses modulo ninth permutations",sum(counts.values()),"cases",len(counts))
n=0
fold=Counter()
for tag in counts:
    A,q,p=tag.split("-")
    code=t.code_for(tag)
    assert patterns[tag]==orbits[tag]
    for z in range(2):
        tags=set()
        for k in patterns[tag]:
            v,r,s=k
            tbl=[]
            for j in range(9):
                lens=[]
                for u in range(8):
                    rows5=1+(not z)+(u%4==1)+(z==0 and u%2)+(z==0 and u%2==0 and j%3==int(p[1]))+(z==0 and j==0)
                    lifts25=u%2+(z==0 and str(u%4) in A)
                    old=8+200*rows5+40*lifts25
                    saving=0
                    if z==j==0:
                        if p[0]=="D" and u%4==1:saving=200
                        if p[0]=="F" and u%4!=1:saving=40*lifts25
                    a=old-saving
                    b=int(u%2==0)+int(u==int(p[2]))+z*(1+(j%3==0)+(j==v))
                    c=1+(u%4==int(q))+z*(1+(j%3==r)+(j%3==s and u%2==int(p[3])))
                    marks=1+z-(z==0 and u%2 and str(u%4) in A)
                    data=(a,min(4,b),c,marks,saving)
                    assert data==t.position(z,u,j,k if z else 9,code[7:]),(tag,z,u,j,k,data)
                    n+=1
                    if z:
                        assert a<=648 and 2==marks and b<=5 and c<=5
                    elif a>800:
                        fold[(a,b,marks,saving)]+=1
                        if a>=1000:assert (a,b,marks,saving)==(1088,0,0,0) and p[0]=="F"
                    lens.append(a)
                tbl.append(tuple(lens))
            tags.add(tuple(sorted(tbl)))
        assert len(tags)==1
print("physical",n,"sorted 5 bands fixed",sorted(fold))
print("PASS")
