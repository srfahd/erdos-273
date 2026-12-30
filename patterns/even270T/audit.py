"""Audit addresses, sorted profiles, grouped prefixes and the width-three-eighths rule."""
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
    vh,r,step=tag.split("-")
    code=check.code_for(tag)
    assert code[7:10]==(1,1,1) and code[-2:]==((0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(r)),100:(4,2),270:(2,1),420:(4,2*int(vh[1]))}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},420:{int(vh[0])*4}}
    if step=="p250":binary[250]=(2,1)
    if step in ("p330","p198","p378"):zones[int(step[1:])]={0,1,2,3,5}
    if step in ("h","j0","j1","k"):
        binary[250]=(2,0)
        zones[330]={4}
    if step=="k":zones[378]={4}
    if step in ("j0","j1"):zones[198]={4}
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        expected = {i%g for i in range(r,144,d) if i%6 in choices}
        assert expected == {i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        count += g
    return count


@cache
def physical(tag,z,t,j,k):
    points = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
              60:(2,0),66:(0,1),70:(0,0),100:(2,0),
              126:(0,1),210:(0,1)}
    vh,r,step=tag.split("-")
    points.update({88:(2*int(r),0),420:(2*int(vh[1]),int(vh[0]))})
    if step in ("h","j0","j1","k"):
        points.update({250:(0,0),330:(0,1)})
    if step=="k":points[378]=(0,1+3*k)
    if step in ("j0","j1"):points[198]=(0,1+3*int(step[-1]))
    if t%4 != 1:
        points[150] = 0,0
    live = [gcd(m,385**3) for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    return (sum(1000//x for x in live if x in (5,25,125)), live.count(7),
            live.count(11), live.count(35), live.count(55))


@cache
def wrapper(mark):
    return lambda z,caps,a,b,c,n:check.cell(z,caps,a,b,c,n,mark)


def labels():
    result=set()
    for v,h,r in product(range(2),range(2),range(4)):
        if r==2:r=0
        key=f"{v}{h}-{r}-"
        if (v,h)==(0,1) or r==1 or (v,h,r)==(1,0,0):
            steps=("e",)
        else:
            steps=("p250","p330")
            if (v,h,r)==(0,0,3):
                steps+=("p198","j0","j1")
            elif (v,h,r)==(1,1,3):
                steps+=("p378","k")
            else:
                steps+=("h",)
        result.update(key+t for t in steps)
    return result


def run():
    positives=labels()
    assert set(check.tags)==positives
    assert sys.argv[3:] == ["--signed"]
    check.base.core.tables(Path(sys.argv[1]))
    check.install()
    view = type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights = check.base.certificates(check.here,check.tags)
    residues = 0
    totals, samples, splits, averages = {}, {}, set(), set()
    for tag in check.tags:
        ks=tuple(range(9)) if tag.endswith("-k") else (9,)
        residues += project(tag)
        code = check.code_for(tag)
        n = grouped = weight = 0
        credit = Q()
        for key,w in weights[tag]:
            if key[0] != "p":
                continue
            n += 1
            _,z,l,u,d,e,f,order = key
            req = check.prev.request(key,code,check.cut)
            if z == 0 and l == 1:
                assert req[:2] == ((210,),(1,2))
                averages.add(req)
            if z == 1 and 7*(1000-e) >= 2000:
                assert req[0] == (150,)
                grouped += 1
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            weight += w
            caps = d,e,f
            credit += w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z < 2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),ks if z else (9,)):
                    a,b,c,m,mark = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m,mark)
                    compare(wrapper(mark),z,caps,a,b,c,m,mark)
        totals[tag] = n, grouped, credit*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size) == {0:517}
    for req in samples.values():
        assert direct(req) == {0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    for group, cases in (("positive",positives),):
        print(group, len(cases), "tests", sum(totals[t][0] for t in cases),
              "grouped", sum(totals[t][1] for t in cases))
    for mode in ("fast","signed"):
        h,*rows = (check.here/(mode+".txt")).read_text().splitlines()
        assert h == "case tests grouped base credit margin"
        assert [x.split()[0] for x in rows] == list(check.tags)
        margins = {}
        for row in rows:
            tag,n,g,b,v,t = row.split()
            assert totals[tag] == (int(n),int(g),int(v))
            assert int(b)+int(v) == int(t)
            assert int(t) > 0
            margins[tag] = int(t)
        print(mode,"minimum positive",min((margins[t],t) for t in positives))
    print("PASS")


if __name__ == "__main__":
    run()
