"""Audit projected residues, physical credits and mixed support calculations."""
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
from joint378.audit import compare as ranks
from together.prefix import direct,split
from all270 import signed as calc

if not __debug__:
    raise RuntimeError("Enable assertions")


def project(tag):
    code=check.code_for(tag)
    assert code[7:]==(1,1,1,tag,tuple(range(4)),tuple(range(4)))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(tag[-1])),100:(4,2),250:(2,0),280:(2,0),420:(2,0)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4},270:{0}}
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
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),88:(2*int(tag[-1]),0),126:(0,1),210:(0,1),
            250:(0,0),270:(0,0)}
    if t%4==3:points[100]=2,0
    if z or t%2==0 or tag[0]=="L":points[70]=0,0
    if j or "F" not in tag:points[150]=0,0
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    a=sum(1000//x for x in live if x in (5,25,125))
    assert (a==1048)==(z==0 and j==0 and t%4==1 and "F" not in tag)
    return a,live.count(7),live.count(11),live.count(35),tag[:-1]


@cache
def profile(z,caps,a,b,c,n,mode):
    d,e,f=(Q(x,1000) for x in caps)
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(d,e,f)))
    duplicate=("D" in mode and a==1048)
    amount=Q(a-200*duplicate,1000)
    U=1-min(1-v,max(0,(amount-d)/(1-d)))
    B=[max(Q(),(Q(b+i,7)-e)/(1-e)) for i in range(n+1)]
    C=max(Q(),(Q(c,11)-f)/(1-f))
    paired=z==1 and 2*r<=1
    marks=[2] if paired else [1]*n
    assert sum(marks)==n
    increments=[B[i]-B[0] for i in marks]
    assert sum(increments)<=B[-1]-B[0]<=1-r-B[0]
    budget=max(0,d-amount)/(1-d)
    widths=[]
    for i in marks:
        reduction=min(budget,4*v/5)
        widths.append(v-reduction)
        budget-=reduction
    old=widths[:]
    if z==0 and mode[0]=="L":
        assert marks==[1]
        widths[0]=max(v/5,4*v/5-max(0,d-amount)/(1-d))
    assert all(v/5<=w<=x<=v<=U for w,x in zip(widths,old))

    def complement(X,Y,Z,take):
        step=increments if take else [Q()]*len(marks)
        return Z*((Y-sum(step))*X+sum(i*(X-w) for i,w in zip(step,widths)))
    H,F,P,gain=check.cell(z,caps,a,b,c,n,mode)
    assert H==1-U
    assert P==complement(U,1-B[0],1-C,True)
    for (i,j,k),result in zip(check.six.bits3,F,strict=True):
        if i or max(v,r,s)==1:
            val=prod(1 if bit or a0==1 else 1-loss/(1-a0)
                     for bit,a0,loss in zip((i,j,k),(v,r,s),(1-U,B[0],C)))
        else:
            Y=1 if j else 1-r-B[0]
            Z=1 if k else 1-s-C
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-s)
            val=max(0,complement(U-v,Y,Z,not j))/den
        assert val==result
    steps=sorted({0,U,*old,*widths})
    integral=Q()
    for lo,hi in zip(steps,steps[1:]):
        p=(lo+hi)/2
        before=sum(i for i,w in zip(marks,old) if p<w)
        after=sum(i for i,w in zip(marks,widths) if p<w)
        integral+=(hi-lo)*(B[before]-(1-C)*B[after])
    assert gain==integral+Q(max(a-1000,200*duplicate),1000)/(1-d)


def ninth(req):
    # Split the outer ternary strip into 9 and 45 rows, keeping 150
    # on the inner piece, without rounding between the pieces.
    mode,z,drop,(absent,depths,job)=req
    shape,caps,order,bands=job
    assert z==0 and absent==(210,) and "F" in mode
    scale,ev=calc.events(shape,bands)
    data=[]
    for a,b,n,x in zip(*[ev[i::4] for i in range(4)]):
        if b==1:
            assert n%6==0 and 0<=x<=n
            data.extend((a,1,n//6,x//6,a,2,5*n//6,x-x//6))
        else:
            data.extend((a,b+1,n,x))
    cells=(calc.c_int64*len(data))(*data)
    def row(m):
        a,b,i,j,k=calc.mixed[m]
        if m in absent+drop:a=99
        elif m==100:a=3
        elif m==70 and mode=="F":a=2
        if m==150:b=2
        elif b>1:b+=1
        return a,b,i,j,k
    labels=(calc.c_int*(5*len(order)))(*(v for m in order for v in row(m)))
    result=(calc.c_int64*(2*len(order)))()
    assert not calc.price(*caps,labels,len(cells)//4,cells,result)
    raw=bytes(result)
    unit=calc.area*scale*78125*117649*161051
    for d in caps:unit*=1000-d
    got=check.price(req)
    diffs=Counter()
    for i,m in enumerate(order):
        val=int.from_bytes(raw[i*16:(i+1)*16],sys.byteorder,signed=True)
        assert val>=0
        actual=(val*calc.S+unit-1)//unit
        assert got[m] in (actual,actual+1)
        diffs[got[m]-actual]+=1
    return diffs


def run():
    assert sys.argv[3:]==["--signed"]
    assert set(check.tags)=={x+str(0 if q==2 else q)
                            for q in range(4) for x in (("D","F","LD","LF") if q==3 else ("D","F","L"))}
    check.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.cell,b=check.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    residues=0
    totals,averages,splits,samples={},set(),set(),{}
    for tag in check.tags:
        residues+=project(tag)
        code=check.code_for(tag)
        n=grouped=weight=0
        credit=Q()
        for key,w in weights[tag]:
            if key[0]!="p":continue
            n+=1
            _,z,l,u,d,e,f,order=key
            req=check.request(key,code,check.cut)
            mode,z0,drop,row=req
            absent,depths,job=row
            assert mode==tag[:-1] and z0==z
            grid=range(u,16,2**(l-1))
            assert (100 in drop)==(z<2 and not any(t%4==3 for t in grid))
            assert (70 in drop)==(z==0 and tag[0]!="L" and all(t%2 for t in grid))
            assert set(drop)<={70,100}
            assert set(absent)=={m for i,m in enumerate((150,210)) if z!=i}
            assert depths==((1,) if z<2 and l==1 else (2,))
            gone=absent+drop
            assert job[2]==tuple(m for m in order if m not in gone)+drop+absent
            if z==0 and "F" in tag:averages.add(req)
            if z==1 and 7*(1000-e)>=2000:
                grouped+=1
                splits.add((row,2**(4-l)))
                samples.setdefault(l,row)
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,(9,),z,l,u,caps,tag)
            if z<2:
                for t,j in product(grid,range(9)):
                    args=physical(tag,z,t,j,9)
                    assert check.position(z,t,j,9,code[7:])==args
                    profile(z,caps,*args)
        totals[tag]=n,grouped,credit*10**15//weight
    print("residues",residues,"physical",profile.cache_info().currsize,"rank",ranks.cache_info().currsize)
    diffs=sum((ninth(row) for row in averages),Counter())
    print("averages",len(averages),"exact",diffs[0],"rounded up by one",diffs[1])
    check.core.mixed[100]=(3,0,2,0,0)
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
