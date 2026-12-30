"""Audit the local ternary orbits, sixteenth profiles, prices and credits of each list."""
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


def project(tag):
    mask, q, p = tag.split("-")
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,int(q),p,tuple(map(int,mask)),(0,1,2,3))
    assert mask in ("012","013") and q=="3"
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),88:(8,2*int(q)),
            100:(4,2),112:(4,0),180:(4,0),240:(4,0),250:(2,0),280:(4,0),336:(4,0)}
    if p[2]!="8":binary[112]=(16,2*int(p[2]))
    if p[3]!="8":binary[396]=(4,2*int(p[3]))
    if p[5]!="9":binary[336]=(16,2*int(p[5]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},180:{0},198:{4},210:{4},
           240:{0},270:{0},330:{4},336:{4},378:{4},396:{4},
           420:{0,4},462:{4},600:{0,4}}
    core = check.base.core
    labels = set(core.mixed) | set(core.domain(check.cut)[0][1])
    assert (set(binary) | set(zones) | {352}) <= labels
    count = 0
    for m in labels:
        d,r = binary.get(m,(1,0))
        choices = zones.get(m,range(6))
        g = gcd(m,144)
        addresses={i for i in range(r,144,d) if i%6 in choices}
        if m==352:
            # First form the actual addresses mod 32, then project mod gcd(m,144).
            physical32={6} if p[6]=="3" else {x for x in range(32) if x%8!=6}
            assert g==16
            addresses=physical32
        if m==420:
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
    v,r,s=k if z else (9,9,9)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*int(q),0),100:(2,0),
            126:(0,1),210:(0,1),250:(0,0),
            180:(0,3*int(p[1])),270:(0,0),330:(0,1),378:(0,1+3*v)}
    if r<3:points[198]=(0,1+3*r)
    if p[2]!="8":points[112]=(2*int(p[2]),0)
    if s<3:points[396]=(2*int(p[3]),1+3*s)
    if p[5]!="9":points[336]=(2*int(p[5]),1)
    if p[6]=="3":points[352]=(6,0)
    if str(t%4) in mask:points[150]=(0,0)
    live={m:gcd(m,385**3) for m,(x,w) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-w)%gcd(m,27)==0}
    assert (330 in live)==(z==1)
    if 60 in live and 150 in live:del live[70]
    total = sum(1000//x for x in live.values() if x in (5,25,125))
    if 270 in live:
        if p[0]=="D" and 40 in live:
            assert {10,30,40,60}<=live.keys()
            del live[270]
        if p[0]=="F" and 40 not in live:
            # All lifted cells of 150 and 100 fall inside the row of 270.
            # Only charge a saving for a label in the nominal comparison.
            live.pop(150,None)
            live.pop(100,None)
    factors = list(live.values())
    a = sum(1000//x for x in factors if x in (5,25,125))
    b=factors.count(7)
    c=factors.count(11)
    n=factors.count(35)
    assert b<=6 and c<=(6 if z else 3) and c+int(330 in live)<=10
    assert (352 in live)==(p[6]=="3" and t==3)
    if b>4:
        assert z==1 and {28,42}<=live.keys()
        assert {m for m,x in live.items() if x==7}<={28,42,112,126,336,378}
    if z==1:
        assert {70,210}<=live.keys() and n==2
    assert min(4,b)+n<=6
    return a,min(b,4),c,n,total-a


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
        assert not s and a<=648
        verify(z,caps,a,b,c,n,s)
        return
    C+=Q(s-min(s,max(0,d-a)),1000-d)
    if a>800 and b:
        assert n==1 and b in (1,2) and (a,s) in ((848,0),(808,40),(808,0))
    elif a>800:
        assert z==b==0 and n<=1
        gamma7=1-Q(max(0,1000*n-7*e),7*(1000-e))
        gamma11=1-Q(max(0,1000*c-11*f),11*(1000-f))
        P=Q(max(0,1000-a),1000-d)*gamma7*gamma11
        if a>=1000:
            F=(Q(),)*8
    assert cell(z,caps,a,b,c,n,s)==(H,F,P,C)


def coverage():
    # The outer case partition is checked separately. For each comparison
    # enumerate the unreduced positions of 126,378,198,396 in region 1.
    assert check.tags and len(set(check.tags))==len(check.tags)
    def key(c,v,r,s):
        xs=(c,v%3,r,s)
        return tuple(xs.index(x) for x in xs)
    wanted={x:set() for x in "ABCDHU"}
    for c,v,r,s in product(range(3),range(9),range(3),range(3)):
        wanted["A"].add(key(c,v,r,9))
        x=key(c,v,r,s)
        wanted["U"].add(x)
        if len(set((c,r,s)))==3:wanted["C"].add(x)
        else:
            wanted["H"].add(x)
            wanted["B" if r==s else "D"].add(x)
    for tag in check.tags:
        p=tag.split("-")[2]
        assert len(p)==7 and p[0] in "DF" and p[1] in "01"
        assert p[2] in "02468" and p[3] in "018"
        assert p[4] in wanted and p[5] in "02469" and p[6] in "3X"
        reps=check.choices(p)
        if p[3]=="8":
            assert p[4] in "AU" and all(s==9 for _,_,s in reps)
            kind="A"
        else:
            assert all(s in range(3) for _,_,s in reps)
            kind="U" if p[4]=="A" else p[4]
        assert all(v in range(3) and r in range(3) for v,r,s in reps)
        assert wanted[kind]=={key(0,v,r,s) for v,r,s in reps}
        assert len(wanted[kind])==len(reps)


def mean(values):
    return sum(values,Q())/len(values)


def band(values,rank):
    # For rank four take the maximum of the two largest high coefficients.
    # The discount at 5 is sorted in reverse order and tied on the pair.
    if rank==4:return values[0]
    end=2**(5-rank)
    return mean(values[end//2:end])


@cache
def ranks(z,l,u,caps,tag):
    code=check.code_for(tag)
    H,W,P,C=check.prev.b.envelope(z,l,u,caps,code)
    if z>=3:
        assert not W and not P and not C and not any(H[0]+H[1])
        return Q()
    assert 1<=l<=4 and u in range(2**(l-1))
    ks=check.choices(code[11]) if z else (9,)
    grid=range(u,16,2**(l-1))
    data=[[[cell(z,caps,*physical(tag,z,t,j,k)) for t in grid] for j in range(9)]
          for k in ks]
    # The discount at 5 is unchanged by 352. Compare the two children
    # explicitly before extracting its band from either of them.
    for rows in data:
        for j,row in enumerate(rows):
            h=[v[0] for v in row]
            assert h[:len(h)//2]==h[len(h)//2:]
            assert h==[v[0] for v in data[0][j]]
    assert len(W)==16*(5-l) and len(P)==8
    for a in range(l,5):
        h=sorted(band(sorted(v[0] for v in row),a) for row in data[0])
        assert h[0]==h[2]==H[0][a-1] and mean(h[3:])==H[1][a-1],(z,l,u,caps,tag,a,h,H)
        for i,bits in enumerate(product(range(2),repeat=3)):
            high=[sorted(band(sorted((v[1][i] for v in row),reverse=True),a)
                         for row in rows) for rows in data]
            assert W[bits,a,False]==max(h[-1] for h in high)
            assert W[bits,a,True]==max(mean(h[:6]) for h in high)
    if l==4:
        assert all(row[2]==row[3] for row in H)
    for a in range(1,5):
        n=1 if a==4 else 2**(5-max(a,l))
        pure=[[mean(sorted((v[2] for v in row),reverse=True)[:n]) for row in rows]
              for rows in data]
        assert P[a,False]==max(map(max,pure)) and P[a,True]==max(map(mean,pure))
    credit=min(sum(v[3] for row in rows for v in row) for rows in data)/(6*16*9)
    assert C==credit
    return credit


def run():
    assert sys.argv[3:]==["--signed"]
    coverage()
    check.core.tables(Path(sys.argv[1]))
    check.install()
    weights=check.certificates()
    assert set(weights)==set(check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    frequency=Counter()
    for tag in check.tags:
        ks=check.choices(tag.split("-")[2])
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
            credit+=w*ranks(z,l,u,caps,tag)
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
