"""Independent enumeration after the five-digit table and presence of 352."""
from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root=Path(__file__).resolve().parents[1]
sizes={"outside352W":10,"column420W":2,"left420W":14,"union420W":1,
       "end420KW":49,"end420HW":36}


def preserves(values,levels):
    assert set(values)==set(range(len(values)))
    for n in levels:
        assert all((i-j)%n==0 if (x-y)%n==0 else (i-j)%n!=0
                   for i,x in enumerate(values) for j,y in enumerate(values))


def binary():
    # The eighths of 112 and 336, quarter of 280, eighth of 240 and x of 352.
    # x, unlike the preceding t indices, may initially have either parity.
    seen=Counter()
    for a,b,q,e,x in product(range(0,8,2),range(0,8,2),(0,2),(3,7),range(32)):
        inside=x%8==6
        odd=(x//2 if inside else e)^3
        def image(t):
            if t%2:
                return t^odd if t%4==3 else t
            s=t^a
            return s^4 if b^a==6 and s%4==2 else s
        vals=[image(t) for t in range(16)]
        preserves(vals,(2,4,8,16))
        assert image(a)==0 and image(b) in (0,2,4)
        assert image(q)%4 in (0,2) and image(e)%8 in (3,7)
        assert all(image(t)%4==t%4 for t in range(1,16,2))
        if inside:
            assert image(x//2)==3
        else:
            assert image(e)%8==3 and (x%2 or 2*image(x//2)%8!=6)
        seen[inside,image(e)%8,image(b),image(q)%4]+=1
    assert sum(seen.values())==2048
    return seen


def ternary():
    # The half of 396, the thirds of 198 and 396 and the ninth of 378.
    seen=Counter()
    for h,y,p,u in product(range(2),range(3),range(3),range(9)):
        # Rotate ninths inside each third while preserving the third of 126.
        normal=[]
        for swap in (False,True):
            perm=[(3-j%3 if swap and j%3 else j%3)+3*((j//3-u//3)%3)
                  for j in range(9)]
            preserves(perm,(3,9))
            assert perm[0]%3==0
            normal.append((perm[y]%3,perm[p]%3,perm[u]))
        Y,P,U=min(normal)
        assert (Y,P) in ((0,0),(0,1),(1,0),(1,1),(1,2))
        assert (U==0)==(u%3==0)
        # When only the ninth is prescribed we may choose the other permutation.
        assert min(r for _,_,r in normal)==int(u%3!=0)
        seen[h,Y,P,int(U!=0)]+=1
    assert sum(seen.values())==162
    return seen


def final(e,i,q,h,y,p,u,d,half,region,c):
    # d and c denote the digits of 420 and 210. The digit of 70 is J.
    if region==0:
        if half:return "column420W","31"
        if d in ("10","30","D"):return "privacy",d
        if d=="G":return "column420W","30"
        assert d=="J"
        return "left420W",f"{e}{y}{h}{p if h else 9}"
    if half:
        if d not in ("J",c):return "union420W","T30"
        prefix=f"{e}{i if h else 9}{h}"
        if u:return "end420KW",prefix+"9919"
        if y!=p:return "end420KW",prefix+f"{y}{p}99"
        stem=prefix+f"{y}{p}0"
        return "end420KW",stem+str(q if stem=="721110" else 9)
    if not h:return "end420HW",f"{e}90{y}999"
    if y==p==0:return "end420HW",f"{e}910099"
    return "end420HW",f"{e}{i}1{y}{p}{9 if y!=p else 8*u}9"


def records(block):
    tags=set()
    for mode in ("fast","signed"):
        path=root/block/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert all(int(r[-1])>0 for r in rows)
        names={r[0] for r in rows}
        assert len(names)==len(rows)==sizes[block]
        if tags:assert tags==names
        tags=names
    return tags


def run():
    bins,thirds=binary(),ternary()
    digits=("10","30","D","G","J")
    tail=tuple(product(digits,range(2),range(2),digits[:-1]))
    assert len(tail)==80
    counts={block:Counter() for block in (*sizes,"privacy")}
    for ((inside,e,i,q),w),((h,y,p,u),v) in product(bins.items(),thirds.items()):
        if not inside:
            if not h:tag="9909"
            elif not i:tag="0919"
            elif not y:tag=f"{i}019"
            else:tag=f"{i}11{p}"
            counts["outside352W"][tag]+=v*w*len(tail)
            continue
        for args in tail:
            block,tag=final(e,i,q,h,y,p,u,*args)
            counts[block][tag]+=v*w
    assert set(counts["privacy"])=={"10","30","D"}
    print("binary",sum(bins.values()),"half and ternary",sum(thirds.values()),
          "digits and location",len(tail))
    for block in sizes:
        c=counts[block]
        assert set(c)==records(block)
        print(block,len(c),sum(c.values()))
    print("private point at 420",sorted(counts["privacy"].items()))
    total=sum(sum(c.values()) for c in counts.values())
    assert total==2048*162*80
    print("tags",sum(sizes.values()),"nominal placements",total)
    print("PASS")


if __name__=="__main__":
    run()
