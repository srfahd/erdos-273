"""Split the outer ternary rank before pricing and check both widths directly."""
from collections import Counter
from math import lcm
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
from pairedFast import accel as calc
from loss0100 import fast

def project(c,tag):
    code=c.code_for(tag)
    assert code[7:10]==(1,1,1) and code[-2:]==((0,2,3),(0,1,2,3))
    q=int(tag[0])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*q),100:(4,2),250:(2,0),280:(2,0),420:(2,0),112:(2,0),240:(2,0)}
    if len(tag)==2:binary[396]=(4,2*int(tag[-1]))
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{4},330:{4},336:{4},378:{4},396:{4},462:{4}}
    core=check.base.core
    labels=set(core.mixed)|set(core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if c.allowed(tag,m,i,code,None,c.cut)}
        total+=g
    return total

@cache
def physical(tag,z,t,j,k):
    q=int(tag[0])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*q,0),100:(2,0),126:(0,1),
            210:(0,1),250:(0,0),270:(0,1+3*(k//9)),330:(0,1),378:(0,1+3*(k%9))}
    if t%4!=1:points[150]=(0,0)
    active=[m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    low=[gcd(m,385**3) for m in active]
    assert low.count(55)==z
    a=sum(1000//x for x in low if x in (5,25,125))
    return a,low.count(7),low.count(11),low.count(35),z


@cache
def wrapper(z):
    return lambda r,caps,a,b,c,n:check.cell(r,caps,a,b,c,n,z)


def direct(req):
    # Form a separate physical strip for the extension beyond the first third.
    (kept,missing,D),(absent,depths,job)=req
    shape,caps,order,(lo,hi)=job
    assert absent==(150,) and len(depths)==1
    assert (kept,missing,D) in ((198,396,2),(126,378,6))
    assert order[-2:]==(missing,150)
    assert kept in order
    rows=[]
    for (a,b),(n,_) in calc.histogram(shape,calc.A,calc.J).items():
        i=min(a,4)-1
        if b==1:
            assert n%D==0
            extra=n//D
            x=extra*lo[i]
            rows.extend(((a,1,n-extra,n*hi[i]-x),(a,2,extra,x)))
        else:
            rows.append((a,b+1,n,n*lo[i]))
    scale=lcm(*(x.denominator for _,_,_,x in rows))
    assert 0<scale<=2000 and 0<sum(n for _,_,n,_ in rows)<=calc.area
    data=[]
    for a,b,n,x in rows:
        assert 0<=x<=n and (scale*x).denominator==1
        data.extend((a,b,scale*n,int(scale*x)))
    grouped=7*(1000-caps[1])>=2000
    if grouped:order=(70,210)+tuple(m for m in order if m not in (70,210))
    def row(m):
        a,b,i,j,k=calc.mixed[m]
        if m in (missing,150):a=99
        if m==210:a=depths[0]
        if m==kept:b=2
        elif b>1:b+=1
        return a,b,i,j,k
    labels=(calc.c_int*(5*len(order)))(*(v for m in order for v in row(m)))
    result=(calc.c_int64*(2*len(order)))()
    cells=(calc.c_int64*len(data))(*data)
    price=calc._pair if grouped else fast.price
    assert not price(*caps,labels,len(rows),cells,result)
    raw=bytes(result)
    unit=calc.area*scale*78125*117649*161051
    for d in caps:unit*=1000-d
    got=check.price(req)
    diffs=Counter()
    for i,m in enumerate(order):
        val=int.from_bytes(raw[i*16:(i+1)*16],sys.byteorder,signed=True)
        assert val>=0
        actual=(val*calc.S+unit-1)//unit
        assert got[m] in (actual,actual+1),(m,got[m],actual)
        diffs[got[m]-actual]+=1
    return diffs


def run(c,axis):
    assert sys.argv[3:]==['--signed']
    check.core.tables(Path(sys.argv[1]))
    c.install()
    view=type("Profile",(),dict(code_for=c.code_for,cell=c.cell,b=c.base.prev.b))
    weights=c.base.certificates(c.here,c.tags)
    assert axis in (7,11)
    assert set(weights)==({"0","1","3"} if axis==7 else {f"{q}{h}" for q in (0,1,3) for h in range(2)})
    totals={}
    residues=0
    ks=tuple(k for k in range(81) if axis==11 or k%3!=0)
    changed=set()
    for tag in c.tags:
        residues+=project(c,tag)
        code=c.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!='p':continue
            n+=1
            _,z,l,u,d,e,f,order=key
            if z==1 and 7*(1000-e)>=2000:grouped+=1
            req=check.request(c.selector,tag,key,code,c.cut)
            if axis==7:
                expected=(126,378,6) if z==1 else None
            else:
                hit=all(t%2==int(tag[-1]) for t in range(u,16,2**(l-1)))
                expected=(198,396,2) if z==1 and hit else None
            assert req[0]==expected
            if expected:changed.add(req)
            weight+=w
            caps=d,e,f
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z<2:
                for t,j,k in product(range(u,16,2**(l-1)),range(9),ks if z else (9,)):
                    data=physical(tag,z,t,j,k)
                    assert c.position(z,t,j,k,code[7:])==data
                    prior(wrapper(z),z,caps,*data)
        totals[tag]=n,grouped,credit*10**15//weight
    print("pairs",len(ks),"residues",residues,"physical",prior.cache_info().currsize,"rank",ranks.cache_info().currsize)
    diffs=sum((direct(req) for req in changed),Counter())
    print("merged",len(changed),"exact",diffs[0],"rounded up by one",diffs[1])
    print("cases",len(totals),"tests",sum(t[0] for t in totals.values()),
          "grouped",sum(t[1] for t in totals.values()))
    for mode in ("fast","signed"):
        h,*rows=(c.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(c.tags)
        margins={}
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert totals[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0
            margins[tag]=int(t)
        print(mode,"minimum",min((v,k) for k,v in margins.items()))
    print("PASS")

if __name__=="__main__":
    run(check,11)
