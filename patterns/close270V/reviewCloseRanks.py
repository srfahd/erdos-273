"""Independent check of the binary transports and of the largest high and
pure charges at binary ranks four and above. All arithmetic is exact.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def transport():
    tags=set()
    count=0
    for gap,e,i,p,s in product((0,2,3),range(0,8,2),range(0,8,2),(0,2),range(33)):
        # Sixteenths indexed by t in 0..15 on the large parity.
        # The value 32 represents a missing class, assigned odd residue 1.
        t=s//2
        fixed=s%8==6
        def perm(u):
            a=u
            if (gap==0 or gap==3 and e%4==2) and a%2==0:a^=2
            if u%4==e%4 and e>=4:a^=4
            if u%4==3 and fixed:
                a^=t&12
            return a
        assert perm(e)%8 in (0,2) and perm(i)%2==0
        assert perm(gap)%4==(3 if gap==3 else 2) and perm(3)%4==3
        assert all({perm(j)%n for j in range(n)}==set(range(n))
                   and all(perm(j)%n==perm(j%n)%n for j in range(16))
                   for n in (1,2,4,8,16))
        mask='012' if gap==3 else '013'
        suffix='8E009X' if not fixed else ('0E0093' if perm(e)%8==0 else f'2E00{perm(p)%4}3')
        key=f"{mask}-3-{suffix}"
        code=check.code_for(key)
        address=2*perm(t) if s%2==0 and s<32 else (1 if s==32 else s)
        if fixed:assert address==6
        for m,a in ((352,address%16),(112,2*perm(e)%16),
                    (280,2*perm(p)%8),(336,2*perm(i)%16+16*((1-2*perm(i))%3))):
            assert check.allowed(key,m,a,code,None,check.cut)
        tags.add(key)
        count+=1
    assert tags==set(check.tags)
    print("binary placements",count,"cases",len(tags))


def reconstruct(tag,z,l,u,caps):
    code=check.code_for(tag)
    p=code[11]
    ks=check.choices(p) if z else ((9,9,9,9,9),)
    _,W,P,_=check.envelope(z,l,u,caps,code)
    bybits=list(product((0,1),repeat=3))
    peaks=[]
    grid=list(range(u,16,2**(l-1)))
    unequal=0
    for k in ks:
        y,v,h,r,s=k
        maximum=[]
        for j in range(9):
            terms=[]
            for t in grid:
                even=t%2==0
                a=(208+200*(not z)+200*(t%4==1)+40*(not even)+
                   40*(not z and t%4 in code[-2])+200*(not z and not even)+
                   200*(not z and even and j%3==0)+200*(z and j==y))
                b=min(4,even+(t%8==int(p[0]))+z*(1+(j%3==0)+(j==v)))
                c=1+z+(t%4==3)+(p[5]=="3" and t==3)+z*((j%3==r)+(not even and j%3==s))
                n=min(6-b,1+z-(not z and not even and t%4 in code[-2])+(t%4==int(p[4]))+(not z and even))
                state=(a,b,c,n,0)
                assert check.position(z,t,j,k,code[7:])==state
                _,high,pure,_=check.cell(z,caps,*state)
                terms.append((*high,pure))
            if 3 in grid:
                unequal+=terms[grid.index(3)]!=terms[grid.index(11)]
            maximum.append(tuple(map(max,zip(*terms))))
        peaks.append(tuple(zip(*maximum)))
    for i,bits in enumerate(bybits):
        assert W[bits,4,False]==max(max(r[i]) for r in peaks)
        assert W[bits,4,True]==max(sum(sorted(r[i])[:6],Q())/6 for r in peaks)
    assert P[4,False]==max(max(r[8]) for r in peaks)
    assert P[4,True]==max(sum(r[8],Q())/9 for r in peaks)
    return 9*len(ks),unequal


def main():
    check.core.tables(Path(sys.argv[1]))
    check.install()
    transport()
    cases=set()
    for tag,cert in check.certificates().items():
        for key,w in cert:
            if key[0]!='p' or key[1]>1:continue
            _,z,l,u,d,e,f,order=key
            cases.add((tag,z,l,u,(d,e,f)))
    counts=[reconstruct(*case) for case in sorted(cases)]
    print("profiles",len(cases),"binary rows",sum(n for n,v in counts))
    print("rows with different charges on 3 and 11",sum(v for n,v in counts))
    print("deepest bounds verified",18*len(cases))
    print("PASS")


if __name__=="__main__":
    main()
