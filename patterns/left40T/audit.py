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
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(2,0),100:(4,2),250:(2,0),280:(4,0),420:(2,0),112:(4,0),240:(2,0)}
    if tag[0]=="3":binary[112]=(16,0)
    if tag.startswith("01"):binary[112]=(16,2*int(tag[-1]))
    if len(tag)==4:binary[396]=(4,2*int(tag[2]))
    binary[88]=(8,2*int(tag[0]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4}}
    zones[180]=range(6)
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        expected = {i%g for i in range(r,144,d) if i%6 in choices
                    and not (m==180 and i%6==0 and i%4==2)
                    and not (m==180 and i%6==4 and i%4==0)}
        assert expected == {i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        count += g
    return count


@cache
def physical(tag,z,t,j,k):
    points = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
              60:(2,0),66:(0,1),70:(0,0),100:(2,0),
              126:(0,1),210:(0,1),270:(0,0)}
    points[378]=(0,1+3*k)
    if tag[0]=="3":points[112]=(0,0)
    if tag.startswith("01"):points[112]=(2*int(tag[-1]),0)
    if len(tag)>1:points[198]=(0,1+3*int(tag[1]))
    if len(tag)==4:points[396]=(2*int(tag[2]),1+3*int(tag[3]))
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
        saving=40 if 150 in active else 200
        assert (saving==200)==(40 in active)
    b=live.count(7)
    if b>4:
        assert b==5 and {28,42,112,126,378}<=set(active)
        b-=1
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b),saving)


cell=check.cell


def run():
    # Original quarter of 88, eighth of 112, thirds of 126, 198 and 396 and half of 396.
    positives=set()
    for r,t,i,j,p,h in product(range(4),range(0,8,2),range(3),range(3),range(3),range(2)):
        if r==2:r,t=0,t^2
        if r==3 and t%4==2:t^=2
        t%=4
        if r==3:assert t==0
        order=[i] if i==j else [i,j]
        order+=sorted(set(range(3))-set(order))
        tag=str(r)
        if r in (0,3):
            tag+=str(order.index(j))
            if tag=="01":tag+=str(t)
            if tag=="31":tag+=str(h)+str(order.index(p))
        positives.add(tag)
    assert set(check.tags)==positives and len(check.tags)==11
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
            req = check.prev.request(key,code,check.cut)
            hits=[z==1 or (z==0 and t%4!=1) for t in range(u,16,2**(l-1))]
            absent,depths,job=req
            assert {150,210}-set(absent)==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert sum(min(len(hits),2**(5-d)) for d in depths)==len(depths)*sum(hits)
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
                for t,j,k in product(range(u,16,2**(l-1)),range(9),range(9) if z else (9,)):
                    a,b,c,m,s = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m,s)
                    u0=a-s
                    if s:assert (a,u0) in ((1048,848),(888,848),(648,608))
                    compare(check.raw,z,caps,u0,b,c,m,z)
                    H,F,P,C=check.raw(z,caps,u0,b,c,m)
                    correction=min(s,max(a-d,0))
                    C+=Q(correction,1000-d)
                    if z==0:excess+=w*Q(correction,864*(1000-d))
                    if u0>800:
                        assert z==0 and u0==848
                        assert m==1 and b==0
                        M=Q(1000-u0,1000-d)
                        B=Q(max(0,1000-7*e),7*(1000-e))
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        P=M*(1-B)*(1-W)
                    assert check.cell(z,caps,a,b,c,m,s)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight, excess*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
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
