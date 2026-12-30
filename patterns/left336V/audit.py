"""Audit addresses, sorted profiles, grouped prefixes and the width-three-eighths rule."""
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
from low600V import audit as previous
from joint378.audit import compare as ranks
from sixQuarters.split import direct as average
from together.prefix import direct, split
cell=check.cell

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    a,q,p,m=tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),p,8,9,tuple(map(int,a)),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),112:(4,0),250:(2,0),280:(4,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},240:{0,4},
           270:{0},330:{4},336:{0,4},378:{4},420:{0,4},198:{4},600:{0,4},396:{4},462:{4}}
    if m=="336":binary[336]=(4,2)
    else:
        binary[600]=(4,0)
        zones[600]={4}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones)|{112,600})<=labels
    count=0
    for label in labels:
        d,r=binary.get(label,(1,0))
        choices=zones.get(label,range(6))
        g=gcd(label,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices
                  and not (label==420 and i%6==0 and i%4==2)}
        assert expected=={i for i in range(g) if check.allowed(tag,label,i,code,None,check.cut)}
        count+=g
    return count


@cache
def physical(tag,z,t,j,k):
    return previous.physical(tag[:7]+"89",z,t,j,k)


profile=previous.profile


def coverage():
    cases=set()
    for missing,r,d in product((0,2,3),range(4),range(5)):
        if missing==0 or (missing==3 and r==2):
            missing,r=(2,1,0,3)[missing],(2,1,0,3)[r]
        a="012" if missing==3 else "013"
        p="F" if d==4 else "D"
        cases.add(f"{a}-{r}-{p}")
    assert cases==set(check.lists)
    assert set(check.tags)=={t+"-"+m for t in cases for m in ("336","600")}


def run():
    assert sys.argv[3:]==["--signed"]
    coverage()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.certificates()
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    frequency=Counter()
    ks=tuple(range(9))
    for tag in check.tags:
        assert weights[tag] is weights[tag[:7]+"-336"]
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
