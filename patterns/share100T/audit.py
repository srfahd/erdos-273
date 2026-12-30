"""Enumerate supports, reserve capacity, initial intervals and rank profiles."""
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

def project(tag):
    code=check.code_for(tag)
    assert code[7:10]==(1,1,1) and code[-2:]==((0,2,3),(0,1,2,3))
    v,h,q=map(int,(tag[2],tag[3],tag[0]))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*q),100:(4,2),250:(2,0),280:(2,0),420:(4,2*h)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},
           210:{4},270:{4},330:{4},420:{4*v}}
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
    v,h,q=map(int,(tag[2],tag[3],tag[0]))
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2,0),66:(0,1),70:(0,0),88:(2*q,0),100:(2,0),126:(0,1),
            210:(0,1),250:(0,0),270:(0,1+3*k),330:(0,1),420:(2*h,v)}
    if t%4!=1:points[150]=(0,0)
    active=[m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32)==(z+3*j-y)%gcd(m,27)==0]
    low=[gcd(m,385**3) for m in active]
    assert low.count(55)==z
    a=sum(1000//x for x in low if x in (5,25,125))
    loss=sum(m in active for m in (100,150))
    if z==0 and 40 in active:
        assert a>=840 and loss==1
    return a,low.count(7),low.count(11),low.count(35),loss

@cache
def compare(z,caps,a,b,c,n,loss):
    mark=z
    cap5,cap7,cap11=(Q(x,1000) for x in caps)
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(cap5,cap7,cap11)))
    U=1-min(1-v,max(0,(Q(a,1000)-cap5)/(1-cap5)))
    B=[max(Q(),(Q(b+i,7)-cap7)/(1-cap7)) for i in range(n+1)]
    C=[max(Q(),(Q(c+i,11)-cap11)/(1-cap11)) for i in range(mark+1)]
    delta=B[1]-B[0]
    leap=C[-1]-C[0]
    assert B[-1]<=1-r and C[-1]<=1-s
    assert all(B[i+1]-B[i]>=delta for i in range(n))
    budget=max(0,cap5-Q(a,1000))/(1-cap5)
    widths=[]
    for _ in range(n):
        change=min(budget,v*Q(4,5))
        widths.append(v-change)
        budget-=change
    assert Q(0)<min(widths)<=max(widths)<=v<=U

    grouped=z==1 and 2*r<=1
    steps7=[1+int(grouped)]+[1]*(n-1-int(grouped))
    widths=widths[:len(steps7)]
    original=widths[0]
    if not z or grouped:
        available=(5-loss)*v/5
        reduction=max(0,cap5-Q(a,1000))/(1-cap5)
        widths[0]=max(v/5,available-reduction)
        assert v/5<=widths[0]<=original<=U
    increments=[B[k]-B[0] for k in steps7]
    assert sum(increments)<=B[-1]-B[0]

    def complementary(X,Y,Z,d,f):
        parts=increments if d else [Q()]*len(widths)
        assert min(X,Y-sum(parts),Z-f)>=0
        # The X-w terms can be signed before summing the strips.
        return ((Y-sum(parts))*(Z-f)*X
                +sum(d*(Z-f)*(X-w) for w,d in zip(widths,parts))+Y*f*(X-v))

    H,F,P,gain=check.bound(z,caps,a,b,c,n,loss)
    assert H==1-U
    assert P==complementary(U,1-B[0],1-C[0],True,leap)
    for (i,j,k),result in zip(check.six.bits3,F,strict=True):
        if i or max(v,r,s)==1:
            val=prod(1 if bit or a0==1 else 1-loss/(1-a0)
                     for bit,a0,loss in zip((i,j,k),(v,r,s),(1-U,B[0],C[0])))
        else:
            Y=1 if j else 1-r-B[0]
            Z=1 if k else 1-s-C[0]
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-s)
            raw=complementary(U-v,Y,Z,not j,0 if k else leap)
            val=max(0,raw)/den
        assert val==result

    steps=sorted({0,U,v,original,*widths})
    integral=Q()
    for lo,hi in zip(steps,steps[1:]):
        p=(lo+hi)/2
        m=sum(step for step,w in zip(steps7,widths) if p<w)
        l=mark*int(p<v)
        old=m+steps7[0]*(widths[0]<p<original)
        integral+=(hi-lo)*(B[old]-B[m])
        integral+=(hi-lo)*(C[0]*B[m]+B[0]*C[l]-B[0]*C[0])
    assert integral+max(0,Q(a,1000)-1)/(1-cap5)==gain


def run():
    assert sys.argv[3:]==['--signed']
    check.base.core.tables(Path(sys.argv[1]))
    check.install()
    view=type("Profile",(),dict(code_for=check.code_for,cell=check.bound,b=check.prev.prev.b))
    weights=check.base.certificates(check.here,check.tags)
    assert set(weights)=={f"{q}-{v}" for q in (0,1,3) for v in ("00","10","11")}
    totals={}
    residues=0
    ks=tuple(range(9))
    for tag in check.tags:
        residues+=project(tag)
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
