"""Check placements and recompute prices on the combined ternary support."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check
from anchor02.audit import compare
from joint378.audit import compare as ranks
from sixQuarters.split import direct as average
from union198T.audit import direct as merged

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(2,0),100:(4,2),250:(2,0),280:(4,0),420:(2,0),112:(4,0),240:(2,0)}
    q,t,h,d,v=check.choices(tag)
    if t<8:binary[112]=(16,2*t)
    binary[336]=(4,0) if v==9 else (16,2*v)
    if h<2:binary[396]=(4,2*h)
    binary[88]=(8,2*int(tag[0]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4}}
    zones[462]=zones[336]={4}
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        expected = {i%g for i in range(r,144,d) if i%6 in choices}
        if m==180:expected={i for i in expected if i%12 not in (4,6)}
        assert expected == {i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)},(tag,m,expected)
        count += g
    return count


@cache
def physical(tag,z,t,j,k):
    points = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
              60:(2,0),66:(0,1),70:(0,0),100:(2,0),
              126:(0,1),210:(0,1),270:(0,0)}
    points[378]=(0,1+3*k)
    q,x,h,d,v=check.choices(tag)
    if x<8:points[112]=(2*x,0)
    if v<8:points[336]=(2*v,1)
    if d<3:
        points[198]=(0,1+3*d)
        if h<2:points[396]=(2*h,1+3*d)
    points[88]=(2*int(tag[0]),0)
    points[330]=0,1
    points[250]=0,0
    if t%4 != 1:
        points[150] = 0,0
    active = [m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    live=[gcd(m,385**3) for m in active]
    saving=0
    if 270 in active and 60 in active:
        if tag[1]=="D" and 40 in active:saving=160
        if tag[1]=="F" and 150 in active:saving=40
    if 60 in active and 40 not in active:live.remove(35)
    b=live.count(7)
    if b>4:
        assert b==5 and {28,42,112,336}<=set(active)
        b-=1
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b),saving)


cell=check.cell

def standard(z,caps,a,b,c,n):
    return check.raw(z,caps,a,b,c,n)


@cache
def profile(z,caps,a,b,c,n):
    H,F,P,C=standard(z,caps,a,b,c,n)
    if n:
        compare(standard,z,caps,a,b,c,n,z)
    else:
        assert z==0 and a in (688,848,888) and b==0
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


def run():
    positives=set()
    count=0
    for r,t,d,v,h,f,g,p in product(range(4),range(0,8,2),"DF",range(0,8,2),
                                  range(2),range(3),range(3),range(9)):
        if p%3==f:continue
        def perm(u):
            x=u
            if u%2==0:
                if r==2 or r==3 and t%4==2:x^=2
                if r==3 and u%4==t%4 and t>=4:x^=4
                if r==3 and u%4!=t%4 and v%4==u%4 and v>=4:x^=4
            return x
        assert sorted(map(perm,range(8)))==list(range(8))
        assert all(perm(i)^4==perm(i^4) and perm(i)%2==i%2 for i in range(8))
        assert perm(1)==1 and perm(3)==3
        q=perm(r)%4
        if q==3:assert perm(t)==0 and perm(v) in (0,2,4)
        order=[f] if f==g else [f,g]
        order+=sorted(set(range(3))-set(order))
        assert order.index(p%3) in (1,2)
        y=order.index(g)
        assert y in (0,1)
        def applies(tag):
            a,x,b,c,w=check.choices(tag)
            return (a==q and tag[1]==d and x in (8,perm(t)) and
                    b in (9,h) and c in (3,y) and w in (9,perm(v)))
        tag,=filter(applies,check.tags)
        positives.add(tag)
        count+=1
    assert set(check.tags)==positives
    changed=set()
    ks=tuple(k for k in range(9) if k%3)
    print("placements",count)
    reduced=Counter()
    assert sys.argv[3:] == ["--signed"]
    check.base.core.tables(Path(sys.argv[1]))
    check.install()
    view = type("Profile",(),dict(code_for=check.code_for,cell=cell,b=check.prev.b))
    weights = check.base.certificates(check.here,check.tags)
    residues = 0
    totals, averages = {}, set()
    for tag in check.tags:
        residues += project(tag)
        code = check.code_for(tag)
        n = grouped = weight = 0
        credit = excess = Q()
        for key,w in weights[tag]:
            if key[0] != "p":
                continue
            n += 1
            _,z,l,u,d,e,f,order = key
            used,req=check.request(key,code,check.cut)
            if z==1:
                assert used==(126,378,6)
                assert req[-1][-1][0]==req[-1][-1][1]
                changed.add((used,req))
            else:assert len(used)<=1
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4!=1) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            retained=sum(z!=0 or l==1 or t%4!=3 for t in grid)
            assert bool(used)==bool(retained)
            if z!=1:assert sum(min(len(grid),2**(5-d)) for d in used)==len(used)*retained
            tail=(378,150) if z==1 else absent if used else absent+(70,)
            assert job[2]==tuple(m for m in order if m not in tail)+tail
            if hits:
                assert sum(min(len(grid),2**(5-d)) for d in depths)==len(depths)*hits
            if z==0:
                if l==1:averages.add(req)
                if not retained:reduced["absent"]+=1
                elif retained<len(grid):reduced["halved"]+=1
            if z == 1 and 7*(1000-e) >= 2000:
                assert req[0] == (150,)
                grouped += 1
            weight += w

            caps = d,e,f
            credit += w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z < 2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),ks if z else (9,)):
                    a,b,c,m,s = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m,s)
                    u0=a-s
                    if s:assert (a,u0) in ((1048,888),(888,848))
                    profile(z,caps,u0,b,c,m)
                    H,F,P,C=check.raw(z,caps,u0,b,c,m)
                    correction=min(s,max(a-d,0))
                    C+=Q(correction,1000-d)
                    if z==0:excess+=w*Q(correction,864*(1000-d))
                    if u0>=1000:
                        assert u0==1048 and z==0
                        F,P=(Q(),)*8,Q()
                    elif u0>800:
                        assert z==0 and u0 in (848,888)
                        assert m<=1 and b==0
                        M=Q(1000-u0,1000-d)
                        B=Q(max(0,m*1000-7*e),7*(1000-e))
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        P=M*(1-B)*(1-W)
                    assert check.cell(z,caps,a,b,c,m,s)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight, excess*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("absent",reduced["absent"],"halved",reduced["halved"])
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    diffs=sum((merged(req) for req in changed),Counter())
    print("merged",len(changed),"exact",diffs[0],"rounded up by one",diffs[1])
    print("positive",len(positives),"tests",sum(totals[t][0] for t in positives),
          "grouped",sum(totals[t][1] for t in positives))
    for mode in ("fast","signed"):
        h,*rows = (check.here/(mode+".txt")).read_text().splitlines()
        assert h == "case tests grouped base credit margin"
        assert [x.split()[0] for x in rows] == list(check.tags)
        margins,reduced = {},{}
        for row in rows:
            tag,n,g,b,v,t = row.split()
            assert totals[tag][:3] == (int(n),int(g),int(v))
            assert int(b)+int(v) == int(t)
            reduced[tag]=int(b)+totals[tag][3]
            assert int(t)>0 and int(t)>=reduced[tag]
            margins[tag] = int(t)
        print(mode,"minimum positive",min((margins[t],t) for t in positives))
        print(mode,"minimum reduced",min((reduced[t],t) for t in positives))
    print("PASS")


if __name__ == "__main__":
    run()
