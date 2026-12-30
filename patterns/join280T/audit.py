"""Audit addresses, sorted profiles, grouped prefixes and both widths of a two-digit union."""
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
    q,t,d,h,w=check.spec(tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*q),100:(4,2),250:(2,0),280:(8,0),420:(2,0),112:(16,2*t),336:(4,0),240:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{0},330:{4},378:{4},396:{4},336:{4},462:{4}}
    if h<2:binary[396]=(4,2*h)
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        expected = {i%g for i in range(r,144,d) if i%6 in choices
                    and not(m==180 and i%6==0 and i%4==2)
                    and not(m==180 and i%6==4 and i%4==0)
                    and not(m==240 and i%6==0 and i%8==2)}
        assert expected == {i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        count += g
    return count


@cache
def physical(tag,z,t,j,k):
    points = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
              60:(2,0),66:(0,1),70:(0,0),100:(2,0),
              126:(0,1),210:(0,1),270:(0,0)}
    q,a,d,h,w=check.spec(tag)
    points[112]=(2*a,0)
    points[88]=(2*q,0)
    points[198]=(0,1+3*d)
    if h<2:points[396]=(2*h,1+3*d)
    points[378]=(0,1+3*k)
    points[330]=0,1
    points[250]=0,0
    if t%4 != 1:
        points[150] = 0,0
    live = [gcd(m,385**3) for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32) == (z+3*j-y)%gcd(m,27) == 0]
    b=live.count(7)
    if b>4:
        assert b==5 and z==1 and j==k and j%3==0 and t%8==a
        b-=1
    s=0
    if z==0 and j==0:
        if w=="B" and t%4==1:s=160
        if w=="F" and t%4==3:s=40
    return (sum(1000//x for x in live if x in (5,25,125)), b,
            live.count(11), min(live.count(35),6-b),s)


cell=check.cell


def compare_union(tag,key,req,bands):
    from unionR1L.direct import experiment
    from row270.sieve import histogram,A,J
    _,z,l,u,d,e,f,order=key
    shape,caps,_,_=req[2]
    assert z<2 and l>=3 and u%4==0
    v=Q(200,1000-d)
    ts=range(u,16,2**(l-1))
    # Independent rank histograms for the two coefficients at rank zero of 5.
    rows=[]
    for j in range(9):
        line=[]
        for t in ts:
            a=physical(tag,z,t,j,0)[0]
            assert a<=800
            U=min(Q(1),Q(1000-a,1000-d))
            T=min(U,2*v)
            line.append((U-T,T-v))
        rows.append(sorted(line,reverse=True))
    events=[]
    for (a,b),(count,_) in histogram(shape,A,J).items():
        if not count:continue
        assert a>=l>=3 and b>=1
        segment=[]
        for row in rows:
            cols=row[:1] if a>=4 else row[2**(4-a):2**(5-a)]
            segment.append(tuple(sum(x)/len(x) for x in zip(*cols)))
        segment.sort(reverse=True)
        if b==1:
            p,q=(sum(x)/6 for x in zip(*segment[3:]))
        else:
            assert segment[0]==segment[2]
            p,q=segment[0]
        index=min(a,4)-1
        assert bands[0][int(b==1)][index]==1-v-q
        assert bands[1][int(b==1)][index]==p
        active={m:t[2:] for m,t in check.core.mixed.items() if t[0]<=a and t[1]<=b}
        assert active[70]==active[210]==active[280]==(1,1,0)
        if z==0:del active[280]
        else:del active[150]
        events.append((count,active,p,q))
    # The direct kernel charges the union to 210 and skips 70.
    # In region 1 its label 280 is the second column on the shared digit.
    if z==0:
        lookup={280:210,210:280}
        seq=tuple(lookup.get(m,m) for m in order)
    else:
        lookup={280:210,210:70,70:280}
        head=(10,250,70)
        seq=tuple(lookup.get(m,m) for m in head+tuple(m for m in order if m not in head))
    exact=experiment(caps)(seq,events)
    got=check.price((req,bands))
    result=Counter(got[m]-exact[lookup.get(m,m)] for m in got)
    assert sum(result.values())==517 and set(result)<={0,1,2},result
    return result


def run():
    positives=set()
    # Quarters of 280 and 88, eighth of 112, thirds of 126 and 198, half of 396,
    # digit of 270 and ninth of 378 inside the third of 126.
    for b,r,a,i,j,h,w,k in product((0,2),range(4),range(0,8,2),range(3),range(3),range(2),"BF",range(3)):
        if b==2:
            a^=2
            if r%2==0:r^=2
        a%=4
        d=int(i!=j)
        possible={f"{r}{a}{d}{H}{W}" for H in (h,9) for W in (w,"U")}
        found=possible&set(check.tags)
        assert len(found)==1
        positives.update(found)
    assert positives==set(check.tags)
    union_diffs=Counter()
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
        n = grouped = weight = unions = 0
        credit = excess = Q()
        for key,w in weights[tag]:
            if key[0] != "p":
                continue
            n += 1
            _,z,l,u,d,e,f,order = key
            req,bands = check.request(key,code,check.cut)
            hits=[z==1 or (z==0 and t%4!=1) for t in range(u,16,2**(l-1))]
            absent,depths,job=req
            assert {150,210}-set(absent)==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert sum(min(len(hits),2**(5-d)) for d in depths)==len(depths)*sum(hits)
            if z == 0 and l == 1:
                assert req[:2] == ((210,),(1,2))
                averages.add(req)
            if bands:
                unions+=1
                union_diffs.update(compare_union(tag,key,req,bands))
            elif z == 1 and 7*(1000-e) >= 2000:
                assert req[0] == (150,)
                grouped += 1
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            weight += w
            if z==0:
                excess += w*Q(48*sum(t%4==1 for t in range(u,16,2**(l-1))),864*(1000-d))
            caps = d,e,f
            credit += w*ranks(view,physical,(0,3,6),z,l,u,caps,tag)
            if z < 2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),(0,3,6) if z else (9,)):
                    a0,b,c,m,s = physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:]) == (a0,b,c,m,s)
                    a=a0-s
                    if s:assert (a0,a) in ((1048,888),(888,848))
                    compare(check.raw,z,caps,a,b,c,m,z)
                    H,F,P,C=check.raw(z,caps,a,b,c,m)
                    if a==1048:
                        assert (z,t%4,j)==(0,1,0)
                        F,P=(Q(),)*8,Q()
                    elif a>800:
                        assert z==0 and (t%4==1 or (t%4==3 and j==0))
                        assert m==1 and b==0
                        M=Q(1000-a,1000-d)
                        B=Q(max(0,1000-7*e),7*(1000-e))
                        W=Q(max(0,1000*c-11*f),11*(1000-f))
                        P=M*(1-B)*(1-W)
                    C+=Q(s,1000-d)
                    assert check.cell(z,caps,a0,b,c,m,s)==(H,F,P,C)
        totals[tag] = n, grouped, credit*10**15//weight, excess*10**15//weight,unions
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    diffs = sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size) == {0:517}
    for req in samples.values():
        assert direct(req) == {0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("union increments",sum(union_diffs.values()),"identical",union_diffs[0],"rounded up by one",union_diffs[1],"by two",union_diffs[2])
    print("positive",len(positives),"tests",sum(totals[t][0] for t in positives),
          "grouped",sum(totals[t][1] for t in positives),"unions",sum(totals[t][4] for t in positives))
    for mode in ("fast","signed"):
        h,*rows = (check.here/(mode+".txt")).read_text().splitlines()
        assert h == "case tests grouped unions base credit margin"
        assert [x.split()[0] for x in rows] == list(check.tags)
        margins,reduced = {},{}
        for row in rows:
            tag,n,g,o,b,v,t = row.split()
            assert totals[tag][:3] == (int(n),int(g),int(v))
            assert int(o)==totals[tag][4]
            assert int(b)+int(v) == int(t)
            reduced[tag]=int(b)+totals[tag][3]
            assert int(t)>0 and int(t)>=reduced[tag]
            margins[tag] = int(t)
        print(mode,"minimum positive",min((margins[t],t) for t in positives))
        print(mode,"minimum reduced",min((reduced[t],t) for t in positives))
    print("PASS")


if __name__ == "__main__":
    run()
