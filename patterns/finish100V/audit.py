"""Audit the coverage of the positions, support lengths, event widths and ranks."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,prod
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from joint378.audit import compare as ranks
from sixQuarters.split import direct as average
from together.prefix import direct,split


from share100T.audit import compare


def coverage():
    cases=set()
    for omitted,r,v,h,x,y in product((0,2,3),range(4),range(2),range(2),range(9),range(4)):
        exchange=(2,1,0,3) if omitted==0 or (omitted==3 and r==2) else (0,1,2,3)
        mask="".join(map(str,sorted(set(range(4))-{exchange[omitted]})))
        q=exchange[r]
        t=exchange[x%4] if x<8 else "e"
        w=exchange[y]
        for z,j,d in product(range(2),range(9),range(5)):
            p=("B" if j%3==0 else "C") if z else ("F" if d==4 else "D")
            s=f"{v}{h}" if q==3 else "x"
            if s=="10":
                if mask=="013":s+=str(t)
                elif p=="F":s+=str(w if w!=2 else 0)
            cases.add(f"{mask}-{q}-{p}-{s}")
    assert len(cases)==len(check.tags)==70 and cases==set(check.tags)


def project(tag):
    a,q,p,s=tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),p,s,tuple(map(int,a)),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),250:(2,0),280:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},240:{0,4},
           270:{4} if p in "BC" else {0},330:{4},378:{4},420:{0,4}}
    if q=="3":
        zones[420]={4*int(s[0])}
        binary[420]=(4,2*int(s[1]))
        if s[:2]=="10":
            if a=="013":binary[112]=(2,1) if s[-1]=="e" else (16,2*int(s[-1]))
            elif p=="F":binary[280]=(8,2*int(s[-1]))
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
    a,q,p,s=tag.split("-")
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*int(q),0),100:(2,0),126:(0,1),
            210:(0,1),250:(0,0),378:(0,1+3*k)}
    points[330]=(0,1)
    points[270]=(0,{"D":0,"F":0,"B":1,"C":4}[p])
    if q=="3":
        points[420]=(2*int(s[1]),int(s[0]))
        if s[:2]=="10" and s[-1]!="e":
            if a=="013":points[112]=(2*int(s[-1]),0)
            elif p=="F":points[280]=(2*int(s[-1]),0)
    if str(t%4) in a:points[150]=(0,0)
    live={m:gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0}
    assert (330 in live)==bool(z)
    loss=0 if z==0 and 150 not in live else sum(m in live for m in (100,150))
    total=sum(1000//x for x in live.values() if x in (5,25,125))
    if 270 in live:
        if p=="D" and 40 in live:
            assert {10,30,40,60}<=live.keys()
            del live[270]
        if p=="F" and 40 not in live and 150 in live:
            del live[150]
            live.pop(100,None)
            assert loss in (1,2)
    v=list(live.values())
    length=sum(1000//x for x in v if x in (5,25,125))
    b=min(v.count(7),4)
    n=min(v.count(35),6-b)
    assert n>=1+z
    return length,b,v.count(11),n,loss,total-length


@cache
def profile(z,caps,a,b,c,n,loss,drop):
    compare(z,caps,a,b,c,n,loss)
    H,F,P,C=check.bound(z,caps,a,b,c,n,loss)
    d=caps[0]
    extra=Q(drop-min(drop,max(0,d-a)),1000-d)
    assert check.cell(z,caps,a,b,c,n,loss,drop)==(H,F,P,C+extra)


def run():
    assert sys.argv[3:]==["--signed"]
    coverage()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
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
            req=check.prev.request(key,code,check.cut)
            absent,depths,job=req
            grid=range(u,16,2**(l-1))
            hits=sum(z==1 or (z==0 and t%4 in code[-2]) for t in grid)
            assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
            tail=absent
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
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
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
