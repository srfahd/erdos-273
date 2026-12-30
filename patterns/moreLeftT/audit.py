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
    q,v,h=map(int,(tag[0],tag[2],tag[3]))
    code = check.code_for(tag)
    assert code[7:10]==(1,1,1) and code[-2:]==((0,2,3),(0,1,2,3))
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),
              70:(2,0),88:(8,2*q),100:(4,2),280:(2,0),250:(2,0),420:(4,2*h)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},270:{0},420:{4*v}}
    label,d,s=tag.split("-")[2:]
    binary[112]=(16,0) if s=="u0" else (4,2) if s=="m" else (2,0)
    if label=="240":
        binary[240]=(2,1)
    else:
        zones[int(label)]={0,1,2,3,5}
    if s in ("k","v","u0","m"):zones[378]={4}
    if s in ("h0","h1","v","u0","m"):zones[396]={4}
    if s in ("h0","h1"):binary[396]=(4,2*int(s[-1]))
    zones[198]=zones[330]={4}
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
              126:(0,1),210:(0,1),270:(0,0)}
    label,d,s=tag.split("-")[2:]
    if d!="3":points[198]=(0,1+3*int(d))
    if s in ("k","v","u0","m"):points[378]=(0,1+3*k)
    if s=="u0":points[112]=(0,0)
    points[250]=0,0
    points[330]=0,1
    points[88] = 2*int(tag[0]), 0
    points[420] = 2*int(tag[3]), int(tag[2])
    if t%4 != 1:
        points[150] = 0,0
    live = [gcd(m,385**3) for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    b=live.count(7)
    if b>4:
        assert b==5 and (s,z,t%8,j%3,j)==("u0",1,0,0,k)
        b-=1
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b))


cell=check.cell


def run():
    # Enumerate original quarters of 88, placements of 420, relative third of 198,
    # nonempty subsets of failed conclusions, half of 396 and eighth of 112.
    positives=set()
    count=0
    for q,v,d,bad,h,t in product(range(4),("00","10","11"),range(3),range(1,8),range(2),range(8)):
        failed={m for i,m in enumerate((378,396,240)) if bad>>i&1}
        hits=set()
        for tag in check.tags:
            r,w,m,e,s=tag.split("-")
            if int(r)!=(0 if q==2 else q) or v!=w or int(m) not in failed:continue
            if int(e) not in (3,int(d!=0)):continue
            if s in ("h0","h1") and (396 in failed or int(s[1])!=h):continue
            if s=="k" and 378 in failed:continue
            if s in ("v","u0","m") and failed & {378,396}:continue
            # 88 in quarter 3 allows all four even eighths at 112 to be normalized to 0.
            if s in ("u0","m"):
                assert q==3
                if (s=="u0")!=(t%2==0):continue
            hits.add(tag)
        assert hits
        positives.update(hits)
        count+=1
    assert len(positives)==len(check.tags)
    print("configurations",count)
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
            if z==0:
                excess += w*Q(48*sum(t%4==1 for t in range(u,16,2**(l-1))),864*(1000-d))
            caps = d,e,f
            credit += w*ranks(view,physical,tuple(range(9)),z,l,u,caps,tag)
            if z < 2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),range(9) if z else (9,)):
                    a,b,c,m = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m)
                    compare(check.raw,z,caps,a,b,c,m,z)
                    H,F,P,C=check.raw(z,caps,a,b,c,m)
                    if a==1048:
                        assert (z,t%4,j)==(0,1,0)
                        F,P=(Q(),)*8,Q()
                    elif a>800:
                        assert z==0 and ((t%4==1 and j!=0) or (t%4==3 and j==0))
                        assert m==1 and b==0
                        M=Q(1000-a,1000-d)
                        B=Q(max(0,1000-7*e),7*(1000-e))
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        P=M*(1-B)*(1-W)
                    assert check.cell(z,caps,a,b,c,m)==(H,F,P,C)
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
