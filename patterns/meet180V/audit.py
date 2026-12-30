"""Audit mixed supports, ternary orbits, marks and the adjustment for 462."""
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
from joint378.audit import compare as ranks
from sixQuarters.split import direct as average
from together.prefix import direct, split
cell=check.cell

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    mask, q, p = tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),p,tuple(map(int,mask)),(0,1,2,3))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),88:(8,2*int(q)),
            100:(4,2),112:(4,0),180:(4,0),250:(2,0),280:(4,0),336:(4,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{0},198:{4},210:{4},
           240:{0,4},270:{4},330:{4},336:{0,4},378:{4},396:{4},
           420:{0,4},462:{4},600:{0,4}}
    if p[0]!="8":binary[112]=(16,2*int(p[0]))
    if p[4]!="9":binary[280]=(8,2*int(p[4]))
    if p[2:4]!="92":
        binary[420]=(4,2*int(p[3]))
        zones[420]={4*int(p[2])}
    if p[1]!="U":binary[396]=(4,0 if p[1]=="A" else 2)
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones)) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        addresses={i for i in range(r,144,d) if i%6 in choices}
        if m==420 and p[2:4]=="92":
            addresses={i for i in addresses if i%6!=0 or i%4==0}
            assert {i%12 for i in addresses}=={0,4,10}
        if m==600:
            addresses={i for i in addresses if i%6!=4 or i%4==2}
            assert {i%12 for i in addresses}=={0,6,10}
        expected={i%g for i in addresses}
        assert expected=={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)},(tag,m)
        count+=g
    return count


