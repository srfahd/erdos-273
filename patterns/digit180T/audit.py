"""Audit the normalization, physical profiles and mixed supports."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from joint378.audit import compare as ranks
from anchor02.audit import compare
from sixQuarters.split import direct as average
from together.prefix import direct,split


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,(0,2,3),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(2,0),100:(4,2),112:(2,0),180:(4,2),240:(2,0),250:(2,0),280:(2,0),420:(2,0)}
    if tag[0]=='T':binary[88]=(8,2*int(tag[1]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{4},210:{4}}
    for m in (198,270,330,336,378,396,462):zones[m]={4}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    count=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        count+=g
    return count


@cache
def physical(tag,z,t,j,k):
    i=int(tag[-1]=="D")
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),100:(2,0),126:(0,1+3*k),
            180:(2,1),210:(0,1),250:(0,0),270:(0,1+3*i),330:(0,1)}
    if tag[0]=="T":points[88]=(2*int(tag[1]),0)
    if t%4!=1:points[150]=(0,0)
    active=[m for m,(x,y) in points.items()
       if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    v=[gcd(m,385**3) for m in active]
    assert v.count(55)==z
    a=sum(1000//x for x in v if x in (5,25,125))
    flag=0
    if 180 in active:
        if tag[0]=="G":
            assert {70,210}<=set(active)
            flag=-1
        if tag[0]=="Q" and 40 in active:flag=200
        if tag[0]=="F":
            assert 100 in active
            flag=40
    if tag[0]=="T" and {270,100}<=set(active):flag=40
    return a-max(0,flag),v.count(7),v.count(11),v.count(35),flag


def normalize():
    from itertools import permutations
    total=0
    for t,i,k in product(range(3),range(9),range(3)):
        u=int(t!=i%3)
        p=next(p for p in permutations(range(3)) if p[t]==0 and p[i%3]==u)
        shift=i//3
        f=lambda j:p[j%3]+3*((j//3-shift)%3)
        assert sorted(map(f,range(9)))==list(range(9))
        for j in range(9):
            assert (f(j)==u)==(j==i)
            assert (f(j)%3==0)==(j%3==t)
            assert (f(j)%3==p[k])==(j%3==k)
        total+=1
    return total


def standard(z,caps,a,b,c,n):
    return check.first.first.halves.bound(z,caps,a,b,c,n,z==1 and 7*(1000-caps[1])>=2000)


@cache
def profile(z,caps,a,b,c,n,mark):
    if mark<0:
        assert n==2 and z==1
        from meet270T.audit import compare as empty
        empty(z,caps,a,b,c,n,2)
        assert check.cell(z,caps,a,b,c,n,mark)==check.empty.cell(z,caps,a,b,c,n,2)
        return
    compare(standard,z,caps,a,b,c,n,z)
    H,F,P,C=standard(z,caps,a,b,c,n)
    d=Q(caps[0],1000)
    def h(A):return max(0,(Q(A,1000)-d)/(1-d))
    assert check.cell(z,caps,a,b,c,n,mark)==(H,F,P,C+h(a+mark)-h(a))


def run():
    assert sys.argv[3:]==["--signed"]
    assert set(check.tags)=={x+y for x in ("Q","F","G","T0","T3") for y in ("S","D")}
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    ks=tuple(range(3))
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            req=check.prev.request(key,code,check.cut)
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4!=1) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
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
                    args=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==args
                    profile(z,caps,*args)
        totals[tag]=n,grouped,credit*10**15//weight
    print("triples",normalize(),"residues",residues,"physical",profile.cache_info().currsize,
          "rank",ranks.cache_info().currsize)
    diffs=sum((average(row) for row in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    for req,size in splits:
        assert split(req,size)=={0:517}
    for req in samples.values():
        assert direct(req)=={0:517}
    print("distinct grouped",len(splits),"split prices",517*len(splits),"direct depths",sorted(samples))
    print("tests",sum(v[0] for v in totals.values()),"grouped",sum(v[1] for v in totals.values()))
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(check.tags)
        margins={}
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert totals[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0
            margins[tag]=int(t)
        print(mode,"minimum",min((v,t) for t,v in margins.items()))
    print("PASS")


if __name__=="__main__":
    run()
