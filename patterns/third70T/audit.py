"""Audit physical profiles and mixed supports."""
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


from all270 import signed as calc


def split_ternary(row):
    # Split the outer strip physically and put 70 on just half of it.
    absent,depths,job=row
    shape,caps,order,bands=job
    assert (absent,depths)==((210,),(2,)) and order[-1]==210
    scale,ev=calc.events(shape,bands)
    data=[]
    for a,b,n,x in zip(*[ev[i::4] for i in range(4)]):
        if b==1:
            assert n%2==0 and 0<=x<=n
            data.extend((a,1,n//2,x//2,a,2,n//2,x-x//2))
        else:
            data.extend((a,b+1,n,x))
    cells=(calc.c_int64*len(data))(*data)
    def entry(m):
        a,b,i,j,k=calc.mixed[m]
        if m==210:a=99
        if m==150:a=2
        if m==70:b=2
        elif b>1:b+=1
        return a,b,i,j,k
    labels=(calc.c_int*(5*len(order)))(*(v for m in order for v in entry(m)))
    result=(calc.c_int64*(2*len(order)))()
    assert not calc.price(*caps,labels,len(cells)//4,cells,result)
    raw=bytes(result)
    unit=calc.area*scale*78125*117649*161051
    for d in caps:unit*=1000-d
    got=check.price((True,row))
    diffs=Counter()
    for i,m in enumerate(order):
        val=int.from_bytes(raw[i*16:(i+1)*16],sys.byteorder,signed=True)
        assert val>=0
        actual=(val*calc.S+unit-1)//unit
        assert got[m] in (actual,actual+1)
        diffs[got[m]-actual]+=1
    return diffs


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(tag),(0,2,3),(0,1,2,3))
    q=int(tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*q),100:(4,2),112:(2,0),180:(4,0),240:(2,0),250:(2,0),280:(2,0),420:(2,0)}
    if q==3:binary[280]=(8,0)
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{0},210:{4}}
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
    q=int(tag)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*q,0),100:(2,0),126:(0,1),
            210:(0,1),180:(0,0),250:(0,0),270:(0,1+3*(k//9)),
            330:(0,1),378:(0,1+3*(k%9))}
    if t%4!=1:points[150]=(0,0)
    if q==3:points[280]=(0,0)
    live={m:gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0}
    v=list(live.values())
    a=sum(1000//x for x in v if x in (5,25,125))
    if 180 in live:
        assert (z,t%2,j%3,a)==(0,0,0,648)
        v.remove(live[70])
    assert v.count(55)==z
    return a,v.count(7),v.count(11),min(v.count(35),6-v.count(7)),0


def standard(z,caps,a,b,c,n):
    return check.halves.bound(z,caps,a,b,c,n,z==1 and 7*(1000-caps[1])>=2000)


@cache
def profile(z,caps,a,b,c,n,saving):
    assert saving==0
    if n:
        compare(standard,z,caps,a,b,c,n,z)
        assert check.cell(z,caps,a,b,c,n,saving)==standard(z,caps,a,b,c,n)
    else:
        assert z==0 and a==648 and b==1
        lengths=Q(a,1000),Q(b,7),Q(c,11)
        delta=[Q(d,1000) for d in caps]
        losses=[max(0,L-d)/(1-d) for L,d in zip(lengths,delta)]
        widths=[1/(p*(1-d)) for p,d in zip((5,7,11),delta)]
        from math import prod
        h=tuple(prod(1 if bit or w==1 else 1-L/(1-w)
                     for bit,L,w in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
        p=prod(1-L for L in losses)
        credit=(1-losses[0])*losses[1]*losses[2]
        assert check.cell(z,caps,a,b,c,n,saving)==(losses[0],h,p,credit)


def run():
    assert sys.argv[3:]==["--signed"]
    assert set(check.tags)=={"0","1","3"}
    short=set()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    ks=tuple(range(81))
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
            assert used==(z==0 and all(t%2==0 for t in range(u,16,2**(l-1))))
            if used:short.add(req)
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
    print("residues",residues,"physical",profile.cache_info().currsize,
          "rank",ranks.cache_info().currsize)
    diffs=sum((split_ternary(row) for row in short),Counter())
    print("short",len(short),"exact",diffs[0],"rounded up by one",diffs[1])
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
