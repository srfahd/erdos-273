"""Physical counts, complements, interval integration and independent rank sorting."""
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from anchor02.audit import compare
from even210.audit import diagram,partition
from joint378.audit import compare as ranks
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def physical(tag,z,t,j,k):
    s,h,p=map(int,tag[:3])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),126:(0,1),
            150:(0,0),210:(0,1)}
    q,v=map(int,tag[-2:])
    if q!=4:points[88]=(2*q,0)
    if v==0:points[250]=(0,0)
    if z or t%8==s:
        points[40]=(2*s,0)
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==0
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    assert b<=3 and c==1+z+(t%4==q) and n==1+z
    return a,b,c,n


def supports(c,tag,code):
    s,h,p=map(int,tag[:3])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},210:{4},150:{0}}
    q,v=map(int,tag[-2:])
    if q!=4:binary[88]=(8,2*q)
    if v==0:binary[250]=(2,0)
    if v==3:binary[250]=(2,1)
    labels=set(c.core.mixed)|set(c.core.domain(c.cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if c.allowed(m,i,code,None,c.cut)}
        total+=g
    return total


def run(c,tags):
    ks=(9,)
    c.install()
    view=type("Profile",(),dict(code_for=c.code_for,cell=c.six.cell,b=c.prev.b))
    partition()
    assert c.cut=="555T" and set(c.tags)==set(tags)
    cert=check.base.certificates(c.here,tags)
    expected={}
    total=0
    for tag in c.tags:
        code=c.code_for(tag)
        assert code[7:10]==tuple(map(int,tag[:3])) and code[-2:]==((0,1,2,3),)*2
        total+=supports(c,tag,code)
        omitted=n=weight=0
        credit=Q()
        for key,w in cert[tag]:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            n+=1
            drop,depth,job=c.request(key,code,c.cut)
            s=int(tag[0])
            assert depth==(4 if z==0 else 3)
            if z==0:
                rows=list(range(u,16,2**(l-1)))
                live=[x%8==s for x in rows]
                assert drop==(not any(live))
                if not drop:assert sum(live)==min(len(rows),2**(5-depth))
            else:assert not drop
            assert job[2]==(tuple(m for m in order if m!=40)+(40,) if drop else tuple(order))
            omitted+=drop
            caps=d,e,f
            weight+=w
            credit+=w*ranks(view,physical,ks,z,l,u,caps,tag)
            if z>=3:continue
            for k in ks if z else (9,):
                for t in range(u,16,2**(l-1)):
                    for j in range(9):
                        row=physical(tag,z,t,j,k)
                        actual=c.six.positions(z,t,j,k,code[7:])
                        assert row==actual
                        compare(c.six.cell,0,caps,*row,0)
        expected[tag]=n,omitted,credit*10**15//weight
    print("fees",diagram(check.cut),"residues",total)
    print("physical profiles",compare.cache_info().currsize,"rank profiles",ranks.cache_info().currsize)
    print("tests",sum(n for n,g,v in expected.values()),"omitted",sum(g for n,g,v in expected.values()))
    for mode in ("fast","signed"):
        h,*rows=(c.here/(mode+".txt")).read_text().splitlines()
        assert h=="case tests base credit margin"
        assert [x.split()[0] for x in rows]==list(expected)
        for row in rows:
            tag,n,b,v,t=row.split()
            assert (int(n),int(v))==expected[tag][::2]
            assert int(b)+int(v)==int(t)>0 and int(v)>=0
        print(mode,"minimum",min(int(x.split()[-1]) for x in rows))
    print("PASS")


if __name__=="__main__":
    from itertools import product
    tags=set()
    for s,h,p,q,v in product(range(2),range(2),range(2),range(4),(0,3)):
        if s==h==p==1:
            if q==2:q=0
            if q!=3:v=9
        else:q,v=4,9
        tags.add(f"{s}{h}{p}-{q}{v}")
    assert len(tags)==11
    run(check,tags)
