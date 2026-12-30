"""Independent physical envelope checks across placements, including the effective cache keys."""
from itertools import product
from collections import Counter
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def transport():
    bins=Counter()
    count=0
    for gap,e,i,s in product((0,2,3),range(0,8,2),range(0,8,2),range(33)):
        def f(u):
            x=u
            if (gap==0 or gap==3 and e%4==2) and u%2==0:x^=2
            if u%4==e%4 and e>=4:x^=4
            if u%4==i%4!=e%4 and i>=4:x^=4
            if u%4==3 and s%8==6:x^=s//2&12
            return x
        for n in (1,2,4,8,16):
            assert {f(y)%n for y in range(n)}==set(range(n))
            assert all(f(y)%n==f(y%n)%n for y in range(16))
        mask='012' if gap==3 else '013'
        assert all((u%4!=gap)==(str(f(u)%4) in mask) for u in range(16))
        a,b=f(e)%8,f(i)%8
        assert a in (0,2) and b in (a,a+4,2-a)
        if gap==3:assert a==0
        q=s%8==6
        slot=2*f(s//2) if s%2==0 and s<32 else 1 if s==32 else s
        if q:assert slot==6
        tag=f"{mask}-3-D0{a}1C{b}"+("3" if q else "X")
        bins[mask,a,b,"3" if q else "X"]+=1
        code=check.code_for(tag)
        for m,r in ((352,slot%16),(336,2*b+16*((1-2*b)%3)),(112,2*a)):
            assert check.allowed(tag,m,r,code,None,check.cut)
        count+=1
    print("binary placements",count,"joint representatives",len(bins))
    return bins


def profile(z,t,j,k,p,mask):
    v,r,s=k if z else (9,9,9)
    active=t%4
    first=str(active) in mask
    even=not t%2
    rows=1+(not z)+(active==1)+(not z and not even)+(not z and j==0)
    rows+=not z and even and j%3==int(p[1])
    lifts=(not even)+(not z and first)
    saved=0
    if not z and not j:
        if p[0]=='F' and active!=1:
            saved=40*lifts
            lifts=0
        if p[0]=='D' and active==1:
            rows-=1
            saved=200
    a=200*rows+40*lifts+8
    b=even+(t%8==int(p[2]))+z*(1+(j%3==0)+(j==v)+(t%8==int(p[5])))
    c=1+z+(active==3)+(p[6]=='3' and t==3)
    c+=z*((j%3==r)+(t%2==int(p[3]) and j%3==s))
    n=2 if z else int(even or not first)
    return a,b,c,n,saved


def joint(bins):
    # Normalize the region of 30 independently of the region of 42.
    first=Counter()
    for y,h,d in product(range(9),range(3),'DF'):
        e=(h-y)%3
        first[d,min(e,(-e)%3)]+=1
    second=Counter()
    for c,v,r,s,u in product(range(3),range(9),range(3),range(3),range(2)):
        order=list(dict.fromkeys((c,v%3,r,s,0,1,2)))
        triple=tuple(order.index(x) for x in (v%3,r,s))
        if c!=r and c!=s and r!=s:letter='C'
        elif not u:letter='H'
        elif r==s:letter='B'
        else:letter='D'
        second[u,letter,triple]+=1
    selected=Counter()
    for (mask,a,b,w),N in bins.items():
        for (d,h),B in first.items():
            for (u,l,triple),C in second.items():
                digit=b if (u,l)==(1,'C') else 9
                selected[f"{mask}-3-{d}{h}{a}{u}{l}{digit}{w}",triple]+=N*B*C
    want={(tag,k) for tag in check.tags for k in check.choices(tag[6:])}
    assert set(selected)==want
    assert sum(selected.values())==sum(bins.values())*9*3*2*3*9*3*3*2
    print("joint placements",sum(selected.values()),"cases",len(check.tags),"case and orbit pairs",len(want))


def inspect():
    counts=Counter()
    states=set()
    fees=set()
    weights=check.certificates()
    for tag in check.tags:
        mask,q,p=tag.split('-')
        sample=check.code_for(tag)[7:]
        for z in range(2):
            # For comparison, substitute exactly the discarded fields.
            alternate=('D0'+p[2:4]+'U'+p[5:]) if z else (p[:3]+'8A9'+p[6:])
            ext=sample[:4]+(alternate,)+sample[-2:]
            caps={tuple(key[4:7]) for key,w in weights[tag] if key[:2]==['p',z]}
            K=check.choices(p) if z else (9,)
            for k,t,j in product(K,range(16),range(9)):
                a,b,c,n,s=profile(z,t,j,k,p,mask)
                assert b<=6 and c<=6 and min(b,4)+n<=6 and c+z<=10
                assert not z or n==2 and a<=648
                assert a<=800 or not b or (n==1 and a in (808,848))
                assert a<1000 or not b and n==0
                expected=(a,min(b,4),c,n,s)
                assert check.position(z,t,j,k,sample)==check.position(z,t,j,k,ext)==expected
                counts[z]+=1
                counts['c6']+=c==6
                counts['b6']+=b==6
                states.add((z,*expected))
                fees.update((z,cap,*expected) for cap in caps)
    print("physical profiles",len(states),"positions",counts[0],counts[1])
    print("positions with six 7-columns",counts["b6"],"six 11-columns",counts["c6"])
    for args in fees:check.cell(*args)
    print("cell evaluations",len(fees))


if __name__=="__main__":
    joint(transport())
    inspect()
    print("PASS")
