"""Check the quarter representatives and the physical rows when 126 is present."""
from fractions import Fraction as Q
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from even210.audit import diagram,partition

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(cut,tag):
    code=check.code_for(tag)
    s,h,p=map(int,tag[:3])
    kind=tag[-1]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
            88:(2,0),100:(4,2*p),250:(2,1),280:(2,1)}
    zones={30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    if kind!="4":binary[88]=(8,2*int(kind))
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert (set(binary)|set(zones))<=labels
    total=0
    for m in labels:
        d,r=binary.get(m,(1,0))
        choices=zones.get(m,range(6))
        g=gcd(m,144)
        expected={i%g for i in range(r,144,d) if i%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        total+=g
    return total



from sameSmall.audit import lists


@cache
def direct(z,t,j,tag):
    s,h,p=map(int,tag[:3])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    points[126]=(0,1)
    if tag[-1]!="4":points[88]=(2*int(tag[-1]),0)
    active={m for m,(x,y) in points.items()
            if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0}
    assert 70 in active and (210 in active)==(z==1)
    low=[gcd(m,385**3) for m in active-{70,210}]
    row=sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.position(z,t,j,0,(s,h,p,int(tag[-1])))
    return row


def run():
    partition()
    visits=set()
    for bits in check.base.tags:
        for i in range(4):
            q=4 if bits[0]+bits[2]!="11" else i if i%2 else 0
            visits.add(bits+str(q))
    assert visits==set(check.tags)
    print("orientation and quarter pairs",32,"representatives",len(visits))
    check.install()
    expected={}
    profiles=set()
    count=fees=0
    for cut in (check.cut,):
        fees+=diagram(cut)
        certs=check.certs()
        assert set(certs)==set(check.tags)
        for tag in check.tags:
            code=check.code_for(tag)
            count+=supports(cut,tag)
            tests=groups=0
            for key,weight in certs[tag]:
                if key[0]!="p":continue
                _,z,l,u,d,e,f,order=key
                tests+=1
                job,group=check.first.request(key,code,cut)
                assert group==(z==1 and 2*Q(1000,7*(1000-e))<=1)
                groups+=int(group)
                if z>=3:
                    assert not group and l==1
                    continue
                q=range(u,16,2**(l-1))
                caps=d,e,f
                profile=z,l,u,caps,tag,code[5+z]
                if profile not in profiles:
                    profiles.add(profile)
                    physical=[[direct(z,t,j,tag) for t in q] for j in range(9)]
                    lists(physical,z,l,caps,code[5+z],*check.base.base.envelope(z,l,u,caps,code))
            expected[cut,tag]=tests,groups
    print("fees",fees,"projections",count,"profiles",len(profiles))
    print("comparisons",len(expected),"tests",sum(n for n,v in expected.values()),
          "grouped",sum(v for n,v in expected.values()))
    for mode in ("fast","signed"):
        values={}
        path=check.here/(mode+".txt")
        for line in path.read_text().splitlines()[1:]:
            cut,tag,n,v,m=line.split()
            assert (cut,tag) not in values
            assert expected[cut,tag]==(int(n),int(v))
            assert int(m)>0
            values[cut,tag]=int(m)
        assert values.keys()==expected.keys()
        print(mode,"minimum",*min((v,c,t) for (c,t),v in values.items()))
        assert min(values,key=values.get)==(check.cut,"1110")
    print("PASS")


if __name__=="__main__":
    run()
