"""Check all tags, projections, physical savings and sorted prices."""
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
from together.prefix import direct, split

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(2,0),100:(4,2),250:(2,0),280:(4,0),420:(2,0),112:(4,0),240:(2,0)}
    if tag[4]!="8":binary[112]=(16,2*int(tag[4]))
    binary[240]=(16,0)
    binary[336]=(4,0)
    if tag[2]!="9":binary[396]=(4,2*int(tag[2]))
    binary[88]=(8,2*int(tag[0]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4}}
    zones[462]=zones[336]={4}
    zones[240]={0}
    if tag[-1]=="7":binary[180]=(2,1)
    if tag[-1] in "345":
        zones[180]={4}
        binary[180]=(4,2)
    if tag[-1] in "01":
        zones[180]={0}
        binary[180]=(4,0)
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
    if tag[4]!="8":points[112]=(2*int(tag[4]),0)
    points[240]=(0,0)
    if tag[3]!="3":
        y=1+3*int(tag[3])
        points[198]=(0,y)
        if tag[2]!="9":points[396]=(2*int(tag[2]),y)
    if tag[-1] in "01":points[180]=(0,3*int(tag[-1]))
    if tag[-1] in "345":points[180]=(2,1+3*(int(tag[-1])-3))
    points[88]=(2*int(tag[0]),0)
    points[330]=0,1
    points[250]=0,0
    if t%4 != 1:
        points[150] = 0,0
    active = [m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    live=[gcd(m,385**3) for m in active]
    saving=0
    if 270 in active and 150 in active:
        saving=40*(1+int(100 in active))
    if 60 in active and 40 not in active:live.remove(35)
    b=live.count(7)
    if b>4:
        assert b==5 and {28,42,112,126,378}<=set(active)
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
        assert z==0 and a in (688,808,888,1008) and b==0
        lengths=Q(min(a,800),1000),Q(b,7),Q(c,11)
        delta=[Q(d,1000) for d in caps]
        losses=[max(0,L-d)/(1-d) for L,d in zip(lengths,delta)]
        widths=[1/(p*(1-d)) for p,d in zip((5,7,11),delta)]
        from math import prod
        h=tuple(prod(1 if bit or w==1 else 1-L/(1-w)
                     for bit,L,w in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
        p=prod(1-L for L in losses)
        credit=(1-losses[0])*losses[1]*losses[2]+Q(max(0,a-1000),1000-caps[0])
        assert (H,F,P,C)==(losses[0],h,p,credit)


def run():
    positives=set()
    count=0
    for r,t,w,h,b,p,loc in product(range(4),range(0,8,2),range(0,8,2),range(2),
                                    range(3),range(3),range(7)):
        # Map 240 to zero, then exchange the children of the other quarter.
        flip=(t^w)&4 if (t^w)%4 else 0
        def f(i):
            if i%2:return i
            u=i^w
            return u^flip if u%4 else u
        assert sorted(map(f,range(8)))==list(range(8))
        assert all(f(i)^4==f(i^4) and f(i)%2==i%2 for i in range(8))
        assert f(1)%4==1 and f(3)%4==3 and f(w)==0
        q=f(r)%4
        i=f(t)
        assert i in (0,2,4)
        g=int(b!=p)
        order=[b]+([p] if g else [])
        order+=sorted(set(range(3))-set(order))
        if loc<3:x=int(loc!=0)
        elif loc<6:x=3+order.index(loc-3)
        else:x=7
        if q==1 or not g or (q,h)==(3,0):i,x=8,9
        elif (q,h)==(2,1):x=9
        elif x!=1 and (q!=3 or x!=7):i=8
        positives.add(f"{q}C{h}{g}{i}{x}")
        count+=1
    assert set(check.tags)==positives and len(check.tags)==48
    print("placements",count)
    reduced=Counter()
    assert sys.argv[3:] == ["--signed"]
    check.base.core.tables(Path(sys.argv[1]))
    check.install()
    view = type("Profile",(),dict(code_for=check.code_for,cell=cell,b=check.prev.b))
    weights = check.base.certificates(check.here,check.tags)
    residues = 0
    totals, samples, splits, averages = {}, {}, set(), set()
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
            assert len(used)<=1
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4!=1) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            retained=sum(z!=0 or l==1 or t%4!=3 for t in grid)
            assert bool(used)==bool(retained)
            assert sum(min(len(grid),2**(5-d)) for d in used)==len(used)*retained
            tail=absent if used else absent+(70,)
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
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            weight += w

            caps = d,e,f
            credit += w*ranks(view,physical,(0,3,6),z,l,u,caps,tag)
            if z < 2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),(0,3,6) if z else (9,)):
                    a,b,c,m,s = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m,s)
                    u0=a-s
                    if s:assert (a,u0) in ((648,608),(848,808),(888,808),(1048,1008))
                    profile(z,caps,u0,b,c,m)
                    H,F,P,C=check.raw(z,caps,u0,b,c,m)
                    correction=min(s,max(a-d,0))
                    C+=Q(correction,1000-d)
                    if z==0:excess+=w*Q(correction,864*(1000-d))
                    if u0>=1000:
                        assert u0 in (1008,1048) and z==0
                        F,P=(Q(),)*8,Q()
                    elif u0>800:
                        assert z==0 and u0 in (808,848)
                        assert m<=1
                        M=Q(1000-u0,1000-d)
                        B=Q(max(0,(b+m)*1000-7*e),7*(1000-e))
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        P=M*(1-B)*(1-W)
                    assert check.cell(z,caps,a,b,c,m,s)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight, excess*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("absent",reduced["absent"],"halved",reduced["halved"])
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size) == {0:517}
    for req in samples.values():
        assert direct(req) == {0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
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
