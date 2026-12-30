"""Physical counts, complements, interval integration and independent rank sorting."""
import gzip
import json
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram,partition
from joint378.audit import compare as ranks
from fractions import Fraction as Q
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def physical(tag,z,t,j,k):
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(0,0),66:(0,1),70:(0,0),100:(2,0),126:(0,1),
            88:(2*int(tag),0),210:(0,1)}
    if t%2==0:points[150]=(0,0)
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==0
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    assert b<=3 and c<=3 and n==1+z
    return a,b,(c,n-1)


@cache
def compare(z,caps,a,b,counters):
    c,extra=counters
    n=extra+1
    cap5,cap7,cap11=(Q(x,1000) for x in caps)
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(cap5,cap7,cap11)))
    U=1-min(1-v,max(0,(Q(a,1000)-cap5)/(1-cap5)))
    B=[max(Q(),(Q(b+i,7)-cap7)/(1-cap7)) for i in range(n+1)]
    C=[max(Q(),(Q(c+i,11)-cap11)/(1-cap11)) for i in range(1)]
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

    grouped=z==1 and n==2 and 2*r<=1
    if grouped:
        delta=B[2]-B[0]
        widths=widths[:1]

    def complementary(X,Y,Z,d,f):
        assert min(X,Y-len(widths)*d,Z-f)>=0
        # The X-w terms can be signed before summing the strips.
        return ((Y-len(widths)*d)*(Z-f)*X
                +sum(d*(Z-f)*(X-w) for w in widths)+Y*f*(X-v))

    H,F,P,gain=check.cell(z,caps,a,b,counters)
    assert H==1-U
    assert P==complementary(U,1-B[0],1-C[0],delta,leap)
    for (i,j,k),result in zip(check.six.bits3,F,strict=True):
        if i or max(v,r,s)==1:
            val=prod(1 if bit or a0==1 else 1-loss/(1-a0)
                     for bit,a0,loss in zip((i,j,k),(v,r,s),(1-U,B[0],C[0])))
        else:
            Y=1 if j else 1-r-B[0]
            Z=1 if k else 1-s-C[0]
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-s)
            raw=complementary(U-v,Y,Z,0 if j else delta,0 if k else leap)
            val=max(0,raw)/den
        assert val==result

    steps=sorted({0,U,v,*widths})
    integral=Q()
    for lo,hi in zip(steps,steps[1:]):
        p=(lo+hi)/2
        m=sum(p<w for w in widths)*(2 if grouped else 1)
        l=0
        integral+=(hi-lo)*(C[0]*B[m]+B[0]*C[l]-B[0]*C[0])
    assert integral+max(0,Q(a,1000)-1)/(1-cap5)==gain


def supports(tag,code):
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(tag)),100:(4,2),600:(2,1)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},210:{4},150:{0}}
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,check.cut)}
        total+=g
    return total


def run():
    partition()
    check.install()
    assert check.cut=="555T"
    assert set(check.tags)=={"0","1","3"}
    expected={}
    total=0
    for tag in check.tags:
        code=check.code_for(tag)
        assert code[7:10]==(1,0,1) and code[-2:]==((0,2),(0,1,2,3))
        total+=supports(tag,code)
        grouped=n=0
        for key,w in json.load(gzip.open(check.here/(tag+".gz"))):
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            n+=1
            absent,depths,job=check.request(key,code,check.cut)
            active={150,210}-set(absent)
            hits=[z==1 or (z==0 and t%2==0) for t in range(u,16,2**(l-1))]
            assert active==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert len(depths)==1
                assert min(len(hits),2**(5-depths[0]))==sum(hits)
            grouped+=z==1 and 7*(1000-e)>=2000
            caps=d,e,f
            assert not ranks(check,physical,(9,),z,l,u,caps,tag)
            if z>=3:continue
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    row=physical(tag,z,t,j,9)
                    assert row==check.position(z,t,j,9,code[7:])
                    compare(z,caps,*row)
        expected[tag]=n,grouped
    print("fees",diagram(check.cut),"residues",total)
    print("physical profiles",compare.cache_info().currsize,"rank profiles",ranks.cache_info().currsize)
    print("tests",sum(n for n,g in expected.values()),"grouped",sum(g for n,g in expected.values()))
    for mode in ("fast","signed"):
        h,*rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(expected)
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert expected[tag]==(int(n),int(g))
            assert int(b)==int(t)>0 and int(v)==0
        print(mode,"minimum",min(int(x.split()[-1]) for x in rows))
    print("PASS")


if __name__=="__main__":
    run()
