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
cell=check.cell

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    mask, q, p = tag.split("-")
    bits="111"
    code = check.code_for(tag)
    assert code[7:10] == tuple(map(int,bits))
    assert code[-2:] == (tuple(map(int,mask)),(0,1,2,3))
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2*int(bits[1])),
              70:(2,0),88:(2,0),100:(4,2)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    binary[280] = 2,0
    binary[250] = 2,0
    zones[336] = {1,2,3,5}
    zones[270] = {4} if p in "BC" else {0}
    zones[330] = {4}
    if p=="U":
        zones[330]={0}
        zones[270]={0,4}
    for m in (240,420):zones[m]={0,4}
    zones[378]={4}
    binary[88] = 8, 2*int(q)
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
              126:(0,1),210:(0,1),250:(0,0),378:(0,1+3*k)}
    points[88] = 2*int(tag[4]), 0
    if tag[-1]!="U":
        points[270] = 0,{"B":1,"C":4,"D":0,"F":0}[tag[-1]]
        points[330] = 0,1
    if str(t%4) in tag[:3]:
        points[150] = 0,0
    live = {m:gcd(m,385**3) for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0}
    assert (330 in live)==(z==1 and tag[-1]!="U")
    total = sum(1000//x for x in live.values() if x in (5,25,125))
    if 270 in live:
        if tag[-1]=="D" and 40 in live:
            assert {10,30,40,60}<=live.keys()
            del live[270]
        if tag[-1]=="F" and 40 not in live:
            # All lifted cells of 150 and 100 fall inside the row of 270.
            # Only charge a saving for a label in the nominal comparison.
            live.pop(150,None)
            live.pop(100,None)
    factors = list(live.values())
    a = sum(1000//x for x in factors if x in (5,25,125))
    return a, factors.count(7), factors.count(11), factors.count(35), total-a, factors.count(55)


@cache
def unmarked(z,caps,a,b,c,n):
    return check.raw(z,caps,a,b,c,n,0)


def marked(z,caps,a,b,c,n):
    return check.raw(z,caps,a,b,c,n,1)


@cache
def verify_cell(z,caps,a,b,c,n,s,mark):
    compare(marked if mark else unmarked,z,caps,a,b,c,n,mark)
    H,F,P,C=check.raw(z,caps,a,b,c,n,mark)
    d,e,f=caps
    C+=Q(s-min(s,max(0,d-a)),1000-d)
    if a>800:
        assert z==b==0 and n==1
        gamma7=1-Q(max(0,1000-7*e),7*(1000-e))
        gamma11=1-Q(max(0,1000*c-11*f),11*(1000-f))
        P=Q(max(0,1000-a),1000-d)*gamma7*gamma11
        if a>=1000:
            F=(Q(),)*8
    assert cell(z,caps,a,b,c,n,s,mark)==(H,F,P,C)


def cases():
    representatives = set()
    for missing,r in product((0,2,3),range(4)):
        mask = set(range(4)) - {missing}
        if missing == 0 or (missing == 3 and r == 2):
            # Apply the same permutation to A and the quarter of 88.
            exchange = (2,1,0,3)
            mask = {exchange[x] for x in mask}
            r = exchange[r]
        for v,z,y,d in product((0,1),(0,1),range(9),range(5)):
            # Relative to the third of 126, or to the four rows in quarter 1.
            p=("C" if y%3 else "B") if z else ("F" if d==4 else "D")
            if v==0:p="U"
            representatives.add("".join(map(str,sorted(mask))) + "-" + str(r)+"-"+p)
    return representatives


def run():
    assert set(check.tags) == cases() and len(cases()) == 35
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
        credit = Q()
        for key,w in weights[tag]:
            if key[0] != "p":
                continue
            n += 1
            _,z,l,u,d,e,f,order = key
            req = check.prev.request(key,code,check.cut)
            absent, depths, job = req
            ts = range(u,16,2**(l-1))
            length = sum(z==1 or (z==0 and str(t%4) in tag[:3]) for t in ts)
            assert {150,210} - set(absent) == ({(150,210)[z]} if length else set())
            assert job[2] == tuple(m for m in order if m not in absent)+absent
            if length:
                assert sum(min(len(ts),2**(5-d)) for d in depths) == length*len(depths)
                assert (depths == (1,2)) == (z == 0 and l == 1)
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
            credit += w*ranks(view,physical,tuple(range(9)),z,l,u,caps,tag)
            if z < 2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9), range(9) if z else (9,)):
                    a,b,c,m,s,mark = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m,s,mark)
                    verify_cell(z,caps,a,b,c,m,s,mark)
        totals[tag] = n, grouped, credit*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size) == {0:517}
    for req in samples.values():
        assert direct(req) == {0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("tests",sum(n for n,g,c in totals.values()),"grouped",sum(g for n,g,c in totals.values()))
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
        print(mode,"minimum positive",min((margins[t],t) for t in check.tags))
    print("PASS")


if __name__ == "__main__":
    run()