@cache
def physical(tag,z,t,j,k):
    mask,q,p=tag.split("-")
    y,v,H,r,s=k if z else (9,9,9,9,9)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*int(q),0),100:(2,0),
            126:(0,1),180:(0,0),210:(0,1),250:(0,0),
            270:(0,1+3*y),330:(0,1),378:(0,1+3*v)}
    if str(t%4) in mask:points[150]=(0,0)
    if p[0]!="8":points[112]=(2*int(p[0]),0)
    if p[4]!="9":points[280]=(2*int(p[4]),0)
    if p[2:4]!="92":points[420]=(2*int(p[3]),int(p[2]))
    if r<3:points[198]=(0,1+3*r)
    if z:points[396]=(2*H,1+3*s)
    live={m:gcd(m,385**3) for m,(x,w) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-w)%gcd(m,27)==0}
    assert (330 in live)==(z==1)
    if 60 in live and 150 in live:del live[70]
    factors=list(live.values())
    a=sum(1000//x for x in factors if x in (5,25,125))
    assert (a>=1000)==(factors.count(5)>=5)
    assert (180 in live)==(z==0 and t%2==0 and j%3==0)
    b=factors.count(7)
    assert b<=5 and (b<=4 or {28,42,112,126,378}<=live.keys())
    assert z==0 or a<=648
    return a,min(4,b),factors.count(11),min(6-min(4,b),factors.count(35)),0


# Independent integer-scaled savings as in charge462V/cells.py.
def verify(z,caps,a,b,c,n,s):
    assert z==1
    H,high,pure,C=check.raw(z,caps,a,b,c,n)
    observed=check.cell(z,caps,a,b,c,n,s)
    d,e,f=caps
    A,B=7000-7*e,11000-11*f
    if z!=1 or A==1000 or B==1000 or d==800:
        assert observed==(H,high,pure,C)
        return "unchanged"
    g=1+(A>=2000)
    def loss(i,j):return 1000*max(0,1000-max(0,7*e-1000*(b+i))-max(0,11*f-1000*(c+j)))
    def u(i):return max(0,1000*(b+i)-7*e)
    def v(i):return max(0,1000*(c+i)-11*f)
    D=u(g)-u(0)+(n-g)*(u(1)-u(0))
    F=v(1)-v(0)
    room=(A-u(0)-D)*(B-v(1))-loss(0,1)
    cross=min(room,D*F)
    E=min(room-cross,loss(g,0)-loss(0,0))
    assert E>=0 and cross>=0
    r=Q(200,1000-d)
    widths=[r-Q(min(160,max(0,d-a-160*i)),1000-d) for i in range(n-g+1)]
    gross=E*widths[0]+(loss(0,1)-loss(0,0))*r
    if D:
        wmean=((u(g)-u(0))*widths[0]+(u(1)-u(0))*sum(widths[1:]))/D
        gross+=cross*wmean
    corrected=list(high)
    for i,bits in enumerate(product(range(2),repeat=3)):
        if bits==(0,0,0):
            rebate=(gross+loss(0,0)*(1-H-r))/((A-1000)*(B-1000)*(1-r))
        elif bits==(1,0,0):
            rebate=Q(loss(0,0),(A-1000)*(B-1000))
        else:continue
        corrected[i]=max(0,high[i]-rebate)
    newpure=max(0,pure-(gross+loss(0,0)*(1-H))/(A*B))
    assert observed==(H,tuple(corrected),newpure,C)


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
    d,e,f=caps
    if z==1:
        verify(z,caps,a,b,c,n,s)
        return
    if a>800 and not z:
        assert z==b==0 and n<=1
        assert C==Q(max(a-1000,0),1000-d)
        gamma7=1-Q(max(0,1000*n-7*e),7*(1000-e))
        gamma11=1-Q(max(0,1000*c-11*f),11*(1000-f))
        P=Q(max(0,1000-a),1000-d)*gamma7*gamma11
        if a>=1000:
            F=(Q(),)*8
    assert cell(z,caps,a,b,c,n,s)==(H,F,P,C)


def coverage():
    # The lists are read as individual exclusions. Check every possible
    # address against the conclusions, allowing overlap between exclusions.
    tags=set(check.tags)
    assert len(tags)==len(check.tags)
    def orbit(c,y,v,h,r,s):
        order=list(dict.fromkeys([c,y%3,0,1,2]))
        def f(i):return order.index(i%3)
        return f(y),f(v)+3*(y!=v and f(y)==f(v)),h,f(r),f(s)
    reps={k:set() for k in "UABCDEF"}
    for c,y,v,h,r,s in product(range(3),range(9),range(9),range(2),range(3),range(3)):
        k=orbit(c,y,v,h,r,s)
        reps["U"].add(k)
        if not h:reps["A"].add(k)
        else:
            reps["F"].add(k)
            if r==s:reps["B"].add(k)
            else:
                reps["E"].add(k)
                reps["D" if c in (r,s) else "C"].add(k)
    for t in tags:
        p=t.split("-")[-1]
        assert set(check.choices(p))==reps[p[1]]
    seen=set()
    remained=Counter()
    for missing,q,e,b,addr,h,rel in product((0,2,3),range(4),range(0,8,2),(0,2),
                                           ("00","10","11"),(0,1),"BCD"):
        swap=missing==0 or (missing==3 and q==2)
        def f(i):return (i^2 if swap and i%2==0 else i)%4
        a="012" if missing==3 else "013"
        r=f(q)
        selectors=("A","U") if not h else (rel,"F","U")+(("E",) if rel!="B" else ())
        candidates={f"{a}-{r}-{i}{s}{w}{j}" for i in ("8",str(f(e))) for s in selectors
                    for w in ("92",addr) for j in ("9",str(f(b)))}
        present=tags & candidates
        seen.update(present)
        if not present:
            assert h==1 and r==3 and addr=="00" and rel in ("C","D")
            remained[a,r,addr,rel]+=1
    assert seen==tags
    print("remaining groups",sorted(remained))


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
    for tag in check.tags:
        ks=check.choices(tag.split("-")[-1])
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
            if (z,l,u)==(3,1,3):
                assert set(check.core.grid(z,l,u))==set(check.core.grid(3,1,0))
                assert job[0]==check.weighted3.SHAPE
                for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
                    g=gcd(m,144)
                    assert check.core.residues(z,l,u,g)=={x%g for x in range(3,144,6)}
            grid=range(0 if z>=3 else u,16,2**(l-1))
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
    print("physical positions",physical.cache_info().currsize)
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
