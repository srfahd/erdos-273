"""Enumerate the projections, support lengths, physical ranks and mixed averages."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys

if __package__:
    from . import check
else:
    import check
from joint378.audit import compare as ranks
from joint378 import physical as independent
from sixQuarters.split import direct

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    s,h,p=map(int,tag)
    code=check.code_for(tag)
    assert code[7:10]==(s,h,p)
    assert code[-2:]==(tuple(q for q in range(4) if q!=s),tuple(range(4)))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    count=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,check.cut)}
        count+=g
    return count


@cache
def physical(tag,z,t,j,k):
    s,h,p=map(int,tag)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),126:(0,1),210:(0,1)}
    if t%4!=s:
        points.update({100:(2*p,0),150:(0,0)})
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    return (sum(1000//x for x in live if x in (5,25)),live.count(7),
            live.count(11),live.count(35))


def run():
    assert set(check.tags)=={f"{s}{h}{s}" for s,h in product(range(2),repeat=2)}
    assert sys.argv[3:]==["--signed"]
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=omitted=0
    totals,averages={},set()
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        s,h,p=map(int,tag)
        n=0
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            short,drop,row=check.request(key,code,check.cut)
            absent,depths,job=row
            grid=range(u,16,2**(l-1))
            left=sum(z==0 and t%4!=s for t in grid)
            right=len(grid)*(z==1)
            hundred=sum(z<2 and t%2==p and t%4!=s for t in grid)
            assert short==(z<2)
            assert drop==(z<2 and not hundred)
            if hundred:assert hundred==min(len(grid),2**(5-3))
            if drop:omitted+=1
            assert set(absent)==({150} if not left else set())|({210} if not right else set())
            if left or right:
                assert sum(min(len(grid),2**(5-a)) for a in depths)==len(depths)*(left+right)
            gone=set(absent)|({100} if drop else set())
            assert job[2]==tuple(m for m in order if m not in gone)+absent+((100,) if drop else ())
            if z==0 and l==1:
                assert not drop and row[:2]==((210,),(1,2))
                averages.add(row)
            caps=d,e,f
            assert ranks(view,physical,(9,),z,l,u,caps,tag)==0
            if z<2:
                for t,j in product(grid,range(9)):
                    args=physical(tag,z,t,j,9)
                    assert check.position(z,t,j,9,code[7:])==args
                    independent.compare(0,caps,*args)
                    assert check.cell(z,caps,*args)==independent.check.cell(0,caps,*args)
        totals[tag]=n
    print("residues",residues,"physical",independent.compare.cache_info().currsize,
          "rank",ranks.cache_info().currsize)
    old=check.core.mixed[100]
    check.core.mixed[100]=(3,0,2,0,0)
    diffs=sum((direct(row) for row in averages),Counter())
    check.core.mixed[100]=old
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    print("tests",sum(totals.values()),"without 100 in large regions",omitted)
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests base credit margin"
        assert [x.split()[0] for x in rows]==list(check.tags)
        margins={}
        for row in rows:
            tag,n,b,v,t=row.split()
            assert totals[tag]==int(n)
            assert int(v)==0 and int(b)==int(t)>0
            margins[tag]=int(t)
        print(mode,"minimum",min((v,t) for t,v in margins.items()))
    print("PASS")


if __name__=="__main__":
    run()
