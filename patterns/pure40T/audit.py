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
from events280T.audit import compare
from columns280T.direct import direct as new_direct
from functools import partial
from joint378.audit import compare as ranks
from sixQuarters.split import direct as average
from omit240T.audit import split_binary
from together.prefix import direct, split

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(2,0),100:(4,2),250:(2,0),280:(4,0),420:(2,0),112:(4,0),240:(2,0)}
    if tag[4]!="8":binary[112]=(16,2*int(tag[4]))
    if tag[5]!="9":binary[280]=(8,2*int(tag[5]))
    if tag[6]!="9":binary[420]=(4,2*int(tag[7]))
    binary[240]=(16,0)
    binary[336]=(4,0)
    if tag[2]!="9":binary[396]=(4,2*int(tag[2]))
    binary[88]=(8,2*int(tag[0]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4}}
    zones[462]=zones[336]={4}
    zones[240]={0}
    if tag[6]!="9":zones[420]={4*int(tag[6])}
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
def physical(g,tag,z,t,j,k):
    points = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
              60:(2,0),66:(0,1),70:(0,0),100:(2,0),
              126:(0,1),210:(0,1),270:(0,0)}
    points[378]=(0,1)
    if tag[4]!="8":points[112]=(2*int(tag[4]),0)
    if tag[5]!="9":points[280]=(2*int(tag[5]),0)
    if tag[6]!="9":points[420]=(2*int(tag[7]),int(tag[6]))
    points[240]=(0,0)
    y=1+3*int(tag[3])
    points[198]=(0,y)
    if tag[2]!="9":points[396]=(2*int(tag[2]),y)
    points[88]=(2*int(tag[0]),0)
    points[330]=0,1
    points[250]=0,0
    if t%4 != 1:
        points[150] = 0,0
    active = [m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    live=[gcd(m,385**3) for m in active]
    saving=0
    if 270 in active:
        if tag[1]=="H":
            if 40 in active:saving=160
        elif 60 in active and 150 in active:saving=40
    if 240 in active:
        if tag[1]=="D":saving+=40
        if tag[1]=="F" and 270 in active:saving+=200
    if (60 in active and (40 not in active or tag[1]!="H")) or (240 in active and tag[1] in "GH"):
        live.remove(35)
    b=live.count(7)
    if b>4:
        assert b==5 and {28,42,112,126,378}<=set(active)
        b-=1
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b),saving,g)


cell=check.cell

points_by_group={g:partial(physical,g) for g in (0,2,3)}


def witnesses(tag,z,grid,e):
    if z>1:return ()
    cols=[70]
    if z==1:cols.append(210)
    if (tag[6:]==str(z)*2 and all(t%2==z for t in grid)):cols.append(420)
    if all(t%4==int(tag[5]) for t in grid):cols.append(280)
    if z==0 and tag[1] in "GH" and 0 in grid:return ()
    while cols and 7*(1000-e)<len(cols)*1000:cols.pop()
    return tuple(cols) if len(cols)>=2 else ()


def run():
    positives=set()
    count=0
    for r,t,w,D,h,b,p,u,v,a in product(range(4),range(0,8,2),range(0,8,2),"DFGH",range(2),
                                        range(3),range(3),(0,2),("00","10","11"),range(3)):
        def f(i):
            if i%2:return i
            i^=w
            if (t^w)==6 and i%4==2:i^=4
            return i
        assert sorted(map(f,range(8)))==list(range(8))
        assert all(f(i)^4==f(i^4) and f(i)%2==i%2 for i in range(8))
        assert f(1)==1 and f(3)==3 and f(w)==0
        assert f(t) in (0,2,4)
        assert (p+3*a)%3==p
        q=f(r)%4
        d=int(b!=p)
        tags=[tag for tag in check.tags if tag[:2]==f"{q}{D}" and tag[2] in ("9",str(h))
              and tag[3]==str(d) and tag[4] in ("8",str(f(t)))
              and tag[5] in ("9",str(f(u)%4)) and tag[6:] in ("92",v)]
        assert len(tags)==1
        positives.add(tags[0])
        count+=1
    assert set(check.tags)==positives and len(check.tags)==99
    print("placements",count)
    reduced=Counter()
    short=set()
    others={}
    groups=Counter()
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
            group,used,req=check.request(key,code,check.cut)
            assert len(used)<=2
            if len(used)==2:short.add(req)
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4!=1) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            assert group==witnesses(tag,z,grid,e)
            g=len(group)
            if group:
                groups[group]+=1
                grouped+=1
                if group!=(70,210):others.setdefault(group,req)
            retained=sum(z!=0 or l==1 or ((t%2==0 and not (tag[1] in "GH" and t%8==0))
                            or (tag[1]=="H" and t%4==1)) for t in grid)
            assert bool(used)==bool(retained)
            assert sum(min(len(grid),2**(5-d)) for d in used)==len(used)*retained
            tail=absent if used else absent+(70,)
            assert job[2]==tuple(m for m in order if m not in tail)+tail
            if hits:
                assert sum(min(len(grid),2**(5-d)) for d in depths)==len(depths)*hits
            if z==0:
                if l==1:averages.add(req)
                if not retained:reduced["absent"]+=1
                elif retained<len(grid):reduced["shortened"]+=1
            if group==(70,210):
                assert req[0] == (150,)
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            weight += w

            caps = d,e,f
            credit += w*ranks(view,points_by_group[g],(0,),z,l,u,caps,tag)
            if z < 2:
                for t,j in product(grid,range(9)):
                    a,b,c,m,s,_=physical(g,tag,z,t,j,0)
                    assert check.position(z,t,j,0,code[7:11]+(g,)+code[-2:]) == (a,b,c,m,s,g)
                    u0=a-s
                    if s:assert (a,u0) in ((1048,888),(648,608),(848,808),(888,848),(848,648))
                    compare(z,caps,u0,b,c,m,g)
                    H,F,P,C=check.bound(z,caps,u0,b,c,m,g)
                    correction=min(s,max(a-d,0))
                    C+=Q(correction,1000-d)
                    if z==0:excess+=w*Q(correction,864*(1000-d))
                    if u0>=1000:
                        assert u0==1048 and z==0
                        F,P=(Q(),)*8,Q()
                    elif u0>800:
                        assert z==0 and m<=1 and u0 in (808,848,888)
                        M=Q(1000-u0,1000-d)
                        def B(i):
                            return Q(max(0,(b+i)*1000-7*e),7*(1000-e))
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        g0=min(g,m) if g else min(1,m)
                        unavailable=B(g0)+(m-g0)*(B(1)-B(0))
                        assert unavailable<=B(m)
                        P=M*(1-unavailable)*(1-W)
                    assert check.cell(z,caps,a,b,c,m,s,g)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight, excess*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("absent",reduced["absent"],"shortened",reduced["shortened"])
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    diffs=sum((split_binary(row) for row in short),Counter())
    print("depths 2 and 3",len(short),"exact",diffs[0],"rounded up by one",diffs[1])
    for group,req in others.items():
        assert new_direct(req,group)=={0:517}
    print("groups",sorted(groups.items()))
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
