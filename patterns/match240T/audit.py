"""Check all support choices and directly evaluate merged and grouped prices."""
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
from union198T.audit import direct as merged

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(2,0),100:(4,2),250:(2,0),280:(4,0),420:(2,0),112:(4,0),240:(2,0)}
    if tag[0]=="3":binary[112]=(16,0)
    binary[88]=(8,2*int(tag[0]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4}}
    zones[336]={4}
    binary[240]=(16,6)
    zones[240]={0}
    zones[462]={4}
    if len(tag)>1:binary[396]=(4,2*int(tag[1]))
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
    if tag[0]=="3":points[112]=(0,0)
    points[240]=(6,0)
    if len(tag)>1 and tag[-1]!="X":
        y=1+3*int(tag[-1])
        points[198]=(0,y)
        points[396]=(2*int(tag[1]),y)
    points[88]=(2*int(tag[0]),0)
    points[330]=0,1
    points[250]=0,0
    if t%4 != 1:
        points[150] = 0,0
    active = [m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    live=[gcd(m,385**3) for m in active]
    saving=0
    if 60 in active:
        live.remove(35)
        if 240 in active:saving+=40
        if 270 in active and 150 in active:saving+=40
    b=live.count(7)
    if b>4:
        assert b==5 and {28,42,112,126,378}<=set(active)
        b-=1
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b),saving)


cell=check.cell


def run():
    positives=set()
    count=0
    for r,t,i,h,f,g,p in product(range(4),range(0,8,2),(3,7),range(2),range(3),range(3),range(3)):
        if r==2:r,t=0,t^2
        if r==3 and t%4==2:t^=2
        assert t%2==0 and i%4==3
        if r==3:assert t%4==0
        tag=str(r)
        if r!=1:tag+=str(h)+("X" if g!=f else str(int(g!=p)))
        positives.add(tag)
        count+=1
    assert set(check.tags)==positives
    print("placements",count)
    changed=set()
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
            drop,pair,req=check.request(key,code,check.cut)
            assert drop==(z==0 and all(t%2 for t in range(u,16,2**(l-1))))
            active=tag.endswith("X") and z==1 and all(t%2==int(tag[1]) for t in range(u,16,2**(l-1)))
            assert pair==((198,396,2) if active else None)
            if active:
                assert req[-1][-1][0]==req[-1][-1][1]
                changed.add((pair,req))
            hits=[z==1 or (z==0 and t%4!=1) for t in range(u,16,2**(l-1))]
            absent,depths,job=req
            assert {150,210}-set(absent)==({(150,210)[z]} if any(hits) else set())
            tail=(396,150) if active else absent+((70,) if drop else ())
            assert job[2]==tuple(m for m in order if m not in tail)+tail
            if any(hits):
                assert sum(min(len(hits),2**(5-d)) for d in depths)==len(depths)*sum(hits)
            if z == 0 and l == 1:
                assert req[:2] == ((210,),(1,2))
                averages.add(req)
            if z == 1 and 7*(1000-e) >= 2000:
                assert req[0] == (150,)
                grouped += 1
                if not active:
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
                    if s:assert (a,u0) in ((1088,1008),(888,848))
                    if m:compare(check.raw,z,caps,u0,b,c,m,z)
                    H,F,P,C=check.raw(z,caps,u0,b,c,m)
                    if not m:
                        assert z==b==0 and u0 in (688,848,1008,1048)
                        lengths=Q(min(u0,800),1000),Q(b,7),Q(c,11)
                        delta=[Q(v,1000) for v in caps]
                        losses=[max(0,L-v)/(1-v) for L,v in zip(lengths,delta)]
                        widths=[1/(p*(1-v)) for p,v in zip((5,7,11),delta)]
                        from math import prod
                        h=tuple(prod(1 if bit or w0==1 else 1-L/(1-w0)
                                  for bit,L,w0 in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
                        assert (H,F,P,C)==(losses[0],h,prod(1-L for L in losses),Q(max(u0-1000,0),1000-d))
                    correction=min(s,max(a-d,0))
                    C+=Q(correction,1000-d)
                    if z==0:excess+=w*Q(correction,864*(1000-d))
                    if u0>=1000:
                        assert u0 in (1008,1048) and z==0
                        F,P=(Q(),)*8,Q()
                    elif u0>800:
                        assert z==0 and u0 in (848,888)
                        assert m==b==0
                        M=Q(1000-u0,1000-d)
                        B=Q()
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        P=M*(1-B)*(1-W)
                    assert check.cell(z,caps,a,b,c,m,s)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight, excess*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    diffs=sum((merged(req) for req in changed),Counter())
    print("merged",len(changed),"exact",diffs[0],"rounded up by one",diffs[1])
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
    print("PASS")


if __name__ == "__main__":
    run()
