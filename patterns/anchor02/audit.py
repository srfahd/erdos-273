"""Physical counts, complements, interval integration and independent rank sorting."""
from functools import cache,partial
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
def physical(tag,z,t,j,k,*,middle,retained):
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*middle,0),66:(0,1),70:(0,0),100:(2,0),126:(0,1),
            210:(0,1)}
    if tag in ("q1","q3"):
        points[280]=(2*int(tag[-1]),0)
    if tag=="r01":
        points[420]=(2,0)
    if tag.startswith("z"):
        v,h,q=map(int,(tag[1],tag[2],tag[4]))
        points.update({88:(2*q,0),250:(0,0),270:(0,0),280:(0,0),
                       330:(0,1),378:(0,1+3*k),420:(2*h,v)})
    if tag.startswith("z") and int(tag.split("-")[3])<3:
        points[198]=(0,1+3*int(tag.split("-")[3]))
    if t%4 in retained:points[150]=(0,0)
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==z*tag.startswith('z')
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    assert b<=4 and c<=4 and 1+z<=n<=3+z
    return a,b,c,min(n,6-b)


@cache
def compare(cell,z,caps,a,b,c,n,mark):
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
    increments=[B[k]-B[0] for k in steps7]
    assert sum(increments)<=B[-1]-B[0]

    def complementary(X,Y,Z,d,f):
        parts=increments if d else [Q()]*len(widths)
        assert min(X,Y-sum(parts),Z-f)>=0
        # The X-w terms can be signed before summing the strips.
        return ((Y-sum(parts))*(Z-f)*X
                +sum(d*(Z-f)*(X-w) for w,d in zip(widths,parts))+Y*f*(X-v))

    H,F,P,gain=cell(z,caps,a,b,c,n)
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

    steps=sorted({0,U,v,*widths})
    integral=Q()
    for lo,hi in zip(steps,steps[1:]):
        p=(lo+hi)/2
        m=sum(step for step,w in zip(steps7,widths) if p<w)
        l=mark*int(p<v)
        integral+=(hi-lo)*(C[0]*B[m]+B[0]*C[l]-B[0]*C[0])
    assert integral+max(0,Q(a,1000)-1)/(1-cap5)==gain


def supports(c,tag,code,middle):
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2*middle),70:(2,0),
            88:(2,0),100:(4,2)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},210:{4},150:{0}}
    if tag.startswith("even"):
        binary[int(tag[4:])]=(2,1)
    else:
        binary.update({112:(2,0),280:(2,0)})
        for m in (240,336,420,462):zones[m]={0,4}
        if tag in ("q1","q3"):binary[280]=(8,2*int(tag[1]))
        if tag=="r01":
            zones[420]={0}
            binary[420]=(4,2)
        if tag.startswith("z"):
            v,h,q=map(int,(tag[1],tag[2],tag[4]))
            binary.update({280:(8,0),88:(8,2*q),250:(2,0),420:(4,2*h)})
            zones.update({198:{4},270:{0},330:{4},378:{4},396:{4},420:{4*v},600:{0,4}})
    labels=set(c.core.mixed)|set(c.core.domain(c.cut)[0][1])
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



def run(c,tags,final=False,h=0,retained=(0,2)):
    points={i:partial(physical,middle=i,retained=retained) for i in (0,1)}
    ks=tuple(range(9)) if final else (9,)
    view=type("Profile",(),dict(code_for=c.code_for,cell=c.cell,b=c.prev.b))
    partition()
    c.install()
    assert c.cut=="555T" and set(c.tags)==set(tags)
    cert=check.certificates(c.here,tags)
    expected={}
    total=0
    for tag in c.tags:
        code=c.code_for(tag)
        bit=h if h is not None else int(tag[-2])
        point=points[bit]
        assert code[7:10]==(1,bit,1) and code[-2:]==(retained,(0,1,2,3))
        total+=supports(c,tag,code,bit)
        grouped=n=weight=0
        credit=Q()
        for key,w in cert[tag]:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            n+=1
            absent,depths,job=c.prev.request(key,code,c.cut)
            active={150,210}-set(absent)
            hits=[z==1 or (z==0 and t%4 in retained) for t in range(u,16,2**(l-1))]
            assert active==({(150,210)[z]} if any(hits) else set())
            assert job[2]==tuple(m for m in order if m not in absent)+absent
            if any(hits):
                assert len(depths)==1
                assert min(len(hits),2**(5-depths[0]))==sum(hits)
            grouped+=z==1 and 7*(1000-e)>=2000
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,point,ks,z,l,u,caps,tag)
            if z>=3:continue
            for k in ks if z else (9,):
                for t in range(u,16,2**(l-1)):
                    for j in range(9):
                        row=point(tag,z,t,j,k)
                        actual=c.six.positions(z,t,j,k,code[7:])
                        if c is check:
                            a,b,(v,e)=actual
                            actual=(a,b,v,1+e)
                        assert row==actual
                        compare(c.cell,z,caps,*row,z*int(final))
        expected[tag]=n,grouped,credit*10**15//weight
    print("fees",diagram(check.cut),"residues",total)
    print("physical profiles",compare.cache_info().currsize,"rank profiles",ranks.cache_info().currsize)
    print("tests",sum(n for n,g,v in expected.values()),"grouped",sum(g for n,g,v in expected.values()))
    for mode in ("fast","signed"):
        h,*rows=(c.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests grouped base credit margin"
        assert [x.split()[0] for x in rows]==list(expected)
        for row in rows:
            tag,n,g,b,v,t=row.split()
            assert expected[tag]==(int(n),int(g),int(v))
            assert int(b)+int(v)==int(t)>0 and int(v)>=0
        print(mode,"minimum",min(int(x.split()[-1]) for x in rows))
    print("PASS")


if __name__=="__main__":
    check.cell=lambda z,caps,a,b,v,n:check.group.cell(z,caps,a,b,(v,n-1))
    run(check,("even112","even240","even280","even336","even420","even462"))
