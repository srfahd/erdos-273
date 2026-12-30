"""Audit physical profiles and mixed supports."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from joint378.audit import compare as ranks
from anchor02.audit import compare
from together.prefix import direct,split


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    h,d,q,s,u,v=check.choices(tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*q),100:(4,2),112:(4,0),180:(4,0),240:(16,6),250:(2,0),280:(4,0),420:(2,0)}
    binary[396]=(4,2*h)
    if s!=9:binary[280]=(8,2*s)
    if u!=8:binary[112]=(16,2*u)
    if v!=9:binary[336]=(16,2*v)
    zones={240:{0},30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{0},210:{4}}
    for m in (198,270,330,336,378,396,462):zones[m]={4}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    count=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        count+=g
    return count


@cache
def physical(tag,z,t,j,k):
    h,d,q,s,u,v=check.choices(tag)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*q,0),100:(2,0),126:(0,1),
            210:(0,1),180:(0,0),250:(0,0),270:(0,1+3*(k//9)),
            330:(0,1),378:(0,1+3*(k%9))}
    if t%4!=1:points[150]=(0,0)
    points[240]=(6,0)
    points[198]=(0,1+3*d)
    points[396]=(2*h,1+3*d)
    if s!=9:points[280]=(2*s,0)
    if u!=8:points[112]=(2*u,0)
    if v!=9:points[336]=(2*v,1)
    live={m:gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0}
    v=list(live.values())
    a=sum(1000//x for x in v if x in (5,25,125))
    if 60 in live and 40 not in live:
        v.remove(live[70])
    assert v.count(55)==z
    b=min(4,v.count(7))
    return a,b,v.count(11),min(v.count(35),6-b)


def standard(z,caps,a,b,c,n):
    return check.bound(z,caps,a,b,c,n,z==1 and 7*(1000-caps[1])>=2000)


@cache
def profile(z,caps,a,b,c,n):
    H,F,P,C=standard(z,caps,a,b,c,n)
    if n:
        compare(standard,z,caps,a,b,c,n,z)
    else:
        assert z==0 and a in (688,888) and b==0
        lengths=Q(min(a,800),1000),Q(b,7),Q(c,11)
        delta=[Q(d,1000) for d in caps]
        losses=[max(0,L-d)/(1-d) for L,d in zip(lengths,delta)]
        widths=[1/(p*(1-d)) for p,d in zip((5,7,11),delta)]
        from math import prod
        h=tuple(prod(1 if bit or w==1 else 1-L/(1-w)
                     for bit,L,w in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
        p=prod(1-L for L in losses)
        credit=(1-losses[0])*losses[1]*losses[2]
        assert (H,F,P,C)==(losses[0],h,p,credit)
    if a>800:
        assert (z,a,n) in ((0,848,1),(0,888,0)) and b==0
        d,e,f=caps
        B=Q(max(0,(b+n)*1000-7*e),7*(1000-e))
        W=Q(max(0,c*1000-11*f),11*(1000-f))
        P=Q(1000-a,1000-d)*(1-B)*(1-W)
    assert check.cell(z,caps,a,b,c,n)==(H,F,P,C)


def orbit():
    tags=set()
    count=0
    # Eighths of 240, 112 and 336, quarters of 88 and 280,
    # half of 396, thirds of 126, 198 and 180.
    for a,b,c,q,s,h,x,y,z in product((3,7),range(0,8,2),range(0,8,2),range(4),
                                     (0,2),range(2),range(3),range(3),range(3)):
        def f(t):
            if t%2:return t^4 if t%4==3 and a==7 else t
            shift=2 if q==2 or q%2 and s==2 else 0
            return t^shift^(4 if (b%4==t%4 and b>=4) or (b%4!=t%4 and c%4==t%4 and c>=4) else 0)
        assert sorted(map(f,range(8)))==list(range(8))
        assert all(f(t)^4==f(t^4) and f(t)%2==t%2 for t in range(8))
        assert f(a)==3 and f(1)%4==1
        r=f(q)%4
        if r:assert f(s)%4==0
        # Independently normalize the third in region zero.
        assert {(t-z)%3 for t in range(3)}==set(range(3))
        permutation=[x] if x==y else [x,y]
        permutation+=sorted(set(range(3))-set(permutation))
        assert permutation.index(x)==0
        d=permutation.index(y)
        tag=f"{h}{d}{r}{0 if r else 9}"
        if tag=="1130":tag+=f"{f(b)}{f(c)}"
        tags.add(tag)
        count+=1
    assert tags==set(check.tags)
    print("placements",count)


def run():
    assert sys.argv[3:]==["--signed"]
    orbit()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,splits,samples={},set(),{}
    reduced=Counter()
    ks=tuple(k for k in range(81) if k%3==0)
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            used,req=check.request(key,code,check.cut)
            assert len(used)<=1
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4!=1) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            retained=sum(z!=0 or t%4!=3 for t in grid)
            assert bool(used)==bool(retained)
            assert sum(min(len(grid),2**(5-d)) for d in used)==len(used)*retained
            tail=absent if used else absent+(70,)
            assert job[2]==tuple(m for m in order if m not in tail)+tail
            if hits:
                assert sum(min(len(grid),2**(5-d)) for d in depths)==len(depths)*hits
            if z==0:
                assert l>=2
                if not retained:reduced["absent"]+=1
                elif retained<len(grid):reduced["halved"]+=1
            if z==1 and 7*(1000-e)>=2000:
                grouped+=1
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(grid,range(9),ks if z else (9,)):
                    args=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==args
                    profile(z,caps,*args)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",profile.cache_info().currsize,
          "rank",ranks.cache_info().currsize)
    print("absent",reduced["absent"],"halved",reduced["halved"])
    for req,size in splits:
        assert split(req,size)=={0:517}
    for req in samples.values():
        assert direct(req)=={0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("tests",sum(v[0] for v in totals.values()),"grouped",sum(v[1] for v in totals.values()))
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(check.tags)
        margins={}
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert totals[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0
            margins[tag]=int(t)
        print(mode,"minimum",min((v,t) for t,v in margins.items()))
    print("PASS")


if __name__=="__main__":
    run()
