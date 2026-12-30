"""Enumerate supports, reserve capacity, initial intervals and rank profiles."""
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
from anchor02.audit import compare as prior
from halves02.check import bound

def project(tag):
    code=check.code_for(tag)
    assert code[7:10]==(1,1,1) and code[-2:]==((0,2,3),(0,1,2,3))
    q=int(tag[0])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*q),100:(4,2),250:(2,0),280:(2,0),420:(2,0),112:(2,0),240:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{4},330:{4},336:{4},378:{4},396:{4},462:{4}}
    binary[396]=(4,2*int(tag[1]))
    if tag.startswith("311"):binary[280]=(8,0)
    if tag=="311AE":binary[180]=(2,1)
    if tag=="311AR":binary[180]=(4,0);zones[180]={0}
    core=check.base.core
    labels=set(core.mixed)|set(core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(tag,m,i,code,None,check.cut)}
        total+=g
    return total

@cache
def physical(tag,z,t,j,k):
    q=int(tag[0])
    d,k=divmod(k,81)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*q,0),100:(2,0),126:(0,1),
            210:(0,1),250:(0,0),270:(0,1+3*(k//9)),330:(0,1),378:(0,1+3*(k%9))}
    points.update({198:(0,1+3*d),396:(2*int(tag[1]),1+3*d)})
    if tag.startswith("311"):points[280]=(0,0)
    if tag=="311AR":points[180]=(0,0)
    if t%4!=1:points[150]=(0,0)
    active=[m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    low=[gcd(m,385**3) for m in active]
    assert low.count(55)==z
    a=sum(1000//x for x in low if x in (5,25,125))
    shared=270 in active and 100 in active
    if shared:assert z==1 and a in (648,448)
    return a-40*shared,low.count(7),low.count(11),min(6-low.count(7),low.count(35)),shared

@cache
def compare(z,caps,a,b,c,n,shared):
    prior(ordinary,z,caps,a,b,c,n,z)
    H,F,P,C=ordinary(z,caps,a,b,c,n)
    d=Q(caps[0],1000)
    def h(A):return max(0,(A-d)/(1-d))
    gain=h(Q(a,1000)+Q(shared,25))-h(Q(a,1000))
    assert check.cell(z,caps,a,b,c,n,shared)==(H,F,P,C+gain)

def ordinary(z,caps,a,b,c,n):
    return bound(z,caps,a,b,c,n,z==1 and 7*(1000-caps[1])>=2000)

def orbit():
    groups={}
    count=0
    for r,h,d,i,p,s,e in product((0,2,3),range(2),range(3),range(9),(0,3,6),(0,2),"ER"):
        count+=1
        if r==2 or (r==3 and s==2):
            s=2-s
            if r==2:r=0
        tag=f"{r}{h}{int(d!=0)}"
        if tag in ("000","001","311"):
            tag+="A" if i%3==0 else "B" if d in (0,i%3) else "C"
            if tag=="311A":tag+=e
        if tag.startswith("311"):assert s==0
        groups.setdefault(tag,set()).add(81*d+9*i+p)
    assert set(groups)==set(check.tags)
    print("placements",count)
    return {tag:tuple(sorted(g)) for tag,g in groups.items()}

def run():
    assert sys.argv[3:]==['--signed']
    check.base.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    assert set(weights)==set(check.tags)
    totals={}
    residues=0
    groups=orbit()
    for tag in check.tags:
        residues+=project(tag)
        ks=groups[tag]
        assert set(check.representatives(check.code_for(tag)))<=set(ks)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!='p':continue
            n+=1
            _,z,l,u,d,e,f,order=key
            if z==1 and 7*(1000-e)>=2000:grouped+=1
            weight+=w
            caps=d,e,f
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),ks if z else (9,)):
                    data=physical(tag,z,t,j,k)
                    assert check.position(z,t,j,k,code[7:])==data
                    compare(z,caps,*data)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",compare.cache_info().currsize,"rank",ranks.cache_info().currsize)
    print("cases",len(totals),"tests",sum(t[0] for t in totals.values()),
          "grouped",sum(t[1] for t in totals.values()))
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
        print(mode,"minimum",min((v,k) for k,v in margins.items()))
    print("PASS")

if __name__=="__main__":
    run()
