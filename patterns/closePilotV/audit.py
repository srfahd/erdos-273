"""Audit the 352/400 split, physical counts, rank envelopes and grouped prices."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,prod
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check
from anchor02.audit import compare
from sixQuarters.split import direct as average
from together.prefix import direct, split
cell=check.cell

if not __debug__:
    raise RuntimeError("Enable assertions")



def bucket(x):
    return 9 if x is None or x%2 else x//2%8


def coverage():
    cases=Counter()
    for x,y in product([None,*range(352)],[None,*range(400)]):
        j=bucket(x)
        k=bucket(y) if j in (3,7) else 8
        cases[f"013-3-60{j}{k}"]+=1
    assert sum(cases.values())==353*401
    assert set(check.tags)==cases.keys() and len(check.tags)==len(cases)==25
    # The unprescribed sixteenth of 352 may be exchanged within its eighth.
    for j in range(8):
        for t in range(16):
            u=t^8 if t%8==j else t
            assert (u==j)==(t==j+8) and u%8==t%8


def placements():
    count=0
    for tag in check.tags:
        params=check.code_for(tag)[7:]
        for z,t,j,k in product(range(2),range(16),range(9),range(9)):
            assert check.position(z,t,j,k,params)==physical(tag,z,t,j,k)
            count+=1
    print("placements",count)


def project(tag):
    a,q,s=tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,3,s,(0,1,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,6),100:(4,2),112:(16,4),180:(4,0),240:(16,0),
            250:(2,0),280:(8,4),336:(16,0),396:(4,2),420:(4,0),600:(8,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{0},198:{4},
           210:{4},240:{0},270:{0},330:{4},336:{4},378:{4},396:{4},420:{4},
           462:{4},600:{0}}
    for m,j in zip((352,400),map(int,s[-2:])):
        if j==9:binary[m]=2,1
        if j<8:binary[m]=16,2*j
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        got={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        assert got==expected,(tag,m,got,expected)
        total+=g
    return total


@cache
def physical(tag,z,t,j,k):
    # A pair is a binary and a ternary residue before the low-prime projections.
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(6,0),100:(2,0),112:(4,0),
            126:(0,1),180:(0,3),198:(0,4),210:(0,1),240:(0,0),250:(0,0),
            270:(0,0),280:(4,0),330:(0,1),336:(0,1),378:(0,1+3*k),
            396:(2,4),420:(0,1),600:(0,0)}
    for m,i in zip((352,400),map(int,tag[-2:])):
        if i<8:points[m]=2*i,0
    if t%4!=2:points[150]=0,0
    live={m:gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0}
    assert (330 in live)==(z==1)
    if 60 in live and 150 in live:del live[70]
    total=sum(1000//x for x in live.values() if x in (5,25,125))
    if 270 in live and 40 in live:
        assert {10,30,40,60}<=live.keys()
        del live[270]
    factors=list(live.values())
    a=sum(1000//x for x in factors if x in (5,25,125))
    b=factors.count(7)
    if b>4:
        assert b==5 and {28,42,126,378}<=live.keys() and len({112,336}&live.keys())==1
        b-=1
    n=min(6-b,factors.count(35))
    assert n>=2*z
    return a,b,factors.count(11),n,total-a


@cache
def profile(z,caps,a,b,c,n,s):
    if n:
        compare(check.raw,z,caps,a,b,c,n,z)
        H,F,P,C=check.raw(z,caps,a,b,c,n)
    else:
        assert z==b==0
        lengths=Q(min(a,800),1000),Q(b,7),Q(c,11)
        delta=[Q(d,1000) for d in caps]
        losses=[max(0,L-d)/(1-d) for L,d in zip(lengths,delta)]
        widths=[1/(p*(1-d)) for p,d in zip((5,7,11),delta)]
        H=losses[0]
        F=tuple(prod(1 if bit or w==1 else 1-L/(1-w)
                     for bit,L,w in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
        P=(1-H)*(1-losses[2])
        C=Q(max(0,a-1000),1000-caps[0])
        assert (H,F,P,C)==check.raw(z,caps,a,b,c,n)
    d=caps[0]
    C+=Q(s-min(s,max(0,d-a)),1000-d)

    if a>800 and z==b==n==0:
        P=min(1,Q(1000-a,1000-d))*(1-Q(max(0,1000*c-11*caps[2]),11*(1000-caps[2])))
    assert cell(z,caps,a,b,c,n,s)==(H,F,P,C)


def mean(s):
    return sum(s,Q())/len(s)


def rank(s,a):
    # At the last binary rank use the larger of the two remaining bounds.
    if a==4:return s[0]
    n=2**(5-a)
    return mean(s[n//2:n])


@cache
def ranks(c,point,ks,z,l,u,caps,tag):
    code=c.code_for(tag)
    H,W,P,C=c.b.envelope(z,l,u,caps,code)
    if z>=3:
        assert not W and not P and not C and not any(H[0]+H[1])
        return Q()
    data=[]
    for k in ks if z else (9,):
        grid=[[c.cell(z,caps,*point(tag,z,t,j,k)) for t in range(u,16,2**(l-1))]
              for j in range(9)]
        data.append(grid)
    for a in range(l,5):
        h=sorted(rank(sorted(v[0] for v in row),a) for row in data[0])
        assert h[0]==h[2]==H[0][a-1] and mean(h[3:])==H[1][a-1]
        for i,bits in enumerate(product(range(2),repeat=3)):
            high=[sorted(rank(sorted((v[1][i] for v in row),reverse=True),a)
                         for row in grid) for grid in data]
            assert W[bits,a,False]==max(h[-1] for h in high)
            assert W[bits,a,True]==max(mean(h[:6]) for h in high)
    if l==4:
        assert all(r[2]==r[3] for r in H)
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        pure=[[mean(sorted((v[2] for v in row),reverse=True)[:n]) for row in grid]
              for grid in data]
        assert P[a,False]==max(map(max,pure)) and P[a,True]==max(map(mean,pure))
    credit=min(sum(v[3] for row in grid for v in row) for grid in data)/(6*16*9)
    assert C==credit
    return credit


def run():
    assert sys.argv[3:]==["--signed"]
    coverage()
    placements()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    frequency=Counter()
    ks=tuple(range(9))
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            used,req=check.request(key,code,check.cut)
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4 in code[-2]) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            retained=sum(z!=0 or not t%2 or t%4 not in code[-2] for t in grid)
            width=sum(min(len(grid),2**(5-d)) for d in used)
            if z==0 and l==1:assert used==(1,) and width>=retained
            else:
                assert bool(used)==bool(retained) and width==len(used)*retained
            frequency[used]+=1
            tail=absent if used else absent+(70,)
            assert job[2]==tuple(m for m in order if m not in tail)+tail
            if hits:
                assert sum(min(len(grid),2**(5-d)) for d in depths)==len(depths)*hits
            if z==0 and l==1:
                assert req[:2]==((210,),(1,2))
                averages.add(req)
            if z==1 and 7*(1000-e)>=2000:
                grouped+=1
                splits.add((req,2**(4-l)))
                samples.setdefault(l,req)
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(grid,range(9),ks if z else (9,)):
                    data=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==data
                    profile(z,caps,*data)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",profile.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("70 depths",sorted(frequency.items()))
    diffs=sum((average(req) for req in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size)=={0:517}
    for req in samples.values():
        assert direct(req)=={0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("cases",len(totals),"tests",sum(t[0] for t in totals.values()),
          "grouped",sum(t[1] for t in totals.values()))
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(check.tags)
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert totals[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0
        print(mode,"minimum",*min((int(r.split()[-1]),r.split()[0]) for r in rows))
    print("PASS")


if __name__=="__main__":
    run()
