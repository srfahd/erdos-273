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
from share100T.audit import compare as shorten
from union198T.audit import direct as price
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
    if tag not in ("D0","D1"):
        binary[112]=(16,4 if tag=="F02" else 0)
    if tag.startswith("F31"):binary[396]=(4,2*int(tag[3]))
    binary[88]=(8,2*int(tag[1]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4}}
    zones[180]=range(6)
    if tag.startswith(("F30","F3111")):
        zones[420]={4*int(tag[-2])}
        binary[420]=4,2*int(tag[-1])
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
    if tag not in ("D0","D1"):
        points[112]=(4 if tag=="F02" else 0,0)
    if tag.startswith("F3"):points[198]=(0,1+3*int(tag[2]))
    if tag.startswith("F31"):points[396]=(2*int(tag[3]),1+3*int(tag[4]))
    if tag.startswith(("F30","F3111")):points[420]=2*int(tag[-1]),int(tag[-2])
    points[88]=(2*int(tag[1]),0)
    points[330]=0,1
    points[250]=0,0
    if t%4 != 1:
        points[150] = 0,0
    active = [m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    live=[gcd(m,385**3) for m in active]
    saving=0
    loss=int(100 in active)
    if tag.startswith("D"):
        loss+=int(150 in active)
        if 270 in active and 40 in active:saving=160
    elif 270 in active:
        loss=4
        if 100 in active and 150 in active:saving=40
    if 60 in active and (40 in active or 270 in active):loss=0
    b=live.count(7)
    if b>4:
        assert b==5 and {28,42,112,126,378}<=set(active)
        b-=1
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b),saving,loss)


cell=check.cell


def run():
    positives=set()
    changed=set()
    raw_cases=0
    for v,r,t,i,j,p,h,w in product("DF",range(4),range(0,8,2),range(3),range(3),range(3),range(2),("00","10","11")):
        raw_cases+=1
        if r==2:r,t=0,t^2
        tag=v+str(r)
        if v=="F" and r in (0,1):tag+=str(t%4 if not r else 0)
        if tag=="F3":
            if i==j:tag+="0"+w
            else:
                tag+="1"+str(h)+str([i,j,3-i-j].index(p))
                if tag=="F3111":tag+=w
        positives.add(tag)
    assert set(check.tags)==positives and len(check.tags)==17
    print("raw cases",raw_cases)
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
            item=check.union.request(check.selector,tag,key,code,check.cut)
            if tag=="F3112" and z==1 and all(t%2 for t in range(u,16,2**(l-1))):
                assert item[0]==(198,396,2)
                changed.add(item)
            else:assert item==(None,req)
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
                    a,b,c,m,s,loss = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a,b,c,m,s,loss),(tag,z,t,j,k,check.position(z,t,j,k,code[7:]),(a,b,c,m,s,loss))
                    u0=a-s
                    if s:assert (a,u0) in ((1048,888),(888,848))
                    if u0<=800:
                        shorten(z,caps,a,b,c,m,loss)
                        assert check.cell(z,caps,a,b,c,m,s,loss)==check.bound(z,caps,a,b,c,m,loss)
                        continue
                    assert z==0 and m==1 and b==0 and loss==0
                    compare(check.raw,z,caps,u0,b,c,m,z)
                    H,F,P,C=check.raw(z,caps,u0,b,c,m)
                    C+=Q(s,1000-d)
                    M=Q(max(0,1000-u0),1000-d)
                    B=Q(max(0,1000-7*e),7*(1000-e))
                    W=Q(max(0,1000*c-11*f),11*(1000-f))
                    P=M*(1-B)*(1-W)
                    if u0==1048:F=(Q(),)*8
                    assert check.cell(z,caps,a,b,c,m,s,loss)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    checks=sum((price(item) for item in changed),Counter())
    print("union",len(changed),"exact",checks[0],"rounded up by one",checks[1])
    print("short profiles",shorten.cache_info().currsize)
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
        margins = {}
        for row in rows:
            tag,n,g,b,v,t = row.split()
            assert totals[tag][:3] == (int(n),int(g),int(v))
            assert int(b)+int(v) == int(t)
            assert int(t)>0
            margins[tag] = int(t)
        print(mode,"minimum positive",min((margins[t],t) for t in positives))
    print("PASS")


if __name__ == "__main__":
    run()
