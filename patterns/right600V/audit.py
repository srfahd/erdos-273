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
from anchor02.audit import compare
from sixQuarters.split import direct as average
from together.prefix import direct,split


def coverage():
    cases=set()
    for omitted,r,v,h in product((0,2,3),range(4),range(2),range(9)):
        swap=omitted==0 or (omitted==3 and r==2)
        q=r^2 if swap and r%2==0 else r
        h=h^2 if swap and h<8 and h%2==0 else h
        a="012" if omitted==3 else "013"
        if q<=1:s="6089"
        elif not v:s="6083"
        else:
            if a=="012" and h<8 and h%2==0:h=0
            s="60"+str(9 if h==8 else h%4)+"1"
        cases.add(f"{a}-{q}-{s}")
    assert len(cases)==len(check.tags) and cases==set(check.tags)


def options(s):
    # Equality of thirds and equality of ninths classify all relative positions.
    def key(y,h,v):
        parts=(0,y%3,h,v%3)
        return tuple(parts.index(i) for i in parts),y==v
    thirds=range(3) if s[3]=="1" else (9,)
    reps=tuple(check.choices(s))
    assert all(0<=y<2 and h in thirds and 0<=v<9 for y,h,v in reps)
    assert {key(*t) for t in product(range(9),thirds,range(9))}=={key(*t) for t in reps}
    return tuple(product((0,1),thirds,range(9)))


def project(tag):
    a,q,s=tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),s,tuple(map(int,a)),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),250:(2,0),280:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},240:{0,4},
           270:{4},330:{4},336:{0,4},378:{4},420:{0,4},600:{1,2,3,5}}
    if s[-1]=="1":zones[198]={4}
    if s[-1]=="3":zones[198]={0,1,2,3,5}
    if s[2]=="9":binary[112]=(2,1)
    if s[2] in "0123":binary[112]=(16,2*int(s[2]))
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
    a,q,s=tag.split("-")
    y,h,v=k if z else (0,9,0)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*int(q),0),100:(2,0),126:(0,1),
            210:(0,1),250:(0,0),270:(0,1+3*y),330:(0,1),378:(0,1+3*v)}
    if h!=9:points[198]=(0,1+3*h)
    if s[2] in "02":points[112]=(2*int(s[2]),0)
    if str(t%4) in a:points[150]=(0,0)
    live={m:gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0}
    if 60 in live and 150 in live:del live[70]
    v=list(live.values())
    length=sum(1000//x for x in v if x in (5,25,125))
    b=v.count(7)
    if b>4:
        assert b==5 and all(m in live for m in (28,42,112,126,378))
        b-=1
    assert v.count(55)==z
    return length,b,v.count(11),v.count(35)


@cache
def standard(mark):
    return lambda z,caps,a,b,c,n: check.halves.bound(mark,caps,a,b,c,n,z==1 and 7*(1000-caps[1])>=2000)


@cache
def profile(z,caps,a,b,c,n):
    computed=check.cell(z,caps,a,b,c,n)
    mark=z
    if n:
        compare(standard(mark),z,caps,a,b,c,n,mark)
        assert computed==standard(mark)(z,caps,a,b,c,n)
    else:
        assert z==mark==b==0 and a in (688,888)
        lengths=Q(min(a,800),1000),Q(b,7),Q(c,11)
        delta=[Q(d,1000) for d in caps]
        losses=[max(0,L-d)/(1-d) for L,d in zip(lengths,delta)]
        widths=[1/(p*(1-d)) for p,d in zip((5,7,11),delta)]
        high=tuple(prod(1 if bit or w==1 else 1-L/(1-w)
                        for bit,L,w in zip(bits,losses,widths)) for bits in product(range(2),repeat=3))
        pure=min(1,Q(1000-a,1000-caps[0]))*(1-losses[2])
        assert computed==(losses[0],high,pure,0)


def run(check=check,coverage=coverage,project=project,weights=None):
    assert sys.argv[3:]==["--signed"]
    coverage()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    if weights is None:weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    frequency=Counter()
    for tag in check.tags:
        ks=options(tag.split("-")[2])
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
