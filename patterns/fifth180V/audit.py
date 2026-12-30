"""Audit addresses, sorted profiles, grouped prefixes and the width-three-eighths rule."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,prod
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check
from anchor02.audit import compare
from joint378.audit import compare as ranks
from sixQuarters.split import direct as average
from together.prefix import direct, split
cell=check.cell

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    mask, q, p = tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),p,tuple(map(int,mask)),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),88:(8,2*int(q)),
            100:(4,2),112:(4,0),250:(2,0),280:(4,0),336:(4,0)}
    if p[1]!="8":binary[112]=(16,2*int(p[1]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{5},198:{4},210:{4},
           240:{0,4},270:{4 if p[0]=="R" else 0},330:{4},336:{0,4},378:{4},396:{4},
           420:{0,4},462:{4},600:{0,4}}
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        addresses={i for i in range(r,144,d) if i%6 in choices}
        if m==420:
            addresses={i for i in addresses if i%6!=0 or i%4==0}
            assert {i%12 for i in addresses}=={0,4,10}
        if m==600:
            addresses={i for i in addresses if i%6!=4 or i%4==2}
            assert {i%12 for i in addresses}=={0,6,10}
        expected={i%g for i in addresses}
        assert expected=={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)},(tag,m)
        count+=g
    return count


@cache
def physical(tag,z,t,j,k):
    mask,q,p=tag.split("-")
    y,v=k if z and p[0]=="R" else (0,k if z else 0)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*int(q),0),100:(2,0),
            126:(0,1),210:(0,1),250:(0,0),
            270:(0,1+3*y if p[0]=="R" else 0),330:(0,1),378:(0,1+3*v)}
    if p[1]!="8":points[112]=(2*int(p[1]),0)
    if str(t%4) in mask:points[150]=(0,0)
    live={m:gcd(m,385**3) for m,(x,w) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-w)%gcd(m,27)==0}
    assert (330 in live)==(z==1)
    if 60 in live and 150 in live:del live[70]
    total = sum(1000//x for x in live.values() if x in (5,25,125))
    if 270 in live:
        if tag[6]=="D" and 40 in live:
            assert {10,30,40,60}<=live.keys()
            del live[270]
        if tag[6]=="F" and 40 not in live:
            # All lifted cells of 150 and 100 fall inside the row of 270.
            # Only charge a saving for a label in the nominal comparison.
            live.pop(150,None)
            live.pop(100,None)
    factors = list(live.values())
    a = sum(1000//x for x in factors if x in (5,25,125))
    b=factors.count(7)
    if b>4:
        assert b==5 and all(m in live for m in (28,42,112,126,378))
        b-=1
    return a,b,factors.count(11),factors.count(35),total-a


@cache
def profile(z,caps,a,b,c,n,s):
    if n:
        compare(check.raw,z,caps,a,b,c,n,z)
        H,F,P,C=check.raw(z,caps,a,b,c,n)
    else:
        assert z==b==0
        lengths=Q(min(a,800),1000),Q(b,7),Q(c,11)
        delta=[Q(d,1000) for d in caps]
        losses=[max(0,L-d)/(1-d) for L,d in zip(lengths,delta)]
        widths=[1/(p*(1-d)) for p,d in zip((5,7,11),delta)]
        H=losses[0]
        F=tuple(prod(1 if bit or w==1 else 1-L/(1-w)
                     for bit,L,w in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
        P=(1-H)*(1-losses[2])
        C=Q(max(0,a-1000),1000-caps[0])
        assert (H,F,P,C)==check.raw(z,caps,a,b,c,n)
    d,e,f=caps
    C+=Q(s-min(s,max(0,d-a)),1000-d)
    if a>800:
        assert z==b==0 and n<=1
        gamma7=1-Q(max(0,1000*n-7*e),7*(1000-e))
        gamma11=1-Q(max(0,1000*c-11*f),11*(1000-f))
        P=Q(max(0,1000-a),1000-d)*gamma7*gamma11
        if a>=1000:
            F=(Q(),)*8
    assert cell(z,caps,a,b,c,n,s)==(H,F,P,C)


def coverage():
    cases=set()
    tags=set(check.tags)
    assert len(tags)==len(check.tags)
    for missing,r,z in product((0,2,3),range(4),range(2)):
        swap=missing==0 or (missing==3 and r==2)
        q=(2,1,0,3)[r] if swap else r
        a="012" if missing==3 else "013"
        for eighth in (0,2,4,6):
            rep=(eighth%4) ^ (2*swap)
            for p in ("R" if z else "DF"):
                h=rep if check.split(a,q,p) else 8
                cases.add(f"{a}-{q}-{p}{h}")
    assert cases==tags
    # Third 0 of region 1 is prescribed at 126. The rest can be permuted.
    def key(y,v):
        xs=(0,y%3,v%3)
        return tuple(xs.index(x) for x in xs),y==v
    reps=set(check.choices("R"))
    assert reps=={(y,v) for y in (0,1) for v in (0,1,2,y+3)}
    for tag in tags:
        if tag[6]!="R":assert set(check.choices(tag.split("-")[2]))=={0,1,2}
    assert {key(*t) for t in product(range(9),repeat=2)}=={key(*t) for t in reps}


def run():
    assert sys.argv[3:]==["--signed"]
    coverage()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    frequency=Counter()
    for tag in check.tags:
        ks=tuple(product((0,1),range(9))) if tag[6]=="R" else tuple(range(9))
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            used,req=check.request(key,code,check.cut)
            absent,depths,job=req
            if (z,l,u)==(3,1,3):
                assert set(check.core.grid(z,l,u))==set(check.core.grid(3,1,0))
                assert job[0]==check.weighted3.SHAPE
                for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
                    g=gcd(m,144)
                    assert check.core.residues(z,l,u,g)=={x%g for x in range(3,144,6)}
            grid=range(0 if z>=3 else u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4 in code[-2]) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            retained=sum(z!=0 or not t%2 or t%4 not in code[-2] for t in grid)
            width=sum(min(len(grid),2**(5-d)) for d in used)
            if z==0 and l==1:assert used==(1,) and width>=retained
            else:
                assert bool(used)==bool(retained) and width==len(used)*retained
            frequency[used]+=1
            tail=absent if used else absent+(70,)
            assert job[2]==tuple(m for m in order if m not in tail)+tail
            if hits:
                assert sum(min(len(grid),2**(5-d)) for d in depths)==len(depths)*hits
            if z==0 and l==1:
                assert req[:2]==((210,),(1,2))
                averages.add(req)
            if z==1 and 7*(1000-e)>=2000:
                grouped+=1
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(grid,range(9),ks if z else (9,)):
                    data=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==data
                    profile(z,caps,*data)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",profile.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("physical positions",physical.cache_info().currsize)
    print("70 depths",sorted(frequency.items()))
    diffs=sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size)=={0:517}
    for req in samples.values():
        assert direct(req)=={0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("cases",len(totals),"tests",sum(t[0] for t in totals.values()),
          "grouped",sum(t[1] for t in totals.values()))
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(check.tags)
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert totals[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0
        print(mode,"minimum",*min((int(r.split()[-1]),r.split()[0]) for r in rows))
    print("PASS")


if __name__=="__main__":
    run()
